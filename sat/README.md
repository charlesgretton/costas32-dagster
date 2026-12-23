# CNF and DAG generation for Dagster

Dagster is a distributed SAT solver that takes a CNF together with a DAG describing how to decompose it.

- `gen_costas_dagster.py`: CNF and DAG generator for Costas instances; `selftest` checks the encoding against
  brute force on every permutation at orders 6, 7 and 8 (part of `make selftest`).
- `check_dagster_models.py`: decodes and independently verifies every model Dagster reports; nothing in it
  trusts the solver.
- `README_dagster.md`: how the three files are used.

The transpose-symmetric campaign of Paper 8 has its own generator in `../symmetric/sym32_sat/`.
