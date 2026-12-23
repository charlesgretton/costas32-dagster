#!/usr/bin/env python3
"""Residue conditions, toroidal counts and admissible windows: the measurements behind Paper 7's section
on labelled residue caps. Standard library only; about a minute.

usage: residue_condition_study.py [OUTPUT.json]        (default: residue_condition_study.json beside this file)

Definitions (n is the order, p a permutation of 0..n-1, rows of p indexed by the lag a = 1..n-1):

  residue condition   in every ordinary difference row {p[x+a]-p[x] : 0 <= x < n-a} each residue mod n
                      occurs at most twice. A Costas array satisfies it: a nonzero residue has exactly two
                      representatives in the admissible range, d and d-n, and each may occur once.
                      "both orientations" applies it to p and to its inverse.
  labelled caps       for a modulus m, each residue mod m occurs in a row no more often than there are
                      admissible integers with that residue. For m dividing n these follow from the residue
                      condition (Paper 7); the script confirms it.
  toroidal counts     in every cyclic row {p[(x+a) mod n]-p[x] mod n : all x}, the multiplicities can be
                      split into `a` column-wrapping pairs and n-a others with every residue at most twice
                      on each side.
  positional torus    the same with the actual wrap bits of each pair; this is the Costas condition.
  admissible window   a toroidal translate (a, b) of p, read in the ordinary square, that is Costas.
"""
import collections, itertools, json, os, random, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def read_catalogue(rel):
    return [tuple(int(x) for x in l.replace(',', ' ').split()) for l in open(os.path.join(ROOT, rel)) if l.strip() and l[0].isdigit()]
def norm(p):
    m = min(p); return tuple(x - m for x in p)
def inv(p):
    q = [0] * len(p)
    for i, v in enumerate(p): q[v] = i
    return tuple(q)
def defect(p):
    n = len(p); s = set(); e = 0
    for i in range(n):
        for j in range(i + 1, n):
            k = (j - i, p[j] - p[i])
            if k in s: e += 1
            s.add(k)
    return e
def costas(p):
    n = len(p); s = set()
    for i in range(n):
        for j in range(i + 1, n):
            k = (j - i, p[j] - p[i])
            if k in s: return False
            s.add(k)
    return True

def residue_violations(q):
    """one orientation: total excess over two, over all rows and residues"""
    n = len(q)
    return sum(k - 2 for a in range(1, n) for k in collections.Counter((q[x + a] - q[x]) % n for x in range(n - a)).values() if k > 2)
def residue_ok(p): return residue_violations(p) == 0 and residue_violations(inv(p)) == 0

def divisor_caps(n):
    caps = {}
    for m in range(2, n + 1):
        if n % m == 0: caps[m] = collections.Counter(d % m for d in range(-(n - 1), n) if d != 0)
    return caps
def caps_ok(p, caps):
    n = len(p)
    for q in (p, inv(p)):
        for a in range(1, n):
            row = [q[x + a] - q[x] for x in range(n - a)]
            for m, cap in caps.items():
                c = collections.Counter(d % m for d in row)
                if any(v > cap[r] for r, v in c.items()): return False
    return True
def torus_counts_ok(p):
    n = len(p)
    for q in (p, inv(p)):
        for a in range(1, n):
            c = collections.Counter((q[(x + a) % n] - q[x]) % n for x in range(n))
            if max(c.values()) > 4: return False
            lo = sum(max(0, v - 2) for v in c.values()); hi = sum(min(2, v) for v in c.values())
            if not lo <= a <= hi: return False
    return True
def torus_positional_ok(p):
    n = len(p); seen = set()
    for a in range(1, n):
        for x in range(n):
            y = (x + a) % n
            key = (a, (p[y] - p[x]) % n, y < x, p[y] < p[x])
            if key in seen: return False
            seen.add(key)
    return True

def orbit(p):
    n = len(p); res = set(); q = list(p)
    for _ in range(2):
        for _ in range(4):
            r = [0] * n
            for i in range(n): r[q[i]] = n - 1 - i
            q = r; res.add(tuple(q))
        iv = [0] * n
        for i in range(n): iv[q[i]] = i
        q = iv
    return res
def windows(p):
    n = len(p); W = []
    for a in range(n):
        q = p[a:] + p[:a]
        for b in range(n):
            if costas(tuple((x + b) % n for x in q)): W.append((a, b))
    return W
