# Release and registry checks

| file | used by | purpose |
|---|---|---|
| `check_status.py` | `make registry-check` | consistency of `proofs/STATUS.json` with the files it cites and with the readable registries |
| `gen_proceedings_claims.py` | by hand; `--check` in the gate | writes `proofs/PROCEEDINGS_CLAIMS.md` from `STATUS.json` |
| `check_compile.py` | `make release-check` | every shipped Python file must compile |
| `manifest_files.py` | `make manifest` | the list of files the manifest must cover |
| `check_manifest_coverage.py` | `make release-check` | no file missing from, or absent in, the manifest |
| `selftest_papers9_10.sh` | `make selftest-papers9-10` | exact-integer cross-checks of the tools behind Papers 2, 8, 9, 10 |
| `verify_near_miss.py` | the self-test above | checks `catalogues/near_miss_order32.json` from first principles |
