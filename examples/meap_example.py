import json
import sys
import unittest
from dataclasses import asdict, dataclass, replace
from typing import NoReturn, Protocol


class Rejected(ValueError):
    pass


class Conflict(Rejected):
    pass


@dataclass(frozen=True)
class Issue:
    id: str
    impact: int


@dataclass(frozen=True)
class Evidence:
    id: str
    scope: str
    kind: str
    source: str


@dataclass(frozen=True)
class Closure:
    conclusion: str
    actor: str
    trigger_kind: str


@dataclass(frozen=True)
class Snapshot:
    scope: str
    revision: int = 0
    status: str = "open"
    selected: str | None = None
    closure: Closure | None = None
    evidence: tuple[Evidence, ...] = ()


@dataclass(frozen=True)
class TraceRecord:
    action: str
    revision: int
    detail: str


class Selector(Protocol):
    def select(self, issues: tuple[Issue, ...]) -> str: ...


class Store(Protocol):
    def read(self) -> Snapshot: ...
    def commit(self, expected: int, candidate: Snapshot) -> Snapshot: ...


class FixtureSelector:
    def select(self, issues: tuple[Issue, ...]) -> str:
        return min(issues, key=lambda issue: (-issue.impact, issue.id)).id


class MemoryStore:
    def __init__(self, initial: Snapshot):
        if not initial.scope.strip():
            raise Rejected("scope is required")
        self._state = initial

    def read(self) -> Snapshot:
        return self._state

    def commit(self, expected: int, candidate: Snapshot) -> Snapshot:
        if self._state.revision != expected:
            raise Conflict("stale revision")
        if candidate.scope != self._state.scope or candidate.revision != expected + 1:
            raise Rejected("invalid snapshot identity or revision")
        if candidate.status not in ("open", "closed"):
            raise Rejected("invalid inquiry status")
        if candidate.status == "closed" and (
            candidate.closure is None or candidate.selected is None
        ):
            raise Rejected("closure requires a decision and selected issue")
        self._state = candidate
        return candidate


class Controller:
    def __init__(
        self,
        selector: Selector,
        store: Store,
        trace: list[TraceRecord],
        reviewer: str = "reviewer",
    ):
        if not reviewer.strip():
            raise Rejected("review authority is required")
        self.selector = selector
        self.store = store
        self.trace = trace
        self.reviewer = reviewer

    def _reject(self, reason: str, error: type[Rejected] = Rejected) -> NoReturn:
        self.trace.append(TraceRecord("rejected", self.store.read().revision, reason))
        raise error(reason)

    def _read(self, expected: int) -> Snapshot:
        snapshot = self.store.read()
        if snapshot.revision != expected:
            self._reject("stale revision", Conflict)
        return snapshot

    def _save(self, baseline: Snapshot, action: str, detail: str, **updates):
        candidate = replace(baseline, revision=baseline.revision + 1, **updates)
        try:
            result = self.store.commit(baseline.revision, candidate)
        except Rejected as exc:
            self._reject(str(exc), type(exc))
        self.trace.append(TraceRecord(action, result.revision, detail))
        return result

    def choose(self, issues: tuple[Issue, ...], expected: int) -> Snapshot:
        baseline = self._read(expected)
        ids = {issue.id for issue in issues}
        if (
            baseline.status != "open"
            or not issues
            or len(ids) != len(issues)
            or any(not item.strip() for item in ids)
        ):
            self._reject("selection requires an open inquiry and unique candidate IDs")
        selected = self.selector.select(issues)
        if selected not in ids:
            self._reject("selector returned an unknown issue")
        return self._save(baseline, "selected", selected, selected=selected)

    def close(self, decision: Closure, expected: int) -> Snapshot:
        baseline = self._read(expected)
        if (
            baseline.status != "open"
            or baseline.selected is None
            or decision.actor != self.reviewer
            or not decision.conclusion.strip()
            or not decision.trigger_kind.strip()
        ):
            self._reject("closure requires an open selected issue and authorized decision")
        return self._save(
            baseline, "closed", decision.trigger_kind, status="closed", closure=decision
        )

    def ingest(self, item: Evidence, expected: int) -> Snapshot:
        baseline = self._read(expected)
        if (
            not all(value.strip() for value in (item.id, item.scope, item.kind, item.source))
            or any(previous.id == item.id for previous in baseline.evidence)
        ):
            self._reject("evidence requires provenance and a unique ID")
        matches = (
            baseline.status == "closed"
            and baseline.closure is not None
            and item.scope == baseline.scope
            and item.kind == baseline.closure.trigger_kind
        )
        return self._save(
            baseline,
            "reopened" if matches else "evidence_retained",
            item.id,
            status="open" if matches else baseline.status,
            evidence=baseline.evidence + (item,),
        )


