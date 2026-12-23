# Claims of Papers 2 and 8-10 and their evidential basis

The registries in `INVENTORY.md` (consolidated report, Papers 1-7) and `../symmetric/CLAIMS.md` (the early
transpose-symmetric programme) stop before the direct-search campaign and Papers 9 and 10. This file covers
what they omit. It is generated from the `proceedings_claims` list of `STATUS.json` by
`tools/gen_proceedings_claims.py`; `make registry-check` verifies that it is current, that every file named
here exists, and that each pinned file still has its recorded hash.

Evidence classes: **D** deductive; **F** finite computation with a complete terminal status; **F+** the same,
by two independent implementations; **M** measurement; **S** sampled or estimated, with stated error.

The last column says whether the output behind the number is in the repository. *Not recorded* means the
script is released but the paper's figure cannot be compared with a recorded run. Material missing from
the repository may be requested from the corresponding author (see the top-level README).

| id | paper | class | claim | basis | output |
|---|---|---|---|---|---|
| P2-1 | 2 | F | N32 has exactly two repeated displacements, forming one parallelogram on columns 0, 1, 17, 18. The minimum defect is 6 over each of: all 496 transpositions of two columns; all 122,760 products of two distinct transpositions (disjoint or sharing a column; the same transposition twice, which is the identity, is not among them); all 9,920 three-cycles; and all 10,912 relocations of a contiguous block of columns to a different position. Of the 496 reversals of a contiguous block, only the reversal of the whole array, a symmetry image, has defect 2. Of the 24 rearrangements of the four kernel dots and the 3,360 of the kernel plus one further dot, only the identity has defect 2. | `discovery/landscape.c`; `discovery/landscape_N32.txt`; `discovery/README.md` | output recorded |
| P2-2 | 2 | F | The 664 generated order-30 cores are byte-identical to the list of Costas arrays of order 30 published with the enumeration reported by Qin and Li (2026). The two-point augmentation sweep over them, without core-first pruning, scores all 326,709,248 configurations: none is a Costas array of order 32, none has defect 1, and exactly 8 have defect 2. Independently of that enumeration: none of the eight order-31 Costas arrays of rung k=1 is a deletion minor of an order-32 Costas array (each has a parent among the 664; a direct unpruned sweep of their 8,192 one-dot augmentations finds none). Conditionally on that enumeration being complete: no order-32 Costas array has any Costas deletion minor of order 30. | `rung/costas_rung.cpp`; `catalogues/cat30_generated664.txt`; `catalogues/near_miss_order32.json`; `tools/check_order30.py`; `literature/literature_search_2022_2026.md` | deterministic; rerun by the self-test |
| P8-1 | 8 | F+ | No transpose-symmetric Costas array of order 32 exists (direct search: 21,727 tasks, 135,486,910,196 nodes, 0 arrays). | `symmetric/campaign32/inv32.cpp`; `symmetric/campaign32/merge.py`; `symmetric/campaign32/results_181675851/summary.json`; `symmetric/campaign32/results_181675851/progress.log`; `symmetric/campaign32/postrun/independent_check.py` | summary recorded; raw results not in repository |
| P8-2 | 8 | F | Split-and-merge of the involution search reproduces the unsplit node and array counts exactly at orders 16, 18, 20, 22, 24 (arrays 40, 20, 8, 10, 0). | `symmetric/campaign32/selftest.sh`; `symmetric/campaign32/inv32.cpp` | deterministic; rerun by the self-test |
| P8-3 | 8 | F | SAT determination of the same result over the partition into 44,947 regions: every region is reported unsatisfiable, uncertified (no proofs logged). | `symmetric/sym32_sat/regions.csv`; `symmetric/sym32_sat/ledgers/f2_campaign_all.csv`; `symmetric/sym32_sat/ledgers/sample_inventory.csv`; `symmetric/sym32_sat/VALIDATION.json`; `symmetric/sym32_sat/RUN_PROTOCOL.md` | partly recorded |
| P9-1 | 9 | S | The left-to-right order-32 search tree (vertical-flip symmetry only) has 1.538e20 nodes, relative standard error 0.07%. | `estimate/costas_tree.c`; `estimate/estimate_results.json`; `estimate/cluster_results/probe_181589907/summary.json` | output recorded |
| P9-2 | 9 | M | Estimator validation: 96 of 96 depth-8 and 96 of 96 depth-9 subtrees counted exactly; summed estimate over summed exact count 0.996 and 1.000. | `estimate/cluster_results/probe_181589907/summary.json` | output recorded |
| P9-3 | 9 | M | Node rate of the first search: 3.71e6 nodes per second on one core, 3.14e6 per core with all 104 cores loaded (slowdown 1.18). | `estimate/cluster_results/probe_181589907/summary.json`; `estimate/estimate_results.json` | output recorded |
| P9-4 | 9 | M | Cost of that search at order 32: about 1.3e6 to 1.5e6 core-years. | `estimate/estimate_results.json`; `estimate/cluster_results/probe_181589907/summary.json` | output recorded |
| P9-5 | 9 | M | At order 29 the 2011 enumeration was at least 36 times more efficient than this search. | `estimate/estimate_results.json` | output recorded |
| P9-6 | 9 | S | Engineered search: bit-parallel rate 1.68e7 nodes per second (5.0x); with lex-leader pruning by all eight symmetries the order-32 tree is 7.22e19 nodes; about 1.9e5 core-years. | `ordering/fast.c`; `ordering/sym.c`; `ordering/README.md` | **not recorded** |
| P9-7 | 9 | F | The symmetry-pruned search returns exactly one array per class: class counts 277, 555, 990, 1616, 2168, 2467 at orders 10 to 15. | `ordering/sym.c`; `ordering/sym_vs_fast.txt` | output recorded |
| P9-8 | 9 | F | Node counts of the search under four column orders, orders 10 to 14. | `ordering/orders.c`; `ordering/results_10_14.txt` | output recorded |
| P9-9 | 9 | F | Half-lag variant (lags up to floor((n-1)/2) only) explores the identical tree. | `ordering/halflag.c`; `ordering/fast_halflag.c` | deterministic; rerun by the self-test |
| P10-1 | 10 | S | The pair-marginal relaxation cut no completable prefix in the confirmation sample. | `mining/thr.jsonl`; `mining/threshold.py`; `mining/threshold_analysis_output.txt` | output recorded |
| P10-2 | 10 | S | The share of dead prefixes the relaxation refutes rises from near 0 to 100% between about 0.50n and 0.60n at orders 12 to 16; alpha90 between 0.512 and 0.557; fraction model negative log-likelihood 314.0 against 605.8; no miss among 1,140 dead prefixes beyond the transition. | `mining/thr.jsonl`; `mining/threshold_analysis.py`; `mining/threshold_analysis_output.txt` | output recorded |
| P10-3 | 10 | S | An independent implementation reproduces the transition and the weak/strong contrast at orders 12 to 14. | `mining/independent/independent_costas_lp_assessment_v2.md`; `mining/independent/independent_costas_lp_assessment_v2.tar.gz` | output recorded |
| P10-4 | 10 | S | Order-32 frontier: a rule complete at cut depth 16, 17, 18, 19 saves at most 28x, 8.7x, 3.6x, 1.9x even at zero cost; the widest level is depth 20. | `ordering/frontier.c`; `ordering/levels.c` | **not recorded** |
| P10-5 | 10 | S | Triple consistency (order 12): certifies 12 of 12 sampled dead prefixes at depth 6 and 2 of 22 at depth 5; no live control cut. | `mining/independent/independent_costas_triple_assessment.md`; `mining/independent/independent_costas_triple_assessment.tar.gz` | output recorded |
| P10-6 | 10 | F | Nodes of the left-to-right search with no lookahead, forward checking and binary displacement consistency at orders 10 to 15; reduction 7.7x to 16.3x; identical solution counts. | `ordering/binac.c`; `ordering/binac_10_15.txt` | output recorded |
| P10-7 | 10 | M | A/B/C test: triggered binary consistency is 1.3 to 1.5 times slower than forward checking at orders 13 and 14; zero-cost ceiling 2.0x and 1.6x; the 1.25x gate is not met. | `abc/abc.c`; `abc/VALIDATION.txt`; `abc/README.md` | partly recorded |
| P10-8 | 10 | S | Orders 18 and 20: binary consistency refutes 1 of 24 prefixes at half depth and about three quarters near 0.55n. | `mining/independent/orders18_20/ac_lp_transition_18_20.json`; `mining/independent/orders18_20/ac_lp_transition_18_20.py` | output recorded |
| P10-9 | 10 | S | Negative control: minimal obstructions against random permutations (91% dead, 352 four-dot) resemble those against Costas arrays (86%, 319) on the same 400 prefixes. | `mining/controls.py`; `mining/mine_cores.py` | **not recorded** |
| P10-10 | 10 | F | Corner reduction predicts the feasibility of every corner triple: 8,676 of 8,676, 12,132 of 12,132 and 16,513 of 16,513 at orders 13, 14, 15; plain lower-order infeasibility explains none of the 1,599 infeasible triples. | `mining/boundary_lift.py`; `mining/boundary_lift_13_15.txt` | output recorded |
| P10-11 | 10 | M | A persistent CDCL solver per sibling family saves 8 to 18% of conflicts over 36 order-16 cubes. | `learnt/pilot16.txt`; `learnt/pilot_incremental.py` | output recorded |
| P10-12 | 10 | M | Cutting planes (Exact) refute every sampled dead prefix at about one conflict per native node (medians 1.3, 1.2, 0.9 native nodes per conflict at orders 12, 13, 14). | `mining/exact_pilot_n12.json`; `mining/exact_pilot_n13.json`; `mining/exact_pilot_n14.json`; `mining/exact_pilot.py` | output recorded |
| P10-13 | 10 | S | Lag-moment inequalities are satisfied by 95.9% of 20,000 random order-32 permutations, by N32 and by the Paper 7 witness. | `algebra/moment_cuts.py`; `algebra/moment_cuts_n32.txt` | output recorded |
| P10-14 | 10 | S | Midpoint signature classes with no completable state cover 9.35% of the 987,664 order-12 midpoint states, against 8.3 to 9.0% with shuffled labels. | `mining/midpoint/null_test.py`; `mining/midpoint/prefixes.c`; `mining/independent/midpoint_programme.tar.gz` | **not recorded** |
| P10-15 | 10 | S | Hall's condition on unplaced columns catches 0 to 2% of dead prefixes at mid-depth and 62% at depth 9 of 12. | `mining/hall_test.py` | **not recorded** |
| P10-16 | 10 | S | Chain-filtered Hall deficiencies, splitting on tight sets, and the depth at which completion is decided (independent implementation). | `mining/independent/independent_costas_paired_hierarchy.md`; `mining/independent/independent_costas_overlapping_windows.md`; `mining/independent/independent_costas_dyadic_labelled.md` | output recorded |

