# ADR 0005 — Repository organization

**Status:** Proposed, pending maintainer approval (2026-12-29).

## Context

The existing private repository `averyarijos/ctpbok_system` contains a flat set of six files, including the architecture, business case, MEAP specification, traceability document, original README and source catalog. It has no installed Python package, test infrastructure or adopted software licensing policy.

Noesis is preparing for open research and potential nonprofit stewardship. A public repository should enable independent review, transparent evolution and reproducible evaluation while preserving existing design work.

## Alternatives

1. Retain the flat directory until code exists. Low migration cost, but unclear boundaries among research, governance and implementation.
2. Split research, documentation and software into independent repositories. Enables independent release lifecycles but introduces synchronization and governance costs before demonstrated need.
3. Adopt one structured monorepository. Keep method data stable, move design documents by purpose, reserve implementation boundaries, and introduce minimal validation.

## Proposed decision

Select option 3. Keep `method-catalog.json` at the repository root to preserve existing paths and byte identity. Separate `docs/`, `research/`, `specifications/`, `benchmarks/`, `examples/`, `tests/` and `governance/`. Use a future Python namespace `src/noesis/` with explicit kernel, catalog, orchestration, engine, adapter, persistence and application responsibilities. The existing MEAP's `ctpbok_meap` layout is retained as a historical candidate; this ADR does not decide the eventual packaging or API. A tiny local implementation remains preferable to prematurely implementing every reserved module.

Move earlier documentation rather than delete substantive content. The original README becomes a design-stage guide. Rewrite cross-links to reflect the new paths. Extract the existing worked Python example without changing its logic; distinguish it from the future package. Keep remote history intact by applying the reviewed patch to the existing repository, not replacing that repository with a new one.

## Consequences and review

Navigation and discoverability improve. External links to moved Markdown paths may require updating; Git retains the original paths in prior revisions. Root catalog consumers remain compatible. Do not assume directory presence implies implementation. Reconsider this organization when release coupling, maintainership, deployment isolation or reader requirements justify more separation.

Approval is required before a remote branch, merge, license adoption or visibility change.
