# Telescoping-sum propagation (Paper 5)

| file | purpose |
|---|---|
| `f3_complete.cpp` | the F3 benchmark under the full, frozen protocol (Stage 1) |
| `f3prime_solver.cpp`, `f3prime_results.json` | F3': the rule inside an exact search (Stage 2) and its recorded results |
| `ra_closure.cpp` | relation-algebra closure for the Costas network |
| `gen_benchmark12.cpp` | regenerates the order-12 benchmark of infeasible configurations |
| `verify_split.cpp` | independent completion test (row-ordered search) cross-checking the infeasible count |
| `regression_f3.sh` | regression guard for the two bugs that produced an earlier wrong verdict; part of `make selftest` |
| `tm_propagator.cpp` | the earlier F3 suite, superseded by `f3_complete.cpp`; kept because its two bugs are documented findings |
| `prop.py`, `exp1.py`, `exp2.py` | the Python reference propagator and early experiments |

Outcome: the rule is sound and passes the scientific gate; it fails the operational gate (slower in wall time).
