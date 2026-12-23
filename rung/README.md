# Augmentation ladder (Papers 2 and 3)

| file | purpose |
|---|---|
| `costas_rung.cpp` | the augmentation-rung search and catalogue generator (`selftest`, `cat`, `run` modes) |
| `merge_rung.py` | fail-closed merge of work units: no exhaustive verdict unless every unit reports `EXHAUSTED` with consistent parameters and exact coverage |
| `one_dot.cpp` | one-dot augmentation of the generated order-30 cores (rung 1) |
| `wp_p5.cpp` | **superseded**: an earlier two-point search over a 660-array order-30 catalogue that lacks four corner-dot Lempel arrays. It first found the defect-2 candidate; Paper 2's result is the `costas_rung` sweep over all 664 |
| `wp_p5_three.cpp` | three-point extension from order-29 cores |
| `results/` | recorded outputs: rung 3 over the 148 algebraic cores and over the 164-array census, the rung 4 summary and its 89 raw units (`rung4_units.tar.gz`), and two parameter sweeps |

The top-level README's "Reproducing the runs" section gives the commands.

The 664 order-30 cores (`costas_rung cat 30`, recorded as `../catalogues/cat30_generated664.txt`) are
byte-identical to the census reported by Qin and Li in December 2026. `python3 ../tools/check_order30.py`
verifies that and reruns the two-point sweep. The engine refuses a catalogue that is empty or has a line
it cannot parse, since a sweep over a shrunken catalogue would still end with `STATUS EXHAUSTED`.

Catalogue syntax: one array per line as integers separated by spaces or tabs; blank lines and lines
starting with `#` are ignored; a `#` comment may follow an array. Anything else after the integers is an
error.

To certify a minimum defect and how often it is attained, run with `--full --no-prune`. Core-first pruning
skips configurations whose core dots already collide: that keeps the count of Costas arrays exact, but a
skipped configuration could still attain the minimum positive defect.
