# Dyadic defect filtration (Paper 7)

| file | purpose |
|---|---|
| `dyadic_profile.py` | the filtration at order 32; `verify` checks the diagonal parity floor (part of `make selftest`) |
| `m2_clique_search.py` | signed-clique exhaustion establishing m_2 >= 1 (part of `make selftest`) |
| `verify_dyadic_caps.py`, `dyadic_caps_result.json` | certificate check that unlabelled dyadic residue caps do not characterise the Costas property at order 32 |
| `escape_system.py` | the conditioned dyadic test |
| `anneal.cpp`, `anneal2.cpp`, `m2_milp.py`, `m2_small.py` | stochastic and MILP searches for m_2; exploratory, not proof-certifying |
| `costas_arrays_order32_research_record.tex` | the research record of this strand |

The unconditioned m_2 programme is closed as a route to order 32. The MILP scripts need `scipy`.
