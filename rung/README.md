# Augmentation ladder (Papers 2 and 3)

| file | purpose |
|---|---|
| `costas_rung.cpp` | the augmentation-rung search and catalogue generator (`selftest`, `cat`, `run` modes) |
| `merge_rung.py` | fail-closed merge of work units: no exhaustive verdict unless every unit reports `EXHAUSTED` with consistent parameters and exact coverage |
| `one_dot.cpp` | one-dot augmentation of the generated order-30 cores (rung 1) |
| `wp_p5.cpp`, `wp_p5_three.cpp` | two-point augmentation from the algebraic order-30 cores, and its three-point extension from order-29 cores |
| `results/` | recorded outputs: rung 3 over the 148 algebraic cores and over the 164-array census, the rung 4 summary and its 89 raw units (`rung4_units.tar.gz`), and two parameter sweeps |

The top-level README's "Reproducing the runs" section gives the commands.
