#!/usr/bin/env python3
"""Verify catalogues/near_miss_order32.json from first principles (standard library only).

Checks: each entry is a permutation; c31 is a Costas array; both order-32 arrays have exactly the stated
number of repeated displacement vectors; the project's array is c31 plus one corner dot; the two order-32
arrays lie in one orbit of the eight symmetries of the square. Prints the colliding pairs."""
import json, os, sys
from collections import defaultdict
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
D = json.load(open(os.path.join(R, 'catalogues', 'near_miss_order32.json')))

def collisions(p):
    """displacement vector -> list of column pairs realising it, for vectors used more than once"""
    seen = defaultdict(list)
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            seen[(j - i, p[j] - p[i])].append((i, j))
    return {v: prs for v, prs in seen.items() if len(prs) > 1}

def excess(p):
    return sum(len(prs) - 1 for prs in collisions(p).values())

def orbit(p):
    n = len(p); out = set(); q = list(p)
    for _ in range(2):
        for _ in range(4):
            r = [0] * n                       # rotate a quarter turn: dot (i, q[i]) -> (q[i], n-1-i)
            for i in range(n): r[q[i]] = n - 1 - i
            q = r; out.add(tuple(q))
        inv = [0] * n                         # transpose
        for i in range(n): inv[q[i]] = i
        q = inv
    return out

def fail(msg): sys.exit("NEAR-MISS CHECK FAIL: " + msg)

for k, e in D.items():
    if not isinstance(e, dict): continue
    p = e['rows']
    if sorted(p) != list(range(e['order'])): fail(f"{k} is not a permutation of 0..{e['order']-1}")
    x = excess(p)
    if e['costas'] != (x == 0): fail(f"{k}: costas flag {e['costas']} but {x} repeated displacements")
    if not e['costas'] and x != e['repeated_displacements']: fail(f"{k}: {x} repeated displacements, file says {e['repeated_displacements']}")
    print(f"{k}: order {e['order']}, repeated displacements {x}" + ("  (Costas)" if x == 0 else ""))
    for v, prs in sorted(collisions(p).items()):
        print(f"   displacement {v} on column pairs {prs}")

c31, a, b = D['c31']['rows'], D['n32_project']['rows'], D['n32_rosic']['rows']
if a != [31] + c31: fail("n32_project is not c31 with a dot adjoined at column 0, row 31")
print("n32_project = c31 plus one corner dot")
if tuple(b) not in orbit(a): fail("n32_rosic is not a dihedral image of n32_project")
if len(orbit(a)) != 8: fail("n32_project has a non-trivial symmetry")
print("n32_rosic is a dihedral image of n32_project (orbit of size 8)")
cols = sorted({c for prs in collisions(a).values() for pr in prs for c in pr})
if cols != [0, 1, 17, 18]: fail(f"collision columns are {cols}, expected [0, 1, 17, 18]")
print("NEAR-MISS CHECK PASS")
