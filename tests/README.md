# Verification

Run from repository root:

```sh
python3 -m unittest discover -s tests -v
```

Repository checks validate catalog structure and identities, local documentation paths, and identity with the original worked example; the example's tests verify limited local architectural behavior. These tests are not comprehensive source-fidelity, security, or comparative cognition tests.

Add contract, scenario, integration and recovery tests once the corresponding package is implemented. Keep empirical research distinct under [benchmarks](../benchmarks/README.md).
