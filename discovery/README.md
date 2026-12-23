# Discovery, Phase A: the landscape around N32 (2026-10-21)
`landscape.c` (order 32) and `landscape_n.c` (any order; seed on stdin) compute delta_m, the number of excess
repeated displacements, for every state reachable by: one swap; two swaps; three-cycles; block reversals;
block relocations; every rearrangement of the collision kernel, and of the kernel plus one dot.

N32 (delta_m = 2): the two collisions are one parallelogram on columns 0, 1, 17, 18 (vectors (1,-1) and
(17,-5)). The neighbourhoods enumerated, exactly, and their minimum delta_m (recorded in `landscape_N32.txt`):

| neighbourhood | states | minimum |
|---|---|---|
| one swap: every transposition of two columns | 496 | 6 |
| two swaps: every unordered pair of *distinct* transpositions, applied in turn. The two may be disjoint or share a column (then the product is a three-cycle). The same transposition twice, which is the identity, is not included | 122,760 | 6 |
| three-cycles on columns | 9,920 | 6 |
| block relocations: a contiguous block of one or more columns moved to a different position | 10,912 | 6 |
| block reversals: a contiguous block of two or more columns reversed | 496 | 2, attained only by reversing the whole array, which is a symmetry image |
| rearrangements of the four kernel dots, identity included | 24 | 2, attained only by the identity |
| rearrangements of the kernel plus one other dot, identity included | 3,360 | 2, attained only by the identity (28 times, once per extra dot) |

So no state at delta_m 0 or 1 anywhere, and none at 2 other than N32 itself and one symmetry image.
Control, true Costas arrays: W0 (order 31) one swap >= 10, two swaps >= 12; Welch order 30: >= 11 and >= 14.
True solutions are more isolated than N32: a golf-course landscape, so defect gives no gradient towards a
solution. Block relocations of the Welch array include 58 Costas arrays (cyclic shifts of a periodic array).
Modular index transformations g(i) = f(k i mod 33), all 20 units k, on all 8 symmetry images of N32: only
k = 1 and k = 32 (a symmetry) keep delta_m = 2; all others give 19-42.
With Rosic's reported exclusion of Costas arrays within Hamming distance 12 (DRAT) and 16 (program), there is
no evidence of a Costas array near N32.
