#!/usr/bin/env python3
"""Integral versus fractional completion of partial Costas permutations, exhaustively at small orders.

A prefix of length k places dots in columns 0..k-1 with no repeated displacement vector. For every such
prefix of every order in the range given, this script decides

  E(P)   an integral Costas completion exists (by lookup in the complete list of Costas arrays), and
  L2(P)  the pair-marginal relaxation of Paper 10 is feasible with the prefix fixed:
           x[i,r] >= 0, rows and columns of x sum to 1,
           y[i,j,r,s] >= 0 for columns i<j and rows r != s,
           sum_s y[i,j,r,s] = x[i,r],  sum_r y[i,j,r,s] = x[j,s],
           for every displacement (d,e): the sum of y[i,j,r,s] with j-i=d, s-r=e is at most 1,
           x[c,r] = 1 for each dot (c,r) of the prefix,

and tabulates, by order and depth, the prefixes with no integral completion and those of them that are
fractionally feasible. For the smallest such prefix it writes the fractional point as exact rationals.

usage: separation_study.py NMIN NMAX OUTPUT.json        needs numpy and scipy (HiGHS)
The LP is solved in floating point; a feasibility verdict of this script is therefore numerical. The
certificate it writes is exact, and tools/verify_fractional_certificate.py checks it with rationals."""
import json, sys, time
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

def costas_arrays(n):
    out = []; p = [0] * n; used = [False] * n; seen = set()
    def rec(c):
        if c == n: out.append(tuple(p)); return
        for r in range(n):
            if used[r]: continue
            new = [(c - i, r - p[i]) for i in range(c)]
            if any(v in seen for v in new): continue
            used[r] = True; p[c] = r; seen.update(new); rec(c + 1); seen.difference_update(new); used[r] = False
    rec(0); return out

def prefixes(n, k):
    """every collision-free placement of columns 0..k-1"""
    out = []; p = []; used = [False] * n; seen = set()
    def rec(c):
        if c == k: out.append(tuple(p)); return
        for r in range(n):
            if used[r]: continue
            new = [(c - i, r - p[i]) for i in range(c)]
            if any(v in seen for v in new): continue
            used[r] = True; p.append(r); seen.update(new); rec(c + 1); seen.difference_update(new); p.pop(); used[r] = False
    rec(0); return out

class Model:
    def __init__(self, n):
        self.n = n; self.yid = {}; k = n * n
        for i in range(n):
            for j in range(i + 1, n):
                for r in range(n):
                    for s in range(n):
                        if r != s: self.yid[(i, j, r, s)] = k; k += 1
        self.nv = k; x = lambda i, r: i * n + r
        eq = []; ub = []
        for i in range(n): eq.append(({x(i, r): 1 for r in range(n)}, 1))
        for r in range(n): eq.append(({x(i, r): 1 for i in range(n)}, 1))
        for i in range(n):
            for j in range(i + 1, n):
                for r in range(n): eq.append(({**{self.yid[(i, j, r, s)]: 1 for s in range(n) if s != r}, x(i, r): -1}, 0))
                for s in range(n): eq.append(({**{self.yid[(i, j, r, s)]: 1 for r in range(n) if r != s}, x(j, s): -1}, 0))
        cap = {}
        for (i, j, r, s), v in self.yid.items(): cap.setdefault((j - i, s - r), {})[v] = 1
        for co in cap.values(): ub.append((co, 1))
        def mat(L):
            rr = []; cc = []; vv = []
            for t, (co, b) in enumerate(L):
                for c, v in co.items(): rr.append(t); cc.append(c); vv.append(v)
            return coo_matrix((vv, (rr, cc)), shape=(len(L), self.nv)).tocsr(), np.array([b for _, b in L], float)
        (self.Aeq, self.beq), (self.Aub, self.bub) = mat(eq), mat(ub)
    def solve(self, prefix, objective=None):
        lb = np.zeros(self.nv); ubd = np.ones(self.nv)
        for c, r in enumerate(prefix): lb[c * self.n + r] = 1
        res = linprog(np.zeros(self.nv) if objective is None else objective, A_ub=self.Aub, b_ub=self.bub, A_eq=self.Aeq, b_eq=self.beq,
                      bounds=np.column_stack([lb, ubd]), method='highs-ds')
        return res

