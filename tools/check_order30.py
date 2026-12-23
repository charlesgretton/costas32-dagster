#!/usr/bin/env python3
"""Order-30 catalogue: generated set, reported census, and the augmentation sweeps that rest on it.

Checks, from first principles and with the released rung engine:
  1. catalogues/cat30_generated664.txt holds 664 distinct Costas arrays of order 30, closed under the
     eight symmetries of the square, in 85 classes (81 of size 8, 4 of size 4);
  2. `costas_rung cat 30` regenerates that file exactly;
  3. the file is byte-identical to `costas30_all.txt` of the order-30 enumeration reported by Qin and Li
     (Zenodo, concept doi:10.5281/zenodo.24386513; the files compared came with the deposit README of
     version 2, version doi:10.5281/zenodo.24750834, which states that the data are unchanged from
     version 1): its SHA-256 equals the digest of their file recorded below. The comparison was made
     against their published file on 2026-12-23; their file is not copied here;
  4. the two-point augmentation sweep over the file, in full mode and WITHOUT core-first pruning, scores
     every one of the 664 x 496 x 496 x 2 = 326,709,248 configurations: none is a Costas array of order
     32, none has defect 1, and exactly 8 have defect 2. Pruning is switched off because a configuration
     skipped for a collision among its core dots can never be Costas but could still attain the minimum
     positive defect; with pruning the zero count is exact but the minimum and its multiplicity are not;
  5. the eight order-31 Costas arrays of rung k=1 (the symmetry class of C31): each has a parent in the
     generated order-30 catalogue, and the one-dot augmentation sweep over the eight, unpruned, finds no
     Costas array of order 32 among all 8 x 32 x 32 = 8,192 configurations.

What depends on the completeness of the Qin-Li enumeration (which is NOT verified here) and what does not:
  - independent of it: no order-32 Costas array is a two-point augmentation of any of these 664 arrays,
    and none has any of the eight order-31 arrays as a deletion minor (item 5 shows this directly; it also
    follows from item 4, because each of the eight has a parent among the 664);
  - dependent on it: no order-32 Costas array has ANY Costas deletion minor of order 30, and hence none
    has an order-31 Costas deletion minor that itself has a Costas deletion minor of order 30.
usage: tools/check_order30.py [path to costas_rung]"""
import collections, hashlib, os, re, subprocess, sys, tempfile
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
CAT = os.path.join(R, 'catalogues', 'cat30_generated664.txt')
RUNG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, 'rung', 'costas_rung')
QINLI_ALL_SHA256 = '53f8e5e066db423583194f9f790187ed85cf0a68e6dde477880b2c3b81830522'

def fail(m): sys.exit("ORDER-30 CHECK FAIL: " + m)

def costas(p):
    seen = set()
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            v = (j - i, p[j] - p[i])
            if v in seen: return False
            seen.add(v)
    return True

def orbit(p):
    n = len(p); out = set(); q = list(p)
    for _ in range(2):
        for _ in range(4):
            r = [0] * n
            for i in range(n): r[q[i]] = n - 1 - i
            q = r; out.add(tuple(q))
        inv = [0] * n
        for i in range(n): inv[q[i]] = i
        q = inv
    return frozenset(out)

raw = open(CAT, 'rb').read()
A = [tuple(int(x) for x in l.split()) for l in raw.decode().splitlines() if l.strip()]
T = set(A)
if len(A) != 664 or len(T) != 664: fail(f"{len(A)} lines, {len(T)} distinct; expected 664")
if any(sorted(p) != list(range(30)) for p in T): fail("an entry is not a permutation of 0..29")
if not all(costas(p) for p in T): fail("an entry is not a Costas array")
orbs = {orbit(p) for p in T}
if not all(o <= T for o in orbs): fail("not closed under the symmetries of the square")
sizes = dict(collections.Counter(len(o) for o in orbs))
if len(orbs) != 85 or sizes != {8: 81, 4: 4}: fail(f"{len(orbs)} classes with sizes {sizes}; expected 85 = 81 of size 8 + 4 of size 4")
print("1. 664 distinct Costas arrays of order 30, closed under symmetry, 85 classes (81 of size 8, 4 of size 4)")

def run(args):
    try: r = subprocess.run([RUNG] + args, capture_output=True, text=True)
    except OSError as e: fail(f"cannot run {RUNG}: {e} (build it with `make`)")
    if r.returncode != 0: fail(f"costas_rung {' '.join(args)} exited with status {r.returncode}: {r.stderr.strip()[:200]}")
    return r.stdout

