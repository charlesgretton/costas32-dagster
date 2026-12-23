#!/usr/bin/env python3
"""Standalone check of catalogues/residue_witness_order32.json (standard library only, under a second).

Independent of the search that found the witness (dyadic/weak_costas_search.c) and of the study script
(dyadic/residue_condition_study.py): everything is recomputed here from the definitions.

For the witness `both_orientations` it verifies that it
  - is a permutation of 0..31 and is NOT a Costas array (its defect is printed);
  - satisfies the residue condition for the array and for its transpose: in every ordinary difference row
    each residue mod 32 occurs at most twice;
  - satisfies every labelled cap at every divisor m of 32, in both orientations: no residue mod m occurs
    in a row more often than there are integers e with 1 <= |e| <= 31 in that residue class;
  - satisfies Paper 7's caps on the pooled classes (lag mod 2^r, row difference mod 2^r), r = 1..5, in
    both orientations;
  - satisfies the toroidal count conditions in both orientations.
For Paper 7's earlier witness it verifies the caps in the array's orientation and reports that the
transpose violates them, which is why the second witness was needed."""
import collections, json, os, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
D = json.load(open(os.path.join(R, 'catalogues', 'residue_witness_order32.json')))
N = 32
def fail(m): sys.exit("RESIDUE WITNESS CHECK FAIL: " + m)
def inverse(p):
    q = [0] * N
    for i, v in enumerate(p): q[v] = i
    return q
def rows(p): return {a: [p[x + a] - p[x] for x in range(N - a)] for a in range(1, N)}
def defect(p):
    seen = set(); e = 0
    for a, row in rows(p).items():
        for d in row:
            if (a, d) in seen: e += 1
            seen.add((a, d))
    return e
def residue_excess(p):
    return sum(k - 2 for row in rows(p).values() for k in collections.Counter(d % N for d in row).values() if k > 2)
def divisor_caps_hold(p):
    for m in (2, 4, 8, 16, 32):
        cap = collections.Counter(e % m for e in range(-(N - 1), N) if e != 0)
        for row in rows(p).values():
            if any(k > cap[r] for r, k in collections.Counter(d % m for d in row).items()): return False
    return True
def pooled_caps_hold(p):
    for r in range(1, 6):
        m = 2 ** r
        cap = collections.Counter((a % m, e % m) for a in range(1, N) for e in range(-(N - 1), N) if e != 0)
        occ = collections.Counter((a % m, d % m) for a, row in rows(p).items() for d in row)
        if any(k > cap[c] for c, k in occ.items()): return False
    return True
def toroidal_counts_hold(p):
    for a in range(1, N):
        mu = collections.Counter((p[(x + a) % N] - p[x]) % N for x in range(N))
        if max(mu.values()) > 4: return False
        if not sum(max(0, k - 2) for k in mu.values()) <= a <= sum(min(2, k) for k in mu.values()): return False
    return True

w = D['both_orientations']['rows']
if sorted(w) != list(range(N)): fail("the witness is not a permutation of 0..31")
d = defect(w)
if d == 0: fail("the witness is a Costas array")
for name, q in (('array', w), ('transpose', inverse(w))):
    if residue_excess(q): fail(f"residue condition violated ({name})")
    if not divisor_caps_hold(q): fail(f"a labelled cap at a divisor of 32 is violated ({name})")
    if not pooled_caps_hold(q): fail(f"a pooled dyadic cap of Paper 7 is violated ({name})")
    if not toroidal_counts_hold(q): fail(f"toroidal count conditions violated ({name})")
print(f"both_orientations: permutation of order 32, not Costas (defect {d}); residue condition, every labelled cap at")
print("   every divisor of 32, Paper 7's pooled caps and the toroidal count conditions all hold, for the array and its transpose")

h = D['paper7_one_orientation']['rows']
if sorted(h) != list(range(N)): fail("Paper 7's witness is not a permutation")
if defect(h) != 55: fail(f"Paper 7's witness has defect {defect(h)}, expected 55")
if residue_excess(h) or not pooled_caps_hold(h): fail("Paper 7's witness violates the caps in its own orientation")
t = residue_excess(inverse(h))
if t == 0: fail("Paper 7's witness unexpectedly satisfies the transpose condition")
print(f"paper7_one_orientation: defect 55; caps hold for the array; the transpose exceeds them by {t}")
print("RESIDUE WITNESS CHECK PASS")
