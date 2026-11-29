"""Referee's search for a multiset of fourteen elements with more than 4046 bad signings (or, with obj S / IIIX, for a
(10,2,2) multiset breaking a piece of the row).  Annealing on the residues modulo the prime powers of n; the count on
the way is by an integer hash of the remainders (exact integers in float64, a random combination with large weights);
every best of a run is recounted exactly with rlib.count / rlib.pieces.
usage: hunt.py OBJ SEED SECONDS n1,n2,...      OBJ in total, S, IIIX"""
import sys, time, random
import numpy as np
import rlib

OBJ = sys.argv[1]; SEED = int(sys.argv[2]); SECS = float(sys.argv[3]); MODS = [int(x) for x in sys.argv[4].split(',')]
rng = random.Random(SEED)
M = 14
A = rlib.signsf(M); AI = rlib.signs(M)
SUM = AI.sum(axis=1)

def factor(n):
    f = []; p = 3
    while n > 1:
        if n % p == 0:
            q = 1
            while n % p == 0: n //= p; q *= p
            f.append((p, q))
        p += 2
    return f

class Ctx:
    def __init__(self, n):
        self.n = n; self.f = factor(n); self.mods = [q for p, q in self.f]
        self.divs = rlib.divisors(n); self.v3 = np.array([rlib.v3(d) for d in self.divs])
        tab = np.zeros((n, len(self.divs)), dtype=np.float64)
        for k, d in enumerate(self.divs):
            R = rlib.redmat(d)
            rowsum = int(np.abs(R).sum(axis=1).max())
            wb = 36
            while 14 * rowsum * (1 << wb) >= 2 ** 52: wb -= 1
            assert wb >= 24, (n, d, wb)
            w = [rng.randrange(1, 1 << wb) for _ in range(R.shape[1])]
            h = [sum(int(R[j, t]) * w[t] for t in range(R.shape[1])) for j in range(d)]
            tab[:, k] = np.array([h[b % d] for b in range(n)], dtype=np.float64)
        self.tab = tab
    def el(self, comp): return rlib.crt(comp, self.mods)
    def hmask(self, B):
        return (A @ self.tab[B]) == 0          # signings x divisors

def obj_total(cx, B):
    return 2 * int(cx.hmask(B).any(axis=1).sum())

def split_ok(cx, B):
    """first split modulo 3 (level 1) is (10,2,2); returns the index lists or None"""
    cl = {}
    for i, b in enumerate(B): cl.setdefault(b % 3, []).append(i)
    if sorted(len(c) for c in cl.values()) != [2, 2, 10]: return None
    return sorted(cl.values(), key=lambda c: -len(c))

def obj_piece(cx, B, which):
    cls = split_ok(cx, B)
    if cls is None: return -1
    hm = cx.hmask(B)
    F0 = SUM == 0
    N = hm[:, cx.v3 == 0].any(axis=1)
    if which == 'S':
        II = hm[:, cx.v3 == 1].any(axis=1)
        sc = AI[:, cls[0]].sum(axis=1); sp = AI[:, cls[1]].sum(axis=1); sq = AI[:, cls[2]].sum(axis=1)
        T = (sc == sp) & (sp == sq)
        return 2 * int((II & ~F0 & ~N & ~T).sum())
    III = hm[:, cx.v3 >= 2].any(axis=1)
    return 2 * int((III & ~F0 & ~N).sum())

def objective(cx, B):
    if OBJ == 'total': return obj_total(cx, B)
    return obj_piece(cx, B, OBJ)

def exact(cx, B):
    if OBJ == 'total': return rlib.count(B, cx.n)
    pc = rlib.pieces(B, cx.n)
    if pc['j0'] != 1 or [len(c) for c in pc['cls']] != [10, 2, 2]: return -1
    F0 = pc['F0']; Np = pc['N'] & ~F0; cls = pc['cls']
    if OBJ == 'S':
        sc = AI[:, cls[0]].sum(axis=1); sp = AI[:, cls[1]].sum(axis=1); sq = AI[:, cls[2]].sum(axis=1)
        T = (sc == sp) & (sp == sq)
        return 2 * int((pc['II'] & ~F0 & ~Np & ~T).sum())
    return 2 * int((pc['III'] & ~F0 & ~Np).sum())