with tempfile.TemporaryDirectory() as d:
    out = os.path.join(d, 'cat30.txt'); run(['cat', '30', out])
    if open(out, 'rb').read() != raw: fail("`costas_rung cat 30` does not regenerate the catalogue file")
print("2. `costas_rung cat 30` regenerates the file exactly")

h = hashlib.sha256(raw).hexdigest()
if h != QINLI_ALL_SHA256: fail(f"file digest {h} differs from the recorded digest of the Qin-Li list")
print("3. byte-identical to the list published with the Qin-Li order-30 enumeration (SHA-256 " + h[:16] + "...)")

o = run(['run', '30', CAT, '0', '1', '--full', '--no-prune', '--thresh', '2'])
def need(o, pat, what):
    m = re.search(pat, o, re.M)
    if not m: fail("sweep output lacks " + what)
    return m
PLACE2, CONF2 = 664 * 496 * 496, 664 * 496 * 496 * 2
need(o, r'^CATALOGUE order=30 entries=664 distinct=664 d4_orbits=85 all_score_zero=yes$', "the expected catalogue line")
need(o, r'^RUNG order=30 k=2 mode=full cores=664 .*core_range=\[0,664\) thresh=2$', "the expected RUNG line (k=2, full mode, all 664 cores)")
need(o, r'^STATUS EXHAUSTED$', "STATUS EXHAUSTED")
m = need(o, r'^COUNTS placements=(\d+) survivors=\d+ configs=(\d+) costas=(\d+)', "the COUNTS line")
if int(m.group(1)) != PLACE2: fail(f"{m.group(1)} placements, expected {PLACE2}")
if int(m.group(2)) != CONF2: fail(f"{m.group(2)} configurations scored, expected {CONF2}: the sweep was pruned or incomplete")
if int(m.group(3)) != 0: fail(f"{m.group(3)} Costas arrays of order 32 reported")
m = need(o, r'^HIST 0:(\d+) 1:(\d+) 2:(\d+)\s*$', "the histogram at defects 0, 1, 2")
if (m.group(1), m.group(2), m.group(3)) != ('0', '0', '8'): fail(f"configurations at defect 0/1/2 are {m.group(1)}/{m.group(2)}/{m.group(3)}, expected 0/0/8")
print(f"4. two-point sweep, unpruned: all {CONF2:,} configurations scored; defect 0/1/2 counts 0/0/8")

import json
c31 = tuple(json.load(open(os.path.join(R, 'catalogues', 'near_miss_order32.json')))['c31']['rows'])
eight = sorted(orbit(c31))
if len(eight) != 8 or not all(costas(q) for q in eight): fail("the class of C31 is not eight Costas arrays")
def compress(q):
    r = sorted(q); return tuple(r.index(x) for x in q)
for q in eight:
    parents = [i for i in range(31) if compress(q[:i] + q[i+1:]) in T]
    if not parents: fail("an order-31 array of the C31 class has no parent in the order-30 catalogue")
with tempfile.TemporaryDirectory() as d:
    f = os.path.join(d, 'c31.txt')
    open(f, 'w').write(''.join(' '.join(map(str, q)) + '\n' for q in eight))
    o1 = run(['run', '31', f, '0', '1', '--full', '--no-prune', '--thresh', '2'])
need(o1, r'^CATALOGUE order=31 entries=8 distinct=8 d4_orbits=1 all_score_zero=yes$', "the expected order-31 catalogue line")
need(o1, r'^RUNG order=31 k=1 mode=full cores=8 ', "the expected RUNG line (k=1, full mode, 8 cores)")
need(o1, r'^STATUS EXHAUSTED$', "STATUS EXHAUSTED (order 31)")
m = need(o1, r'^COUNTS placements=(\d+) survivors=\d+ configs=(\d+) costas=(\d+)', "the COUNTS line (order 31)")
if (int(m.group(1)), int(m.group(2)), int(m.group(3))) != (8192, 8192, 0): fail(f"order-31 sweep: placements/configs/costas = {m.groups()}, expected 8192/8192/0")
m = need(o1, r'^HIST 0:(\d+) 1:(\d+) 2:(\d+)\s*$', "the histogram (order 31)")
if (m.group(1), m.group(2)) != ('0', '0'): fail("order-31 sweep found a configuration of defect 0 or 1")
print(f"5. the eight order-31 arrays: each has a parent among the 664; one-dot sweep, unpruned, 8,192 configurations, "
      f"defect 0/1/2 counts 0/0/{m.group(3)}")
print("ORDER-30 CHECK PASS")
