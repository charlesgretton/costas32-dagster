# Searching for short obstructions (Paper 10)

Scripts take `N DEPTH SAMPLES SEED` unless noted. Several call the helper binaries `listall` and `subtree`;
build them with `make tools-c` (see `../DEPENDENCIES.md`). Most need `numpy` and `scipy`.

## Local obstructions
| file | purpose |
|---|---|
| `mine_cores.py` | mine minimal obstructions: dot sets with no repeated displacement that lie in no Costas array (needs `python-sat`) |
| `persist.py` | is an obstruction structural? place each mined shape at every translation and test it exactly |
| `controls.py` | negative control: the same pipeline against an equally sparse random set |
| `triples.py`, `triple_features.py` | three-dot obstructions, by shape and by geometric feature |
| `boundary_lift.py`, `boundary_lift_13_15.txt` | positive control: corner reduction predicts every corner triple at orders 13-15 |

## Matching, SAT and cutting planes
| file | purpose |
|---|---|
| `hall_test.py` | how many dead prefixes Hall's condition detects |
| `frontier.py` | native search nodes against CDCL conflicts on the same dead prefixes |
| `exact_pilot.py`, `exact_pilot_n12.json`, `_n13`, `_n14` | the cutting-planes solver Exact below the LP transition |

## The pair-marginal relaxation (LP-2)
| file | purpose |
|---|---|
| `lp_relax.py`, `lp_profile.py` | the weak and strong relaxations on dead prefixes |
| `threshold.py`, `thr.jsonl`, `thr_bg.log` | the confirmation run: 2,447 sampled prefixes at orders 12-16 |
| `threshold_analysis.py`, `threshold_analysis_output.txt` | the transition table and logistic fits, regenerated from `thr.jsonl` |
| `lag_cores.py`, `lag_matching.py` | minimal sets of lags in a certificate; whether per-lag matching explains them |

## Other
- `midpoint/`: classification of midpoint states by short-lag signature, with a shuffled-label control.
- `independent/`: an independent implementation's replications, each a report (`.md`) and an archive.
- `cores_n12_d5_s1.json`: one recorded run of `mine_cores.py`.

Conclusion of the strand: every mechanism that refutes dead prefixes does so near 0.55n of the depth, where
the order-32 tree is widest. See `../NEGATIVE_RESULTS.md`.
