# Costas arrays of order 32 — virtual proceedings and code

Orders 32 and 33 are the smallest for which the existence of a Costas array is
unknown. This repository is the record of a systematic investigation of
order 32: a volume of ten self-contained papers, the tools that produced its
results, the catalogues those tools consume, and the recorded outputs that are
available. The record is not complete: `ASSUMPTIONS.md` and the registry in
`proofs/` list the outputs that are missing. For anything missing, contact the
corresponding author (see "Missing material" below).

**Start with `proceedings/costas32_proceedings.pdf` (101 pages).** It supersedes
the consolidated report (`report/costas32_report.pdf`, 54 pages) and the
symmetric-campaign report (`symmetric/costas32_symmetric_report.pdf`, 37 pages),
which are kept as the sources Papers 1–8 were assembled from.

> The investigation does not resolve existence at order 32. It excludes circular
> arrays, transpose-symmetric arrays, arrays with an order-28 or order-29 Costas
> deletion minor, and two-point augmentations of the 664 known order-30 arrays.
> Single periodicity remains open. An enumeration of order 30 reported by Qin and
> Li in December 2026 finds that those 664 are all the Costas arrays of order 30;
> if it is complete, no order-32 array has a Costas deletion minor of order 28,
> 29 or 30. The transpose-symmetric exclusion re-determines a result known since
> 1993. Nothing here controls the arrays outside these classes, and exhaustive
> enumeration of all order-32 permutations remains far out of reach.

**About the name.** *Dagster* is the distributed SAT solver used for the hard
regions of the transpose-symmetric SAT campaign (Paper 8; `sat/`,
`symmetric/sym32_sat/`). It is one tool among several here, not the subject of
the repository.

## The ten papers

| | result | standing | code and data |
|---|---|---|---|
| 1 | No known construction reaches order 32; no circular Costas array of order 32 exists. | Mostly from the literature; single periodicity open pending the Golomb–Taylor conjecture. | `algebraic/`, `literature/` |
| 2 | No order-32 array is a two-point augmentation of the 664 generated algebraic order-30 cores; the closest miss, N32, has a complete genealogy. | Computational. The generated set is byte-identical to the order-30 census reported by Qin and Li (Dec 2026), so if that census is complete no order-32 array has an order-30 Costas deletion minor. N32 was publicly documented by Rosić (19 Aug 2026); no priority is claimed. His DRAT-checked exclusion of Costas arrays within Hamming distance 12 of it is reported, not rechecked here. | `rung/`, `discovery/`, `catalogues/cat30_generated664.txt` |
| 3 | No order-32 array contains an order-29 or an order-28 Costas deletion minor. | Computational; quantifies over complete published censuses. | `rung/`, `catalogues/` |
| 4 | The order-29 census, reconstructed and independently verified. | Partly kernel-checked in Lean; completeness rests on the published enumeration. | `catalogues/`, `proofs/` |
| 5 | A telescoping-sum propagation rule, proved sound. | Passes a frozen benchmark; slows exact search in practice. | `propagation/` |
| 6 | A first-moment model forecasting about 1e-4 sporadic classes at order 32. | Conditional forecast; an equally good fit diverges. | `report/` |
| 7 | At least 112 of the 240 diagonal second differences of any order-32 permutation are even. | Proved; does not bear on existence. | `dyadic/` |
| 8 | No transpose-symmetric Costas array of order 32 exists. | **Known since 1993**, confirmed in 2009; determined independently here twice, by SAT and by exhaustive direct search. | `symmetric/`, `sat/` |
| 9 | An exhaustive order-32 search would take about 1.5e6 core-years as first written, about 1.9e5 once engineered. | Measured, with validated estimators; the faster 2011 method would need an estimated 1e4 core-years. | `estimate/`, `ordering/`, `gpu_experiment/` |
| 10 | Late dead prefixes are refuted by a pair-marginal linear relaxation; nothing tested refutes earlier prefixes more cheaply than search. | Sampled and independently replicated; caps any rule acting at the transition at about nine-fold at order 32. | `mining/`, `abc/`, `learnt/`, `algebra/` |