## Notes

- **P2-1.** Deterministic, under a second. The self-test compares the program's whole output with the recorded file and asserts each bound separately, so every neighbourhood named in the claim is checked. The identity statements for reversals and kernel rearrangements were verified by a separate script on 2026-12-23. Rosić's DRAT-checked exclusion of the Hamming-12 neighbourhood is reported in Paper 2 and not rechecked. Rerun: `make selftest-papers9-10`.
- **P2-2.** Deterministic, about 20 seconds; run by the self-test. The comparison was made on 2026-12-23 with the files of version 2 of the deposit (doi:10.5281/zenodo.24750834) and is recorded as the SHA-256 of their list. EXTERNAL PREMISE for the conditional statement only: completeness of the Qin-Li enumeration, which was not rerun here and whose search is not proof-certified. Rerun: `python3 tools/check_order30.py`.
- **P8-1.** Known since 1993 and confirmed in 2009; no novelty claimed. Second implementation: the SAT campaign (P8-3). GAP: the per-task result files are not in the repository; summary.json is a transcription and says the full results directory remains on the cluster. Rerun: `qsub symmetric/campaign32/run_campaign.pbs  (about 20 core-hours)`.
- **P8-2.** Reproduced on 2026-12-23 at all five orders. Rerun: `make selftest-campaign`.
- **P8-3.** GAP: the repository holds the ledger of the 256 regions with two fixed points and of the 225-region sample. The final inventory of all 44,947 regions and the solver logs are not in the repository, although the volume's availability statement says the ledgers are released. Solver exhaustion, not proof-certified. About 490 times the cost of the direct search.
- **P9-1.** Knuth and stratified estimators; five local and eight cluster estimates agree. Rerun: `estimate/run_estimates.sh`.
- **P9-2.**  Rerun: `estimate/cluster/probe.pbs`.
- **P9-3.** Machine-dependent.
- **P9-4.** Derived from P9-1 and P9-3.
- **P9-5.** Rests on the 366.55 CPU-years reported for the 2011 enumeration.
- **P9-6.** GAP: the order-32 rate and the three estimates of the pruned tree are stated in Paper 9 only; no output file is recorded in the repository. Rerun: `build/ordering/fast rate 32 60; build/ordering/sym knuth 32 PROBES SEED`.
- **P9-7.** Orders 10 to 12 reproduced on 2026-12-23 and checked against the published class counts. Rerun: `make selftest-papers9-10`.
- **P9-8.** Orders 10 to 12 reproduced on 2026-12-23. Solution counts differ between modes at odd orders by design (the symmetry cut is on the first placed column). Rerun: `make selftest-papers9-10`.
- **P9-9.** Orders 10 to 12 reproduced on 2026-12-23; the paper reports orders 10 to 15. The theorem is likely known. Rerun: `make selftest-papers9-10`.
- **P10-1.** DISCREPANCY: the recorded data hold 487 completable prefixes, none cut; Paper 10 says 483. The conclusion is unaffected; the count in the text should be checked. Rerun: `python3 mining/threshold_analysis.py`.
- **P10-2.** Table and fits regenerated from the recorded samples on 2026-12-23; they equal Paper 10's. Rerun: `python3 mining/threshold_analysis.py`.
- **P10-4.** GAP: per-depth estimates are stated in Paper 10 only; no output file is recorded. That the transition stays near 0.55n at orders 24 to 32 is an assumption.
- **P10-6.** Output was not recorded before; rerun on 2026-12-23, and all fifteen node counts equal Paper 10's table. Rerun: `build/ordering/binac MODE N`.
- **P10-7.** Solution-set identity across A, B, C is recorded and re-checked by the self-test. The timings are stated in abc/README.md and Paper 10; no timing log is recorded. Rerun: `build/abc/abc CFG N full`.
- **P10-9.** GAP: output not recorded; the seed used for the table is not recorded either. Rerun: `python3 mining/controls.py 12 5 400 SEED`.
- **P10-10.** Output was not recorded before; rerun on 2026-12-23 and equal to Paper 10's table. Rerun: `python3 mining/boundary_lift.py`.
- **P10-12.** Proofs were not logged.
- **P10-13.** Output was not recorded before; rerun on 2026-12-23 (fixed seed): 19,180 of 20,000. Rerun: `python3 algebra/moment_cuts.py`.
- **P10-14.** GAP: the recomputation's output is not recorded outside the archive. Rerun: `python3 mining/midpoint/null_test.py`.
- **P10-15.** GAP: output not recorded. Rerun: `python3 mining/hall_test.py N DEPTH SAMPLES SEED`.
