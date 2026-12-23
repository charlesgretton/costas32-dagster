# Standing assumptions and what is not certified

The proceedings state these where they arise. They are gathered here because a reader deciding how far to
rely on a result needs them in one place. Nothing here is new; where a point is a gap in the released
record rather than in the mathematics, it is also listed under `known_gaps` in `proofs/STATUS.json`.

## External premises

1. **The published censuses of orders 28 and 29 are complete.** Paper 3's exclusions quantify over them, and
   Paper 4 verifies the order-29 arrays but cannot verify that none is missing.
2. **The order-30 census is taken as reported.** Paper 2's exclusion runs over the 664 generated algebraic
   cores. Qin and Li (December 2026) report that these are all the Costas arrays of order 30, and their
   published list is byte-identical to the generated catalogue. Their enumeration was not rerun here and
   its search is not proof-certified, so "no order-30 deletion minor" is conditional on it. Order 31 has
   not been enumerated.
3. **The cost reported for the 2011 order-29 enumeration** (366.55 CPU-years) is taken as given. The estimate
   that the 2011 method would need about 1e4 core-years at order 32, and that it was at least 36 times more
   efficient than the search measured here, both rest on it.
4. **Single periodicity** at order 32 remains open pending the Golomb-Taylor conjecture (Paper 1).

## Computational results are not certified

5. **Software correctness.** Except where a paper says otherwise, results rest on released and tested
   software, in places independently re-implemented, not on machine-checked proofs.
6. **SAT verdicts carry no proofs.** Every UNSAT verdict of Paper 8's SAT campaign is solver exhaustion; no
   DRAT or LRAT proof was logged. The direct search determines the same result independently.
7. **Rosić's DRAT-checked exclusion** of Costas arrays within Hamming distance 12 of N32 is reported in
   Paper 2 and was not rechecked; the 3.79 GB proof package is held outside the published record.
8. **Lean coverage is partial.** Three of the 35 report claims are fully proved in Lean and two have
   formalised cores. For the order-29 census, the 23 seeds are kernel-checked but the aggregate build was
   not completed, and the correspondence between the proved T_m rule and its C++ implementation is not
   proved.
9. **Cutting-planes refutations were not logged**, and no Farkas certificates were extracted from the
   pair-marginal relaxation: its refutations are solver outputs.

## Statistical and extrapolated claims

10. **Tree sizes are estimates.** The order-32 tree sizes come from Knuth and stratified estimators,
    validated against exact counts of subtrees and of whole trees at small orders.
11. **The LP-2 transition at orders 24 to 32 is an assumption.** It was measured at orders 12 to 16, and
    for binary consistency at orders 18 and 20. The order-32 ceiling of about nine-fold depends on the
    transition staying near 0.55n.
12. **Completeness of LP-2 beyond the transition is in sample only**: no miss among 1,140 dead prefixes, an
    approximate 95% upper bound of 0.26% on the miss rate. Its soundness, by contrast, holds by argument.
13. **The extinction model (Paper 6) is conditional on its functional form.** A cubic fits the same points
    better and extrapolates the other way.
14. **Timings are machine-dependent.** Node counts, solution counts and hashes are not.

## Novelty

15. **Paper 8's result was already known** (1993, 2009); this was discovered after the campaign.
16. **N32 was publicly documented first by Rosić** (19 August 2026). No priority is claimed.
17. **The other strands have not been checked against the literature as thoroughly.** The half-lag
    observation in particular is likely known.

## Gaps in the released record

18. The SAT campaign's final inventory of all 44,947 regions and the direct search's per-task result files
    are not in the repository (P8-3, P8-1).
19. Five figures in Papers 9 and 10 have no recorded output file (P9-6, P10-4, P10-9, P10-14, P10-15).
20. Paper 10 gives 483 completable prefixes where the recorded data hold 487 (P10-1).

Material referred to in the proceedings and missing from the repository may be requested from the
corresponding author, Charles Gretton (charles.gretton@anu.edu.au). It was not feasible to release
everything: some raw logs, per-task result files and complete ledgers are not included.