def is_prime(m): return m > 1 and all(m % d for d in range(2, int(m ** 0.5) + 1))
def geometric(seq, pr):
    if any(v % pr == 0 for v in seq): return False
    g = seq[1] * pow(seq[0], -1, pr) % pr
    return all(seq[i + 1] % pr == g * seq[i] % pr for i in range(len(seq) - 1))
def welch_form(p):
    """order pr-1 with pr prime: some symmetry image is i -> k g^i - 1 (mod pr)"""
    pr = len(p) + 1
    return is_prime(pr) and any(geometric([v + 1 for v in q], pr) for q in orbit(p))
def one_gap_form(p):
    """order pr prime: some symmetry image is q0 = c, q_i = c + k g^(i-1) (mod pr), the form of the two
    order-29 arrays of Rickard's one-gap construction. A test of that formula, not of his construction."""
    pr = len(p)
    return is_prime(pr) and any(geometric([(q[i] - q[0]) % pr for i in range(1, pr)], pr) for q in orbit(p))
def welch_arrays(pr):
    res = set()
    for g in range(2, pr):
        if len({pow(g, i, pr) for i in range(pr - 1)}) != pr - 1: continue
        for c in range(pr - 1): res.add(tuple(pow(g, i + c, pr) - 1 for i in range(pr - 1)))
    return sorted(res)

N32 = (31,30,2,8,1,14,12,7,4,20,0,18,9,13,21,10,11,26,25,6,28,24,3,15,5,19,22,27,29,16,23,17)

def tally(perms, caps, top):
    T = collections.defaultdict(lambda: [0, 0, 0, 0])
    for p in perms:
        d = defect(p); r = residue_ok(p); t = torus_counts_ok(p)
        row = T[min(d, top)]; row[0] += 1; row[1] += r; row[2] += t; row[3] += (r and t)
    return {(f'defect>={top}' if k == top else f'defect={k}'): dict(permutations=v[0], residue_condition=v[1], toroidal_counts=v[2], both=v[3]) for k, v in sorted(T.items())}

