#!/usr/bin/env python3
"""Order-30 catalogue: generated set, reported census, and Paper 2's two-point augmentation sweep.

Checks, from first principles and with the released rung engine:
  1. catalogues/cat30_generated664.txt holds 664 distinct Costas arrays of order 30, closed under the
     eight symmetries of the square, in 85 classes (81 of size 8, 4 of size 4);
  2. `costas_rung cat 30` regenerates that file exactly;
  3. the file is byte-identical to `costas30_all.txt` of the order-30 enumeration reported by Qin and Li
     (Zenodo, doi:10.5281/zenodo.24386513): its SHA-256 equals the digest of their file recorded below.
     The comparison was made against their published file on 2026-12-23; their file is not copied here;
  4. the full two-point augmentation sweep over the file is exhaustive, covers 664 x 496 x 496 placements,
     and finds no Costas array of order 32; the minimum defect is 2, attained 8 times.

Together with the completeness of the Qin-Li enumeration (which is NOT verified here), item 4 says that no
order-32 Costas array has a Costas deletion minor of order 30.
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

o = run(['run', '30', CAT, '0', '1', '--full'])
def need(pat, what):
    m = re.search(pat, o, re.M)
    if not m: fail("sweep output lacks " + what)
    return m
need(r'^CATALOGUE order=30 entries=664 distinct=664 d4_orbits=85 all_score_zero=yes$', "the expected catalogue line")
need(r'^RUNG order=30 k=2 mode=full cores=664 .*core_range=\[0,664\)', "the expected RUNG line (k=2, full mode, all 664 cores)")
need(r'^STATUS EXHAUSTED$', "STATUS EXHAUSTED")
m = need(r'^COUNTS placements=(\d+) survivors=\d+ configs=\d+ costas=(\d+)', "the COUNTS line")
if int(m.group(1)) != 664 * 496 * 496: fail(f"{m.group(1)} placements, expected {664*496*496}")
if int(m.group(2)) != 0: fail(f"{m.group(2)} Costas arrays of order 32 reported")
m = need(r'^HIST 0:(\d+) 1:(\d+) 2:(\d+) ', "the histogram")
if (m.group(1), m.group(2), m.group(3)) != ('0', '0', '8'): fail("histogram at defect 0/1/2 is not 0/0/8")
need(r'^BEST_CORE_INTACT 2\b', "minimum defect 2")
print(f"4. two-point sweep: {664*496*496:,} placements, exhausted, 0 Costas arrays of order 32, minimum defect 2 (8 times)")
print("ORDER-30 CHECK PASS")