def make_controller(selector: Selector | None = None):
    trace: list[TraceRecord] = []
    store = MemoryStore(Snapshot("north"))
    if selector is None:
        selector = FixtureSelector()
        trace.append(TraceRecord("configured", 0, "selector=fixture_simulated"))
    return Controller(selector, store, trace), store, trace


def run_demo():
    controller, store, trace = make_controller()
    controller.choose((Issue("measure", 1), Issue("capacity", 3)), expected=0)
    controller.close(
        Closure("Capacity attribution remains provisional.", "reviewer", "maintenance"),
        expected=1,
    )
    controller.ingest(Evidence("E1", "south", "maintenance", "fixture"), expected=2)
    controller.ingest(Evidence("E2", "north", "maintenance", "fixture"), expected=3)
    return store.read(), tuple(trace)


class ArchitectureTests(unittest.TestCase):
    def test_end_to_end(self):
        state, trace = run_demo()
        self.assertEqual((state.status, state.revision, state.selected), ("open", 4, "capacity"))
        self.assertIsNotNone(state.closure)
        self.assertEqual([item.id for item in state.evidence], ["E1", "E2"])
        self.assertEqual(
            [(record.action, record.revision) for record in trace],
            [("configured", 0), ("selected", 1), ("closed", 2),
             ("evidence_retained", 3), ("reopened", 4)],
        )
        self.assertEqual(trace[-1].detail, "E2")

    def test_unauthorized_and_stale_writes_preserve_state(self):
        controller, store, trace = make_controller()
        controller.choose((Issue("capacity", 3),), expected=0)
        before = store.read()
        with self.assertRaises(Rejected):
            controller.close(Closure("Claim", "visitor", "maintenance"), expected=1)
        with self.assertRaises(Conflict):
            controller.ingest(Evidence("E1", "north", "maintenance", "fixture"), expected=0)
        with self.assertRaises(Conflict):
            store.commit(0, replace(before, revision=1))
        self.assertEqual(store.read(), before)
        self.assertEqual([entry.action for entry in trace[-2:]], ["rejected", "rejected"])

    def test_substitution_and_contract_rejection(self):
        class FirstSelector:
            def select(self, issues):
                return issues[0].id

        controller, store, _ = make_controller(FirstSelector())
        controller.choose((Issue("measure", 1), Issue("capacity", 3)), expected=0)
        self.assertEqual(store.read().selected, "measure")

        class InvalidSelector:
            def select(self, issues):
                return "unknown"

        controller, store, trace = make_controller(InvalidSelector())
        with self.assertRaises(Rejected):
            controller.choose((Issue("capacity", 3),), expected=0)
        self.assertEqual(store.read().revision, 0)
        self.assertEqual(trace[-1].action, "rejected")


def main() -> int:
    if sys.argv[1:] == ["--test"]:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ArchitectureTests)
        return 0 if unittest.TextTestRunner().run(suite).wasSuccessful() else 1
    if sys.argv[1:]:
        print("usage: example.py [--test]", file=sys.stderr)
        return 2
    try:
        state, trace = run_demo()
    except Rejected as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(json.dumps({"state": asdict(state), "trace": [asdict(row) for row in trace]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