def exact_point(model, prefix, sol):
    """rationalise a floating-point vertex and check every constraint exactly; None if that fails"""
    n = model.n
    for den in (12, 60, 420, 5040, 10 ** 6):
        v = [Fraction(float(t)).limit_denominator(den) for t in sol]
        x = lambda i, r: v[i * n + r]
        ok = all(t >= 0 for t in v) and all(sum(x(i, r) for r in range(n)) == 1 for i in range(n)) and all(sum(x(i, r) for i in range(n)) == 1 for r in range(n))
        ok = ok and all(x(c, r) == 1 for c, r in enumerate(prefix))
        if ok:
            for i in range(n):
                for j in range(i + 1, n):
                    for r in range(n):
                        if sum(v[model.yid[(i, j, r, s)]] for s in range(n) if s != r) != x(i, r): ok = False
                    for s in range(n):
                        if sum(v[model.yid[(i, j, r, s)]] for r in range(n) if r != s) != x(j, s): ok = False
        if ok:
            cap = {}
            for (i, j, r, s), idx in model.yid.items(): cap[(j - i, s - r)] = cap.get((j - i, s - r), 0) + v[idx]
            ok = all(t <= 1 for t in cap.values())
        if ok: return v, den
    return None, None

def main():
    nmin, nmax, outp = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    out = {'definition': 'prefix = collision-free placement of columns 0..k-1; E = integral completion exists; L2 = pair-marginal relaxation feasible', 'orders': {}}
    first = None; t0 = time.time()
    for n in range(nmin, nmax + 1):
        arrays = costas_arrays(n); model = Model(n); rows = []
        infeasible_parents = set()          # dead prefixes of the previous depth with an infeasible relaxation
        for k in range(1, n + 1):
            live = {a[:k] for a in arrays}; P = prefixes(n, k); dead = [p for p in P if p not in live]
            feas = []; infeasible_now = set(); solved = 0
            for p in dead:
                # monotonicity: fixing one more dot only adds constraints, so an extension of an infeasible
                # prefix is infeasible and needs no LP
                if p[:-1] in infeasible_parents: infeasible_now.add(p); continue
                res = model.solve(p); solved += 1
                if res.status == 0: feas.append((p, res.x))
                elif res.status == 2: infeasible_now.add(p)
                else: raise SystemExit(f'LP status {res.status} at n={n} prefix {p}')
            infeasible_parents = infeasible_now
            # soundness control: a sample of completable prefixes must be feasible
            ctl = sorted(live)[:: max(1, len(live) // 25)]
            if not all(model.solve(p).status == 0 for p in ctl): raise SystemExit(f'relaxation cut a completable prefix at n={n}, k={k}')
            rows.append(dict(depth=k, prefixes=len(P), completable=len(P) - len(dead), dead=len(dead), dead_and_L2_feasible=len(feas), lps_solved=solved))
            print(f'n={n} k={k}: prefixes {len(P)}, dead {len(dead)}, dead and fractionally feasible {len(feas)}   [{time.time()-t0:.0f}s]', flush=True)
            if feas and first is None:
                for p, sol in feas:
                    v, den = exact_point(model, p, sol)
                    if v is not None:
                        first = dict(order=n, depth=k, prefix=list(p), denominator_bound_used=den, same_order_and_depth=len(feas),
                                     x={f'{i},{r}': str(v[i * n + r]) for i in range(n) for r in range(n) if v[i * n + r] != 0},
                                     y={f'{i},{j},{r},{s}': str(v[idx]) for (i, j, r, s), idx in model.yid.items() if v[idx] != 0})
                        print('   first exact separation:', p, 'denominators up to', max(f.denominator for f in v)); break
                else: print('   feasible prefixes found but none rationalised exactly')
        out['orders'][n] = dict(costas_arrays=len(arrays), by_depth=rows)
        json.dump(dict(out, first_exact_separation=first), open(outp, 'w'), indent=1)
    print('wrote', outp)

if __name__ == '__main__':
    main()