def start(cx, kind):
    f = cx.f
    comps = []
    if kind == 'pairs':
        base = []
        for t in range(7):
            c = []
            for (p, q) in f:
                if p == 3:
                    top = 0 if t < 5 else (1 if t == 5 else 2)
                    c.append((top + 3 * rng.randrange(q // 3)) % q if OBJ != 'total' or rng.random() < 0.7 else rng.randrange(q))
                else:
                    c.append(rng.randrange(q))
            base.append(c)
        comps = [list(c) for c in base for _ in (0, 1)]
    else:
        for t in range(M):
            c = []
            for (p, q) in f:
                if p == 3:
                    top = 0 if t < 10 else (1 if t < 12 else 2)
                    if OBJ == 'total' and kind == 'rand': top = rng.randrange(3)
                    c.append((top + 3 * rng.randrange(q // 3)) % q)
                else:
                    c.append(rng.randrange(q))
            comps.append(c)
    return comps

def move(cx, comps):
    new = [list(c) for c in comps]
    f = cx.f
    i = rng.randrange(M)
    k = rng.randrange(len(f)); p, q = f[k]
    r = rng.random()
    same = [j for j in range(M) if comps[j] == comps[i]] if rng.random() < 0.5 else [i]
    if r < 0.35:
        val = rng.randrange(q)
    elif r < 0.7:
        val = comps[rng.randrange(M)][k]
    elif r < 0.85:
        val = (comps[rng.randrange(M)][k] + (q // p) * rng.randrange(p)) % q
    elif r < 0.93:
        j = rng.randrange(M)                      # copy a whole element (make a pair)
        for s in same: new[s] = list(comps[j])
        return new
    else:
        val = (comps[i][k] + rng.randrange(1, q)) % q
    if OBJ != 'total' and p == 3:
        val = (comps[i][k] % 3 + 3 * (val // 3)) % q      # keep the class modulo 3
    for s in same: new[s][k] = val
    return new

t0 = time.time(); best_all = (-1, None, None); runs = []; evals = 0
ctxs = {}
while time.time() - t0 < SECS:
    n = rng.choice(MODS)
    if n not in ctxs: ctxs[n] = Ctx(n)
    cx = ctxs[n]
    kind = rng.choice(['pairs', 'rand', 'split'])
    comps = start(cx, kind)
    B = [cx.el(c) for c in comps]; cur = objective(cx, B); evals += 1
    best = (cur, list(B)); T = rng.choice([3.0, 6.0, 10.0]); steps = 6000; stale = 0
    for it in range(steps):
        if time.time() - t0 > SECS: break
        nc = move(cx, comps); nB = [cx.el(c) for c in nc]; val = objective(cx, nB); evals += 1
        temp = T * (1 - it / steps) + 0.3
        if val >= cur or rng.random() < np.exp((val - cur) / temp):
            comps, B, cur = nc, nB, val
        if cur > best[0]: best = (cur, list(B)); stale = 0
        else: stale += 1
        if stale > 2500: break
    ex = exact(cx, sorted(best[1]))
    runs.append((n, kind, best[0], ex))
    flag = '' if ex == best[0] else '  HASH AND EXACT DIFFER'
    lim = {'total': 4046, 'S': 8, 'IIIX': 152}[OBJ]
    if ex > lim: flag += '  ABOVE THE BOUND %d: REFUTATION CANDIDATE' % lim
    print('run %d Z_%d %s: best %d exact %d %s%s' % (len(runs), n, kind, best[0], ex, sorted(best[1]), flag), flush=True)
    if ex > best_all[0]: best_all = (ex, n, sorted(best[1]))
from collections import Counter
c = Counter((n, ex) for n, kind, b, ex in runs)
print('SUMMARY obj %s seed %d moduli %s: runs %d, evaluations %d, seconds %d' % (OBJ, SEED, MODS, len(runs), evals, time.time() - t0))
print('   best exact of each run (modulus, value: runs):', '; '.join('Z_%d %d: %d' % (n, v, k) for (n, v), k in sorted(c.items())))
print('   BEST: %d on Z_%s %s' % best_all)
