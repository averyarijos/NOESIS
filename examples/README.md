# Examples

[`meap_example.py`](meap_example.py) is the existing worked Python example extracted from [MEAP §17](../docs/architecture/meap-specification.md#17-worked-python-example), without changing its logic.

From the repository root:

```sh
python3 examples/meap_example.py
python3 examples/meap_example.py --test
```

The example exercises in-memory snapshots, fixture-based operation selection, revision and authority guards, provisional closure, and matching versus unrelated evidence. It does not provide a production runtime, real authentication, independent intellectual judgment, durability, or empirical validation. Use its output to inspect a small proposed architecture behavior.