def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'residue_condition_study.json')
    out = {}; t0 = time.time()

    # 1. order 8, every permutation: the hierarchy collapses, and the positional condition is Costas
    caps8 = divisor_caps(8); collapse = True; positional = True; redundant = True; perms8 = list(itertools.permutations(range(8)))
    for p in perms8:
        r = residue_ok(p)
        if caps_ok(p, caps8) != r: collapse = False
        if r and not torus_counts_ok(p): redundant = False          # Paper 7: the toroidal counts follow
        if torus_positional_ok(p) != costas(p): positional = False
    out['order8_all_permutations'] = dict(table=tally(perms8, caps8, 4), caps_at_all_divisors_equal_residue_condition=collapse,
                                          residue_condition_implies_toroidal_counts=redundant,
                                          positional_condition_equals_costas=positional)
    print('order 8: residue condition implies the toroidal counts on all 40320 permutations:', redundant)
    print('order 8: caps at every divisor == residue condition on all 40320 permutations:', collapse)
    print('order 8: positional toroidal condition == Costas on all 40320 permutations:', positional)
    for k, v in out['order8_all_permutations']['table'].items(): print('   ', k, v)

    # 2. order 16: every single swap of every Welch array
    W16 = welch_arrays(17); assert all(costas(w) for w in W16); caps16 = divisor_caps(16)
    swaps = []
    for w in W16:
        for i in range(16):
            for j in range(i + 1, 16):
                q = list(w); q[i], q[j] = q[j], q[i]; swaps.append(tuple(q))
    out['order16_single_swaps_of_welch'] = dict(welch_arrays=len(W16), table=tally(swaps, caps16, 7),
        collapse_holds=all(caps_ok(q, caps16) == residue_ok(q) for q in swaps[::7]),
        residue_condition_implies_toroidal_counts=all(torus_counts_ok(q) for q in swaps if residue_ok(q)))
    print('order 16: %d Welch arrays, %d single swaps' % (len(W16), len(swaps)))
    for k, v in out['order16_single_swaps_of_welch']['table'].items(): print('   ', k, v)

    # 3. order 32: N32, its swaps, random permutations
    caps32 = divisor_caps(32); sw = []
    for i in range(32):
        for j in range(i + 1, 32):
            q = list(N32); q[i], q[j] = q[j], q[i]; sw.append(tuple(q))
    rng = random.Random(20261223); rnd = []
    for _ in range(2000):
        q = list(range(32)); rng.shuffle(q); rnd.append(tuple(q))
    viol = []
    for name, q in (('array', N32), ('transpose', inv(N32))):
        for a in range(1, 32):
            row = [q[x + a] - q[x] for x in range(32 - a)]
            for r, k in collections.Counter(d % 32 for d in row).items():
                if k > 2: viol.append(dict(orientation=name, lag=a, residue=r, entries=sorted(d for d in row if d % 32 == r)))
    out['order32'] = dict(
        N32=dict(defect=defect(N32), residue_condition=residue_ok(N32), toroidal_counts=torus_counts_ok(N32), violations=viol),
        single_swaps_of_N32=dict(n=len(sw), residue_condition=sum(residue_ok(q) for q in sw), toroidal_counts=sum(torus_counts_ok(q) for q in sw)),
        random_permutations=dict(n=len(rnd), seed=20261223, residue_condition=sum(residue_ok(q) for q in rnd), toroidal_counts=sum(torus_counts_ok(q) for q in rnd)),
        collapse_holds_on_N32_and_swaps=all(caps_ok(q, caps32) == residue_ok(q) for q in [N32] + sw))
    print('order 32:', json.dumps(out['order32']))

    # 4. the two order-32 witnesses
    wit = json.load(open(os.path.join(ROOT, 'catalogues', 'residue_witness_order32.json')))
    out['witnesses'] = {}
    for key in ('paper7_one_orientation', 'both_orientations'):
        h = tuple(wit[key]['rows'])
        out['witnesses'][key] = dict(defect=defect(h), costas=costas(h), violations_array=residue_violations(h), violations_transpose=residue_violations(inv(h)),
                                     caps_all_divisors_both_orientations=caps_ok(h, caps32), toroidal_counts=torus_counts_ok(h))
        print('witness', key, out['witnesses'][key])

    # 5. admissible windows, by form
    tab = {}
    for order, f in ((11, 'catalogues/cat11.txt'), (12, 'catalogues/cat12.txt'), (13, 'catalogues/cat13.txt'), (28, 'catalogues/cat28.txt'),
                     (29, 'catalogues/cat29_census.txt'), (30, 'catalogues/cat30_generated664.txt')):
        A = [norm(p) for p in read_catalogue(f)]; c = collections.Counter(); multi = 0; multi_form = 0
        for p in A:
            W = windows(p); form = 'Welch' if welch_form(p) else ('one-gap form' if one_gap_form(p) else 'other')
            lie = 'single' if len(W) == 1 else ('rows only' if all(a == 0 for a, b in W) else ('columns only' if all(b == 0 for a, b in W) else 'both coordinates'))
            c[f'{len(W)} windows | {lie} | {form}'] += 1
            if len(W) > 1: multi += 1; multi_form += (form != 'other')
        tab[order] = dict(arrays=len(A), with_two_or_more_windows=multi, of_those_welch_or_one_gap_form=multi_form, detail=dict(sorted(c.items())))
        print(f'order {order}: {len(A)} arrays, {multi} with two or more windows, {multi_form} of those of Welch or one-gap form')
    out['admissible_windows'] = tab

    # 6. counterexamples to "a Costas array of prime order whose unit vertical translate is Costas has the one-gap form"
    cex = []
    for P in ((0,2,5,1,6,4,3), (0,2,5,1,8,3,9,10,7,6,4)):
        n = len(P); P1 = tuple((x + 1) % n for x in P)
        cex.append(dict(order=n, array=list(P), costas=costas(P), unit_vertical_translate=list(P1), translate_costas=costas(P1), one_gap_form=one_gap_form(P)))
        print('counterexample', cex[-1])
    out['unit_translation_counterexamples'] = cex

    # 7. the one-gap form does not force a second window either
    Q = (0,10,5,8,4,2,1,6,3,7,9)
    out['one_gap_form_with_a_single_window'] = dict(order=11, array=list(Q), costas=costas(Q), one_gap_form=one_gap_form(Q),
        formula=dict(c=0, k=10, g=6, holds=all((Q[i] - Q[0]) % 11 == 10 * pow(6, i - 1, 11) % 11 for i in range(1, 11))), windows=len(windows(Q)))
    print('one-gap form with a single window', out['one_gap_form_with_a_single_window'])
    out['seconds'] = round(time.time() - t0)
    json.dump(out, open(out_path, 'w'), indent=1); print('wrote', out_path)

if __name__ == '__main__':
    main()