Two cautions from the volume's preface apply throughout. Most results are
computational: they rest on released, tested and in places independently
re-implemented software, not on formal certification, except where a paper says
so. And the novelty of strands other than Paper 8 has not been checked against
the literature as thoroughly as Paper 8's was; read it with that in mind.

![checks](https://github.com/charlesgretton/costas32-dagster/actions/workflows/ci.yml/badge.svg)

## Version

See `VERSION` and `CHANGELOG.md`. `make manifest` regenerates `MANIFEST.sha256`, which every
released archive should carry.

## Quick start

```bash
make                      # builds the C++ tools of the consolidated report
make selftest             # seven independent checks; all must pass before trusting anything
make selftest-papers9-10  # exact-integer cross-checks of the tools behind Papers 2, 8, 9 and 10
make selftest-all         # both, plus the proceedings and release checks
```

`DEPENDENCIES.md` lists what each part needs; the two self-tests need only a compiler and Python.
`make selftest-campaign` runs the order-32 campaign's own self-test at all five orders (a few minutes).

The sections from here to "Catalogues" document the consolidated report
(Papers 1–7) in detail. Papers 8–10 are documented in `symmetric/README.md`,
`symmetric/campaign32/README.md`, `estimate/README.md`, `ordering/README.md`,
`abc/README.md` and `discovery/README.md`.

`make selftest` runs: the rung engine reproducing the published k=1 and k=2
results; both coordinate screens recovering degree 1 for Welch and Golomb
including GF(2^5); the SAT encoder agreeing with brute force on every permutation
at N=6,7,8; the diagonal parity floor holding identically; the signed-clique
exhaustion establishing m_2 >= 1; and the F3 regression guard, which fails loudly
if either of the two fixed propagator bugs reappears.

## Results, and what produced them

### Census-complete theorems

| result | evidence | tool |
|---|---|---|
| No order-32 Costas array contains an **order-29** Costas deletion minor | 565,836,800 placements over all 164 arrays / 23 classes, `CENSUS MATCH` | `rung/` |
| No order-32 Costas array contains an **order-28** Costas deletion minor | 115,087,822,400 placements over all 712 arrays / 89 classes, 89 units all `EXHAUSTED` | `rung/` |

The two are **logically independent**: deriving either from the other needs a
hereditary-minor property that the order-28 heredity measurement shows is far
from automatic (a single corner deletion preserves the Costas property 14.6% of
the time). They close different extension channels.

The k=2 rung runs over the 664 generated order-30 cores. When it was run, order 30
had not been enumerated. Qin and Li have since reported an exhaustive enumeration
(Zenodo, doi:10.5281/zenodo.24386513; OEIS A008404 and A001441): 664 arrays in 85
classes, none sporadic. Their published list (version 2 of the deposit,
doi:10.5281/zenodo.24750834) is byte-identical to
`catalogues/cat30_generated664.txt`. `python3 tools/check_order30.py` reruns the
sweep on it without core-first pruning, scoring all 326,709,248 configurations:
defects 0, 1 and 2 occur 0, 0 and 8 times.

What does not depend on their census: no order-32 Costas array is a two-point
augmentation of any of the 664, and none has any of the eight order-31 arrays of
rung k=1 as a deletion minor (each has a parent among the 664; a direct sweep of
their 8,192 one-dot augmentations confirms it). What does depend on it: that no
order-32 array has *any* Costas deletion minor of order 30. Their enumeration was
not rerun here.

### F3: telescoping-sum propagation — passed a prospectively frozen gate

The one prospectively gated positive result in the investigation.

```
benchmark  B_{12,6}  every Costas-valid SIX-LEADING-COLUMN prefix at order 12
                     (not arbitrary six-cell assignments)
                     304,288 valid / 296,656 infeasible / 7,632 completable
                     split independently reproduced by a second completion procedure
baseline   D_B = D_RA u D_L3          77,074   (25.98%)
candidate  D_T = D_B + T_m rule      117,880   (39.74%)
marginal   |D_T \ D_B|                40,806
gate       >= ceil(1.104167*|D_B|) = 85,103     -> PASS
cost       declared propagation-work ratio 1.050 -> within 2x
soundness  0 rejections of 7,632 completable prefixes -> PASS
```

The inference rule is **proved sound**, not merely validated: the telescoping
identity sum_i (s_{i+m} - s_i) = (sum of last m) - (sum of first m) holds for
every sequence, the k undetermined differences are distinct because the
completion is Costas, and both interval constructions are outer approximations,
so disjointness can never be manufactured.

Two implementation bugs produced an earlier wrong verdict and are recorded as
findings: singleton shaving was a silent no-op, and RA rejected every input. The
second was caught immediately by the complete positive arm — which supports a
general point. **Testing only known-infeasible configurations can measure
detection power but cannot establish even empirical soundness.**

### F3': does it reduce an actual search?

One solver, three propagator flags, every non-propagation choice identical, and
an invocation schedule declared a priori and never tuned.

```
 n   solutions      N_inc      N_L3   N_L3+Tm   R_tree  W ratio    t_L3   t_L3+Tm
11       4,368  1,437,514   379,290   259,414    0.316    1.055     5.0s     5.9s
12       7,852  6,977,361 1,522,289 1,119,809    0.264    1.047    31.8s    36.8s
13      12,828 33,831,238 5,785,132 4,175,962    0.278    1.037   174.4s   197.1s
```

Solution-set identity is established **exactly**: each mode emits every solution
in canonical form and the sorted files are compared byte for byte. All three
modes produce identical files at orders 11, 12 and 13 (sha256 prefixes
3b346690b48c2527, 2baed7d03cc6f9de, b6cf5cfc1580bff2). The 64-bit aggregate
hashes are kept only as a fast regression guard — they are not collision-free
certificates of set equality.

At order 13 L3+T_m explores just 12.3% of the incremental-only tree
(4,175,962 against 33,831,238 nodes) and still takes 197s against 3.1s. The
problem is cost per propagated node, not lack of deduction.

**Scientific gate: PASS.** Identical solution sets; tree ratios 0.684 / 0.736 /
0.722 against a required <= 0.90; work ratios 1.055 / 1.047 / 1.037 against a
required <= 1.25.

**Operational gate: FAIL.** 0 of 3 orders show a wall-time improvement; L3+T_m is
12-18% slower than L3.

The larger finding concerns the baseline, not the candidate: incremental-only
search explores 5.5-8.1x more nodes yet runs 53-63x faster, because the exact
bitmask check is nearly free and shaving is not. Heavyweight propagation is an
operational loss in *either* configuration at these orders, and T_m inherits
that. The node-reduction trend is flat rather than growing, so nothing here
supports projecting a crossover.

### The extinction model

A first-moment model with constraint cost about n^2/12, derived before fitting
and confirmed to 2% by the published sporadic equivalence-class counts, tracks
the sporadic curve across four orders of magnitude and places extinction at n=27
against an observed n=28. Extrapolated, order 32 expects about 1e-4 sporadic
classes.

This is **conditional on a structural assumption the data do not establish**. A
cubic fits the same eight points *better* and extrapolates to explosion; the
convexity that carries the conclusion fails empirically at the last three data
points. Under superlinear growth P(no further sporadic) = 0.97; under linear
growth at the terminal slope it is 0.54 and the series diverges. See report
section 12.5.

### Coordinate classification of the order-28 census

All 712 arrays classified by coordinate system with no provenance information:
84 classes single-exponential over GF(29), 3 dual-exponential over GF(2^5), 1
dual-exponential over GF(31), 1 generic in both. The published breakdown is
84 W1 + 3 G4 + 1 G3 + 1 G1 — the multisets {84,3,1,1} agree exactly, class by
class, from independent derivations.

### Closed lines

Additive-node polynomial screening (no discriminating power — assigns known
algebraic arrays the same statistics as random permutations). Unconditioned m_2
minimisation. One-step survivor-hypergraph escape (Lambda_k identically 0 for
Costas arrays and random permutations alike). Inverted construction search over
low-degree permutation polynomials. Details and the reason each closed are in
the structural-approaches and extinction-model sections.

## Proof certification

`make proof-status` reports the tracker. All 35 formal claims in the report are
inventoried in `proofs/INVENTORY.md` with a Lean certification state each.

**Three of the 35 tracked report claims are fully proved in Lean, and two have partially formalised cores.** Sixteen theorems typecheck under Lean
4.15.0 with **no Mathlib, no sorry and no native_decide** — ten depend on no
axioms at all. `make lean` reproduces (needs a 4.15.0 toolchain on PATH).
Proved: the telescoping identity and T_m = T_(n-m); that a cut labelling is
consistent at every clique size; and the prime-power obstruction at order 32.
Cores proved for the T_m soundness lemma and the diagonal parity floor. The
inventory separates:

- **Tier A (13)** deductive claims formalisable from the statement alone. Best
  first targets: the diagonal parity floor, and the T_m soundness lemma — the
  latter would upgrade the F3 result from "no false positives observed" to
  "cannot produce a false positive".
- **Tier B (9)** computational claims needing `decide`, `native_decide`, or a
  verified checker consuming an external certificate. The order-29 census
  reconstruction is the cheapest real certificate available and underwrites a
  census-complete theorem.
- **Tier C (13)** heuristics, model fits and measurements — not Lean targets as
  stated.

A caution recorded in the inventory: a Tier B certificate proves that a given
algorithm on given data produced a given answer. It does not prove the algorithm
implements the intended object. The two F3 bugs are the cautionary case — both
were internally consistent and would have passed a naive certificate; a
positive-arm test caught them, not a proof.

## Transpose-symmetric order 32 (Paper 8)

**Result: no transpose-symmetric Costas array of order 32 exists.** This has been
known since 1993 and was confirmed in 2009; the project learned that only after
its own campaign. It is determined here independently, twice:

| route | work | record |
|---|---|---|
| SAT (regional encoding, Kissat, Dagster) | about 490 times the direct search's cost | `symmetric/sym32_sat/` |
| exhaustive direct search over involutions | 21,727 tasks, 135,486,910,196 nodes, **0 arrays**, 17.3 core-hours | `symmetric/campaign32/results_181675851/summary.json` |

Fixed points of a transpose-symmetric Costas array form a Golomb ruler, so
f <= 8 at order 32, and OGR(8)=34 > 31 gives f in {0,2,4,6}. Rotational and
axial stabilisers are impossible outright, so transpose symmetry is the only
case and an involution search is exhaustive for the symmetric question.

Baselines (three independent implementations agree on entered nodes):
n=16: 160,797 nodes / 40 arrays; n=20: 4,710,666 / 8; n=24: 142,822,399 / **0**.
The projection made from these before the run was about 1.4e11 nodes at order 32;
the run entered 1.35e11.

The structural programme below (M_LL, Z labels) predates the direct search and is
now subsumed by it. It is kept because its certificates are explicit and do not
rest on a terminal zero count.

**Corollary: no transpose-symmetric order-32 Costas array has M_LL = 0.**
f=0 and f=6 die structurally; f=2 by centre-fibre classification with two
explicit collision certificates; f=4 by an exhaustive zero-cover census over
20,360 parameter pairs, where the anchor algebra proved entirely non-binding
and only global endpoint packing bites.

f=2 detail:

    32,769,242  --FG-->  9,180  --FS-->  4  --Costas-->  0

exhaustive over all 168 fixed-point pairs. The four survivors form two
reflection orbits, each with an explicit one-line collision certificate
(`symmetric/z1/results/f2_mll0_residual_certificates.txt`), so the exclusion does not rest on a
terminal zero count.

## Three short documents

- `NEGATIVE_RESULTS.md`: every approach that was tried and did not work, what was measured, and where.
- `ASSUMPTIONS.md`: the external premises, what is not certified, what is extrapolated, and what is missing
  from the released record.
- `catalogues/near_miss_order32.json`: the near miss N32, its order-31 parent C31 and the array as first
  published by Rosić, as data. `python3 tools/verify_near_miss.py` checks all three from first principles.

## Where results come from

`symmetric/CLAIMS.md` is the inventory: every claim, its evidence class
(deductive / finite computation / reproduced twice / measurement), and the exact
file that establishes it. Withdrawn results and the defects that caused the
withdrawal are listed there too, not deleted.

`proofs/STATUS.json` carries the same in machine-readable form, including a
`withdrawn` block.

`proofs/PROCEEDINGS_CLAIMS.md` does the same for the direct-search campaign and for Papers 9 and 10 (and the later sections of Paper 7): 33
claims, each with its evidence class, the files it rests on, and whether the output behind the number is
recorded in the repository. Where it is not, the entry says so; those gaps are also listed under
`known_gaps` in `STATUS.json`.

Anything under a `scratch/` directory is provenance and is the basis of nothing.

## Status

| area | state |
|---|---|
| existence at order 32 | **open** |
| augmentation ladder k=1..4 | complete; no order-29 or order-28 deletion minor (k=2 is catalogue-relative) |
| order-29 Lean certificate | 23/23 seeds kernel-checked; orbit modules need >4 GB; aggregate build not completed |
| transpose-symmetric order 32 | **closed**: none exists (known since 1993; re-determined by SAT and by direct search) |
| cost of unrestricted search | measured: about 1.9e5 core-years engineered; not recommended |
| short obstructions (Paper 10) | no tested propagation, relaxation, split or classification changes the feasibility class |
| discovery by local repair around N32 | closed: golf-course landscape, no gradient |
| GPU experiment | pre-hardware validation complete; 6-cell matrix ready, not run |

## Layout

```
proceedings/    the ten-paper volume: PDF, assembled LaTeX, build scripts
report/         the consolidated report (source of Papers 1-7)
paper/          an unfinished short submission draft (see its README)
literature/     2022-2026 literature review and verified references
catalogues/     verified Costas array catalogues
solver/         exact depth-first search
rung/           augmentation ladder: engine, fail-closed merger, raw results   (Papers 2, 3)
propagation/    RA closure, L3, the T_m propagator, benchmark, regression      (Paper 5)
screening/      polynomial coordinate classification
algebraic/      finite-field construction families                             (Paper 1)
dyadic/         2-adic defect filtration                                       (Paper 7)
structure/      matroid and distinct-difference-configuration tests
symmetric/      transpose-symmetric work: SAT campaign, direct search, z1 cells (Paper 8)
sat/            CNF/DAG generation for distributed SAT (Dagster)               (Paper 8)
estimate/       tree-size estimators, cluster probe and its results            (Paper 9)
ordering/       bit-parallel and symmetry-pruned searches, column orders       (Paper 9)
gpu_experiment/ GPU feasibility experiment: validated, not run on hardware     (Paper 9)
mining/         obstruction mining, LP-2 relaxation, controls, independent replications (Paper 10)
abc/            A/B/C wall-time test of binary displacement arc consistency    (Paper 10)
learnt/         learnt-clause reuse pilot                                      (Paper 10)
algebra/        moment cuts                                                    (Paper 10)
discovery/      landscape around the near miss N32                             (Paper 2)
fractional/     integral versus fractional completion of prefixes; work in progress, not yet a paper
proofs/         proof inventory, Lean sources, status tracker
tools/          registry, compile and manifest checks used by the release gate
```

## Catalogues

| file | contents | status |
|---|---|---|
| `cat11.txt` / `cat12.txt` / `cat13.txt` | 4,368 / 7,852 / 12,828 arrays | complete censuses |
| `cat28.txt` | 712 arrays, 89 classes | **complete census**, generated not imported |
| `cat29_census.txt` | 164 arrays, 23 classes | **complete census**, reconstructed and verified |
| `cat29_ec_representatives.txt` | 23 representatives with construction labels | source rows for the above |
| `cat29_algebraic148.txt` | 148 arrays, 21 classes | what corner surgery reaches |
| `missing_orbit_representative.txt` | 1 array | the orbit a deletion-only generator misses |

**`cat28.txt` is generated, not imported.** `./rung/costas_rung cat 28 out.txt`
reproduces it from W1(29), G2(29), G2(31), G2(32), W1(31) closed under corner
deletion **and corner addition**. The addition step is what a downward-only
closure misses — G2(29) has order 27 and reaches 28 only upwards — and omitting
it costs exactly one orbit. Two sets of size 712, one inside the other, so they
coincide; no trust in provenance is required.

**`cat29_census.txt` was reconstructed** from the 23 equivalence-class
representatives published with the order-29 enumeration. Every representative was
independently validated as a Costas permutation before D4 expansion, and all
published figures are reproduced: 164 arrays, 23 classes, 5 symmetric, per-method
counts G0 4 / G2 64 / G3 24 / W0 24 / W2 32 / RW0 16.

The 16-array gap between the generated 148 and the census 164 is exactly the two
RW0 classes. The Rickard-Welch method appends a blank row, cyclically shifts, and
adjoins a column — not corner surgery — so no closure under corner operations
reaches them. Order 29 has **zero sporadic** arrays; those 16 are *emergent*.

## Reproducing the runs

```bash
# census-complete k=3 (12 s)
./rung/costas_rung run 29 catalogues/cat29_census.txt 0 1 --thresh 4 > u.txt
python3 rung/merge_rung.py u.txt

# k=4 across N workers (40 core-minutes total)
for u in $(seq 0 88); do
  ./rung/costas_rung run 28 catalogues/cat28.txt $u 89 --thresh 0 > units/unit_$u.txt &
done; wait
python3 rung/merge_rung.py units/*.txt

# re-verify the archived k=4 run from its raw units
tar -xzf rung/results/rung4_units.tar.gz && python3 rung/merge_rung.py units/*.txt

# F3 protocol run and the full external-validation sweep (~1 min)
./propagation/f3_complete 12 6
for c in "10 5" "10 6" "11 6" "11 7" "12 7"; do ./propagation/f3_complete $c; done

# coordinate classification, dyadic profile
python3 screening/dual_exponential_screen.py classify catalogues/cat28.txt 28
python3 dyadic/dyadic_profile.py calibrate catalogues/cat28.txt 28
```

## Discipline

Four conventions are load-bearing. Each was adopted after a failure in this
project, and each is the reason a later error was caught.

**Assert the invariant before computing on the object.** Every tool validates its
input as a Costas permutation and stops rather than proceeding. An analysis here
once reached structural conclusions about arrays that were not Costas, having
bypassed exactly this guard.

**Test the positive arm, not just the negative one.** Detection power is measured
on infeasible inputs; *soundness* can only be measured on feasible ones. The RA
bug that rejected every input was invisible to detection counts and obvious the
moment the completable arm was checked.

**Compute the null analytically when sampling cannot resolve it.** Three separate
analyses drew conclusions from samples far below the resolution of the quantity
estimated — 1e4 Monte Carlo draws against a null of 5e-53, ~250 polynomials
against a window penalty of 4e-15, and a 296-element benchmark whose standard
error was 8. In each case a zero count was read as absence.

**Fail closed on coverage.** `merge_rung.py` refuses an exhaustive verdict unless
every unit reports `EXHAUSTED`, all units agree on parameters and catalogue hash,
coverage is exactly 0..N-1 with no gap or duplicate, and every low-defect
configuration re-scores from scratch.

## Status and what remains

**Not resolved.** Existence at order 32 is open.

**What would move the question, in order.**

1. *Order-31 enumeration.* Order 30 was the frontier when this list was first
   written. It has since been enumerated by Qin and Li (reported December 2026):
   664 arrays, none sporadic, in about 1,450 core-years and 1.81e18 search nodes.
   That confirmed the extinction model's prediction (Paper 6) and, because their
   list equals the generated catalogue, extended the deletion-minor exclusions to
   order 30. Two corrections to what stood here before: the cost was put at
   roughly 550 modern core-years by scaling the 2011 enumeration, which was too
   low by a factor of about 2.6; and their search is about five times cheaper than
   the engineered search of Paper 9 would be at order 30. Order 31 is now the one
   order below 32 without a census. By the tree growth measured in Paper 9 it
   would cost roughly 7,000 core-years with their method, and order 32 roughly
   30,000; both figures are scalings, not measurements. An order-31 census would
   make every rung of the augmentation ladder census-complete.
2. *The asymptotic theorem.* A proof that f(n) = log n! - log C(n) satisfies
   f(n) - log(n!/8) -> +infinity, with f(n) >= c n^2 or f(n) >= (1+eps) n log n
   as sufficient forms. Monotonicity and convexity are informative intermediates
   but neither implies extinction. This is the missing ingredient in every
   probabilistic statement in Paper 6, and unlike the existence question it is
   uniform in n.
3. *Certification.* Replay of Rosić's DRAT proof package for the Hamming
   neighbourhood of N32; the Lean aggregate build for the order-29 census; Farkas certificates
   for the LP-2 refutations of Paper 10.

An unrestricted order-32 campaign is **not** recommended (Paper 9): about 1.9e5
core-years with the engineered search, and nothing in Paper 10 reduces it by more
than a small constant factor.

**A caution carried through the report.** A successful non-existence argument
must distinguish order 32 from 31 and 36, where arrays exist. That is a research
heuristic, not an impossibility theorem — a theorem can be uniform in n while its
arithmetic hypothesis varies with n, as Bruck-Ryser is. What the measurements
establish is narrower: every *particular* relaxation tested returns the same
verdict at 31, 32 and 36.

## Exploratory material

`dyadic/anneal.cpp`, `anneal2.cpp`, `m2_milp.py`, `m2_small.py` are stochastic
and MILP searches for m_2, retained as an accurate record. They are exploratory,
not proof-certifying, and the unconditioned m_2 programme is closed as an
order-32 route. `propagation/tm_propagator.cpp` is the earlier F3 suite,
superseded by `f3_complete.cpp` but kept because the two bugs it contained are
documented findings.

## Citing

`CITATION.cff` gives the citation in machine-readable form (GitHub shows it under "Cite this repository").
Cite the virtual proceedings; a DOI will be added there when the archive is deposited.

## Licence

Source code is licensed under the Apache License, Version 2.0 (`LICENSE`). The reports, papers,
documentation and project-generated data are licensed under Creative Commons Attribution 4.0
International (CC BY 4.0, `LICENSE-CC-BY-4.0.md`). `LICENSING.md` gives the mapping of files to licences;
material by others keeps its original terms.

## Missing material

It was not feasible to release everything behind the proceedings here: some raw logs, per-task result
files and complete ledgers of the long runs are not included.
`proofs/PROCEEDINGS_CLAIMS.md` says, claim by claim, whether the output is in the repository. For anything
referred to in the proceedings and missing from GitHub, contact the corresponding author, Charles Gretton,
at <charles.gretton@anu.edu.au>.

## Errata

We welcome reports of errors, omissions and overlooked prior work. Please send them to the corresponding
author, Charles Gretton, at charles.gretton@anu.edu.au. Every report that leads to a correction will be
acknowledged in the errata and in any revised edition, cited as a private communication; where the point
was already made in a publication that appeared before the report's publication date, that publication
will be cited as well.

