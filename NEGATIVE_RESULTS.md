# What was tried and did not work

Most of this investigation's results are negative. They are collected here so that nobody has to rediscover
them from ten papers. Each row gives the idea, what was measured, and where to find or rerun it. Claim ids
(P9-6, P10-2, ...) refer to `proofs/PROCEEDINGS_CLAIMS.md`.

The common pattern: every mechanism that prunes strongly does so in the same narrow band, at about 0.5n to
0.6n of the search depth. At order 32 that is depths 17-18, where the tree is already near its widest
(depth 20), so even a free, perfect rule acting there saves at most about nine-fold (P10-4).

## Propagation and relaxations

| idea | what was measured | verdict | where |
|---|---|---|---|
| Telescoping-sum rule T_m | Sound (proved). Tree 0.68-0.74 of the baseline at orders 11-13, but 12-18% slower in wall time. | Scientific gate passed, operational gate failed. | Paper 5; `propagation/`; `make selftest` |
| Heavy propagation in general (L3 shaving) | The incremental-only search explores 5.5-8.1 times more nodes and runs 53-63 times faster. | Cost per node dominates at these orders. | Paper 5; `propagation/f3prime_results.json` |
| Binary displacement arc consistency | Nodes fall 7.7-16.3 fold against plain search (orders 10-15) but about four-fold against forward checking; 93-97% of cuts lie in 0.54n-0.64n. Triggered selectively it is still 1.3-1.5 times slower; even at zero cost the ceiling is 2.0x (order 13) and 1.6x (order 14). | Fails the 1.25x gate; ceiling falls with order. Not retained. | Paper 10; P10-6, P10-7; `ordering/binac.c`, `abc/` |
| Pair-marginal linear relaxation (LP-2) | Refutes essentially every dead prefix beyond about 0.55n (no miss in 1,140) and almost none before 0.5n. | A real obstruction language, but it acts at the transition, not before it. | Paper 10; P10-1 to P10-4; `mining/threshold_analysis.py` |
| Triple consistency (next hierarchy level) | Moves the transition by about one column at order 12; 2 of 22 at depth 5 against a 90% gate; could not be run at order 32. | Does not reach early prefixes. | Paper 10; P10-5 |
| Hall's condition on columns and rows | Catches 0-2% of dead prefixes at mid-depth. | No power where it would matter. | Paper 10; P10-15 |
| Chain-filtered Hall analysis; splitting on tight sets | Deficiencies appear only near 0.57n; splitting increased work on all 49 prefixes tested. | Same band; splitting harmful. | Paper 10; P10-16 |
| Lag-moment (sum-of-squares) inequalities | Satisfied by 95.9% of random order-32 permutations, and by N32. | Aggregates lose which values are occupied. | Paper 10; P10-13; `algebra/moment_cuts.py` |
| Half-lag check (lags up to floor((n-1)/2) only) | Identical tree; about 5% rate gain without symmetry pruning, none with it. | Correct, marginal. | Paper 9; P9-9 |

## Proof systems

| idea | what was measured | verdict | where |
|---|---|---|---|
| Reusing learnt clauses across sibling cubes | 8-18% fewer conflicts over 36 order-16 cubes. | Too small to change anything. | Paper 10; P10-11; `learnt/` |
| CDCL finding shorter refutations than search | 1.2-1.6 native nodes per conflict at orders 14-16; no prefix with even a five-fold advantage. | No. | Paper 10 |
| Cutting planes (Exact) | About one conflict per native node at orders 12-14. | No shorter reasons than search. | Paper 10; P10-12 |
| SAT for the symmetric case | Complete, but about 490 times the cost of the direct search. | The decomposition is of methodological interest only. | Paper 8; P8-3 |

## Obstruction mining and classification

| idea | what was measured | verdict | where |
|---|---|---|---|
| Recurring minimal obstructions ("forbidden shapes") | Obstructions against random permutations look the same (91% dead, 352 four-dot sets) as against Costas arrays (86%, 319). No shape is infeasible at every position at orders 12 and 13. | Reproduced by sparsity alone. | Paper 10; P10-9 |
| Classifying midpoint states by short-lag signatures | Empty classes cover 9.35% of states, against 8.3-9.0% with shuffled labels. | Almost entirely a sparsity artefact. | Paper 10; P10-14 |
| Compiling the early search (depth 3 to midpoint) | 96-98% of depth-3 prefixes are completable at orders 12-14; at most a 1.3x saving. | Nothing to prune early at these orders. | Paper 10; P10-16 |
| Residue caps at every level, in both orientations, with toroidal multiplicity counts | All levels, and the toroidal counts, follow from one condition: each residue mod n at most twice in each difference row. It is restrictive (none of 2,000 random order-32 permutations passes; N32 fails), but a non-Costas order-32 permutation of defect 61 satisfies all of it. | Cannot prove non-existence. What it omits is the two wrap bits per pair, and with those it is the Costas condition itself. | Paper 7; P7-1, P7-2; `tools/verify_residue_witness.py` |
| Admissible windows (toroidal translates that are again Costas) | At orders 28-30 every multi-window array but eight is a Welch array or has the one-gap form. At orders 11-13 most multi-window arrays are of neither form; the form does not force a second window (order 11); the unit-translation converse fails (order 7). | An association at large orders, nothing more; no constraint on a single-window array. | Paper 7; P7-3; `dyadic/residue_condition_study.py` |
| Additive-node polynomial screening | Assigns known algebraic arrays the same statistics as random permutations. | No discriminating power. | consolidated report |
| Unconditioned m_2 minimisation; survivor-hypergraph escape; inverted construction search | See the report's structural-approaches section. | Closed. | consolidated report; `dyadic/`, `structure/` |

## Discovery

| idea | what was measured | verdict | where |
|---|---|---|---|
| Local repair of the near miss N32 | Minimum defect 6 over all 496 transpositions of two columns, all 122,760 products of two *distinct* transpositions (disjoint or sharing a column; applying the same one twice returns N32 and is not counted), all 9,920 three-cycles, and all 10,912 relocations of a contiguous block to a different position. Among block reversals and rearrangements of the collision kernel, defect 2 recurs only at the reversal of the whole array (a symmetry image) and at the identity. The known Costas arrays tested as controls are more isolated still (one swap at least 10). | A golf-course landscape: defect gives no gradient. | Paper 2; P2-1; `discovery/`; `tools/verify_near_miss.py` |
| Modular index transformations of N32 | All 20 units, all 8 images: only the trivial ones keep defect 2; the rest give 19-42. | Nothing nearby. | `discovery/README.md` |
| Two-point augmentation of order-30 arrays | Complete over the 664 generated cores, which equal the order-30 census reported by Qin and Li (December 2026); best result is N32. | Closed for every order-30 array, if that census is complete. | Paper 2; `rung/`; `tools/check_order30.py` |

## Hardware

| idea | what was measured | verdict | where |
|---|---|---|---|
| Unrestricted order-32 search on CPUs | About 1.9e5 core-years with the engineered search; roughly 3e4 by scaling the search that enumerated order 30 in 2026. | Not recommended. | Paper 9; P9-1 to P9-6 |
| GPU search | Validated before hardware; not run. | Untested. | `gpu_experiment/` |

## One positive control

Corner reduction predicts the feasibility of every corner triple exactly at orders 13, 14 and 15, with no
refitting (P10-10). The mining apparatus does recover real cross-order structure when it exists; what it
recovers is the corner surgery already used in Paper 2.
