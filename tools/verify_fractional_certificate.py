#!/usr/bin/env python3
"""Exact check of an integral/fractional separation certificate (standard library only).

Given fractional/separation_order6_certificate.json (or a file named on the command line) it verifies, with
rational arithmetic and from the definitions alone, that

  1. the prefix is a collision-free placement of columns 0..k-1 of an n x n array;
  2. the prefix has NO Costas completion: every completion is enumerated and none is a Costas array;
  3. the listed point (x, y) is feasible for the pair-marginal relaxation with the prefix fixed:
       x >= 0, every row and column of x sums to 1, x = 1 on the dots of the prefix;
       y >= 0; for columns i<j:  sum_s y[i,j,r,s] = x[i,r]  and  sum_r y[i,j,r,s] = x[j,s];
       y[i,j,r,r] does not exist (two dots never share a row);
       for every displacement (d,e), the sum of y[i,j,r,s] with j-i = d and s-r = e is at most 1.

So integral infeasibility and fractional feasibility hold together, exactly. The script shares no code
with the study that found the point."""
import itertools, json, os, sys
from fractions import Fraction
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, 'fractional', 'separation_order6_certificate.json')
C = json.load(open(path)); n = C['order']; P = C['prefix']; k = len(P)
def fail(m): sys.exit("FRACTIONAL CERTIFICATE CHECK FAIL: " + m)
def collision_free(p):
    seen = set()
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            v = (j - i, p[j] - p[i])
            if v in seen: return False
            seen.add(v)
    return True

if not (0 < k < n and len(set(P)) == k and all(0 <= r < n for r in P) and collision_free(P)): fail("the prefix is not a collision-free partial permutation")
rest = [r for r in range(n) if r not in P]; completions = 0; costas = 0
for tail in itertools.permutations(rest):
    completions += 1; costas += collision_free(P + list(tail))
if costas: fail(f"the prefix has {costas} Costas completions")
print(f"1-2. prefix {P} at order {n}: collision-free; all {completions} completions enumerated, none is a Costas array")

x = {}; y = {}
for key, v in C['x'].items():
    i, r = map(int, key.split(',')); x[(i, r)] = Fraction(v)
for key, v in C['y'].items():
    i, j, r, s = map(int, key.split(',')); y[(i, j, r, s)] = Fraction(v)
X = lambda i, r: x.get((i, r), Fraction(0))
if any(not (0 <= i < n and 0 <= r < n) or v < 0 for (i, r), v in x.items()): fail("x has a negative or out-of-range coordinate")
if any(not (0 <= i < j < n and 0 <= r < n and 0 <= s < n and r != s) or v < 0 for (i, j, r, s), v in y.items()): fail("y has a negative, out-of-range or same-row coordinate")
if any(sum(X(i, r) for r in range(n)) != 1 for i in range(n)): fail("a column of x does not sum to 1")
if any(sum(X(i, r) for i in range(n)) != 1 for r in range(n)): fail("a row of x does not sum to 1")
if any(X(c, r) != 1 for c, r in enumerate(P)): fail("x is not 1 on a dot of the prefix")
for i in range(n):
    for j in range(i + 1, n):
        for r in range(n):
            if sum(y.get((i, j, r, s), 0) for s in range(n) if s != r) != X(i, r): fail(f"marginal of y[{i},{j}] onto column {i}, row {r}")
        for s in range(n):
            if sum(y.get((i, j, r, s), 0) for r in range(n) if r != s) != X(j, s): fail(f"marginal of y[{i},{j}] onto column {j}, row {s}")
load = {}
for (i, j, r, s), v in y.items(): load[(j - i, s - r)] = load.get((j - i, s - r), 0) + v
if any(v > 1 for v in load.values()): fail("a displacement class carries more than one unit")
den = sorted({v.denominator for v in list(x.values()) + list(y.values())})
print(f"3.   fractional point feasible: {len(x)} nonzero x, {len(y)} nonzero y, denominators {den}, "
      f"heaviest displacement class {max(load.values())}, {sum(v == 1 for v in load.values())} classes at capacity")
print("FRACTIONAL CERTIFICATE CHECK PASS")
