# Integral versus fractional completion

The start of an investigation into why the relaxations of Paper 10 cannot see that a partial Costas
permutation is dead until about half depth. The object of study is a **separation**: a prefix with no
integral Costas completion whose pair-marginal relaxation is nevertheless feasible.

A *prefix* of depth k is a collision-free placement of dots in columns 0..k-1. The relaxation is the one
of Paper 10: placement variables x, pair variables y whose marginals are x, and one unit of capacity for
each displacement vector.

## Results so far

**The smallest separation is at order 6.** The prefix (1, 0), with dots at (column 0, row 1) and
(column 1, row 0), has no Costas completion among its 24 completions, and this point is feasible:

```
column:    2     3     4     5
row 2      0    1/3   1/3   1/3
row 3     1/3   1/3    0    1/3
row 4     1/3   1/3   1/3    0
row 5     1/3    0    1/3   1/3
```

Every remaining column spreads one third on three of the four remaining rows; the four excluded cells
form a permutation. The pair variables are all 1/3 as well. The whole point is in
`separation_order6_certificate.json` as exact rationals, and `../tools/verify_fractional_certificate.py`
checks it from the definitions with rational arithmetic, together with the exhaustive check that no
completion is a Costas array. The verifier shares no code with the study.

**Exhaustive table, orders 4 to 10.** Every prefix of every depth; `separation_4_10.json` has the counts.
Depths with no dead prefix are omitted.

| order | depth | prefixes | no integral completion | of those, fractionally feasible | share |
|---|---|---|---|---|---|
| 4 | 3 | 20 | 8 | 0 | 0.0% |
| 5 | 2 | 20 | 2 | 0 | 0.0% |
| 5 | 3 | 52 | 14 | 0 | 0.0% |
| 5 | 4 | 72 | 32 | 0 | 0.0% |
| 6 | 2 | 30 | 2 | 2 | 100.0% |
| 6 | 3 | 108 | 28 | 4 | 14.3% |
| 6 | 4 | 244 | 132 | 0 | 0.0% |
| 6 | 5 | 280 | 164 | 0 | 0.0% |
| 7 | 3 | 192 | 76 | 72 | 94.7% |
| 7 | 4 | 612 | 442 | 12 | 2.7% |
| 7 | 5 | 1,172 | 982 | 0 | 0.0% |
| 7 | 6 | 1,032 | 832 | 0 | 0.0% |
| 8 | 3 | 312 | 98 | 98 | 100.0% |
| 8 | 4 | 1,292 | 942 | 448 | 47.6% |
| 8 | 5 | 3,520 | 3,100 | 16 | 0.5% |
| 8 | 6 | 5,432 | 4,994 | 0 | 0.0% |
| 8 | 7 | 3,232 | 2,788 | 0 | 0.0% |
| 9 | 3 | 472 | 118 | 118 | 100.0% |
| 9 | 4 | 2,404 | 1,796 | 1,698 | 94.5% |
| 9 | 5 | 8,624 | 7,922 | 688 | 8.7% |
| 9 | 6 | 19,660 | 18,908 | 4 | 0.0% |
| 9 | 7 | 22,568 | 21,808 | 0 | 0.0% |
| 9 | 8 | 9,860 | 9,100 | 0 | 0.0% |
| 10 | 3 | 680 | 70 | 70 | 100.0% |
| 10 | 4 | 4,128 | 2,596 | 2,590 | 99.8% |
| 10 | 5 | 18,504 | 16,572 | 10,236 | 61.8% |
| 10 | 6 | 56,796 | 54,712 | 472 | 0.9% |
| 10 | 7 | 102,008 | 99,862 | 8 | 0.0% |
| 10 | 8 | 90,856 | 88,700 | 0 | 0.0% |
| 10 | 9 | 28,968 | 26,808 | 0 | 0.0% |
What the table shows, stated as observations and not as theorems:

- No separation exists at orders 4 and 5; the first is at order 6.
- At each order from 6 to 10 the deepest separation is at depth n-3 exactly. With two columns left the
  relaxation was exact in every case examined.
- The share of dead prefixes that are fractionally feasible falls from nearly all to nearly none across
  one or two depths, and the depth at which it passes one half is near n/2: between depths 3 and 4 at
  order 7, at depth 4 at order 8, between 4 and 5 at order 9, between 5 and 6 at order 10. This is the
  transition Paper 10 measured by sampling at orders 12 to 16, here counted exhaustively.

## What is exact and what is numerical

- Exact: the order-6 certificate (integral infeasibility and fractional feasibility), by the verifier.
- Exact: which prefixes have an integral completion, by lookup in the complete list of Costas arrays.
- Numerical: every feasibility verdict in the table is the status returned by a floating-point LP solver
  (HiGHS, dual simplex). In particular "no separation at orders 4 and 5" rests on 32 solver verdicts of
  infeasibility and has not been certified with rational Farkas vectors.
- Pruning: an extension of a prefix with an infeasible relaxation is infeasible, so it is counted without
  solving an LP. The pruned and unpruned runs agree at orders 4 to 7.
- Control: at every order and depth a sample of completable prefixes was solved, and all were feasible.

## Files

| file | purpose |
|---|---|
| `separation_study.py NMIN NMAX OUT.json` | the exhaustive study; needs `numpy` and `scipy` |
| `separation_4_10.json` | its recorded counts (orders 4-9 in 90 s, order 10 in 474 s) |
| `separation_order6_certificate.json` | the smallest separation, as exact rationals |

## Next

1. Certify the infeasible cases at orders 4 and 5 exactly, so that minimality of the order-6 example is a
   theorem.
2. Describe the fractional points structurally. The order-6 point is uniform on the complement of a
   permutation; whether separations at larger orders have points of that kind is the first question about
   mechanism.
3. Prove or refute that the relaxation is exact when at most two columns remain.
4. Look for an infinite family of separations, and repeat the table for the triple-marginal relaxation.
