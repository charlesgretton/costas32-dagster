# Dyadic defect filtration (Paper 7)

| file | purpose |
|---|---|
| `dyadic_profile.py` | the filtration at order 32; `verify` checks the diagonal parity floor (part of `make selftest`) |
| `m2_clique_search.py` | signed-clique exhaustion establishing m_2 >= 1 (part of `make selftest`) |
| `verify_dyadic_caps.py`, `dyadic_caps_result.json` | certificate check that unlabelled dyadic residue caps do not characterise the Costas property at order 32 |
| `residue_condition_study.py`, `residue_condition_study.json` | the residue condition, toroidal counts and admissible windows: every table of Paper 7's last section, regenerated in about a minute |
| `weak_costas_search.c`, `weak_costas_search_log.txt` | local search for permutations satisfying the residue condition in both orientations; found the order-32 witness (`../catalogues/residue_witness_order32.json`, checked by `../tools/verify_residue_witness.py`) |
| `escape_system.py` | the conditioned dyadic test |
| `anneal.cpp`, `anneal2.cpp`, `m2_milp.py`, `m2_small.py` | stochastic and MILP searches for m_2; exploratory, not proof-certifying |
| `costas_arrays_order32_research_record.tex` | the research record of this strand |

The unconditioned m_2 programme is closed as a route to order 32. The MILP scripts need `scipy`.
