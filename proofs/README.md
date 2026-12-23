# Proof inventory and certification status

| file | purpose |
|---|---|
| `INVENTORY.md` | the 35 formal claims of the consolidated report (Papers 1-7), by tier, with their Lean state |
| `PROCEEDINGS_CLAIMS.md` | the 33 claims of Papers 2, 7 (later sections) and 8-10, with evidence class, basis files and whether the output is recorded; generated from `STATUS.json` |
| `STATUS.json` | the machine-readable registry behind both, with withdrawn results and known gaps |
| `lean/` | Lean 4.15.0 sources (no Mathlib); see `lean/README.md` |

`make proof-status` prints a summary; `make registry-check` verifies that every cited file exists and matches
its recorded hash; `make lean` typechecks the Lean sources (needs the toolchain).
