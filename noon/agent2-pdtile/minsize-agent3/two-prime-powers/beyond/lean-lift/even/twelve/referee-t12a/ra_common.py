# structure helpers and generators (referee's own)
import sys, random, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t12a')
import numpy as np
from rlib import *

def vp(n, p):
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a

def level_groups(B, p, i):
    """groups at level i of p: dict (class mod p^(i-1)) -> dict (class mod p^i) -> size"""
    g = {}
    for b in B:
        g.setdefault(b % p ** (i - 1), {}).setdefault(b % p ** i, 0)
        g[b % p ** (i - 1)][b % p ** i] += 1
    return g

def live_levels(B, n, p):
    """list of (i, sorted list of size lists of the full groups, number of elements outside the full groups)"""
    out = []
    for i in range(1, vp(n, p) + 1):
        g = level_groups(B, p, i)
        full = [tuple(sorted(s.values(), reverse=True)) for s in g.values() if len(s) == p]
        if full:
            out.append((i, tuple(sorted(full, reverse=True)), len(B) - sum(sum(f) for f in full)))
    return out

def class_sizes(B, q):
    c = {}
    for b in B:
        c[b % q] = c.get(b % q, 0) + 1
    return sorted(c.values(), reverse=True)

def crt(res, mods):
    """res[i] mod mods[i] (pairwise coprime) -> value mod product"""
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n

def tree_residues(rng, m, p, a):
    """m residues modulo p^a drawn as a random tree: at each level each occupied class sends its elements
    into k of its p subclasses, k random (1, 2, ..., p), with random weights."""
    res = [0] * m
    groups = [list(range(m))]
    for lev in range(a):
        new = []
        for g in groups:
            mode = rng.random()
            if mode < 0.35:
                k = 1
            elif mode < 0.7:
                k = p
            else:
                k = rng.randint(1, p)
            digs = rng.sample(range(p), k)
            w = [rng.random() ** 2 + 0.05 for _ in digs]
            sub = {}
            if k == p and rng.random() < 0.6 and len(g) >= p:
                # all subclasses occupied
                perm = g[:]
                rng.shuffle(perm)
                for t, e in enumerate(perm[:p]):
                    sub.setdefault(digs[t], []).append(e)
                rest = perm[p:]
            else:
                rest = g
            for e in rest:
                d = rng.choices(digs, w)[0]
                sub.setdefault(d, []).append(e)
            for d, els in sub.items():
                for e in els:
                    res[e] += d * p ** lev
                new.append(els)
        groups = new
    return res

def factor_pp(n):
    out = []
    p = 3
    while n > 1:
        if n % p == 0:
            a = vp(n, p)
            out.append((p, a))
            n //= p ** a
        p += 2
    return out

def tree_multiset(rng, m, n):
    pps = factor_pp(n)
    cols = [tree_residues(rng, m, p, a) for p, a in pps]
    mods = [p ** a for p, a in pps]
    return sorted(crt([c[e] for c in cols], mods) for e in range(m))

def check_N12(B, n, r=None):
    """Lemma N12 on a twelve-element multiset, from exact counts.  Returns (list of failures, info)."""
    if r is None:
        r = analyse(B, n)
    F0 = r['F0']
    Np = r['Np']
    fails = []
    l5 = live_levels(B, n, 5)
    l7 = live_levels(B, n, 7)
    N5 = np.zeros_like(F0)
    N7 = np.zeros_like(F0)
    i1 = l5[0][0] if l5 else None
    if i1 is not None:
        N5 = r['masks'][5 ** i1] & ~F0
    if l7:
        if len(l7) > 1:
            fails.append('two live levels of 7')
        l = l7[0][0]
        N7 = r['masks'][7 ** l] & ~F0
        if i1 is not None:
            N7 = N7 | (r['masks'][7 ** l * 5 ** i1] & ~F0)
    n5, n7, npr = int(N5.sum()), int(N7.sum()), int(Np.sum())
    if npr > 8:
        fails.append("N' has %d > 8" % npr)
    if not (Np == (N5 | N7)).all():
        fails.append("N' is not N_5 u N_7")
    if n5 and n7:
        fails.append('N_5 and N_7 both nonempty')
    if n5 > 8 or n7 > 6:
        fails.append('N_5 %d or N_7 %d too large' % (n5, n7))
    if i1 is not None:
        cs = class_sizes(B, 5 ** i1)
        if n5 and cs[0] > 4:
            fails.append('N_5 nonempty with a class of %d' % cs[0])
        if n7 and cs[0] < 6:
            fails.append('N_7 nonempty with largest class %d' % cs[0])
        if npr > 6 and not (l5[0][1] == ((4, 2, 2, 2, 2),) and l5[0][2] == 0):
            fails.append("N' = %d > 6 without ((4,2,2,2,2);0): %r" % (npr, l5[0]))
    else:
        if npr:
            fails.append("N' nonempty without a live level of 5")
    info = dict(n5=n5, n7=n7, np=npr, s5=(l5[0][1:] if l5 else None), s7=(l7[0][1:] if l7 else None))
    return fails, info

ROW = {(12,): 8, (11, 1): 8, (10, 2): 92, (9, 3): 134, (8, 4): 56, (7, 5): 152, (6, 6): 92, (10, 1, 1): 102,
       (9, 2, 1): 8, (8, 3, 1): 86, (8, 2, 2): 154, (7, 4, 1): 78, (7, 3, 2): 106, (6, 5, 1): 88, (6, 4, 2): 152,
       (6, 3, 3): 134, (5, 5, 2): 104, (5, 4, 3): 148, (4, 4, 4): 138}
ROW_II = {(12,): 0, (11, 1): 0, (10, 2): 4, (9, 3): 0, (8, 4): 0, (7, 5): 16, (6, 6): 0, (10, 1, 1): 94,
          (9, 2, 1): 0, (8, 3, 1): 78, (8, 2, 2): 114, (7, 4, 1): 70, (7, 3, 2): 26, (6, 5, 1): 80, (6, 4, 2): 120,
          (6, 3, 3): 78, (5, 5, 2): 32, (5, 4, 3): 80, (4, 4, 4): 130}
ROW_III = {(12,): 0, (11, 1): 0, (10, 2): 80, (9, 3): 126, (8, 4): 48, (7, 5): 128, (6, 6): 84, (10, 1, 1): 0,
           (9, 2, 1): 0, (8, 3, 1): 0, (8, 2, 2): 32, (7, 4, 1): 0, (7, 3, 2): 72, (6, 5, 1): 0, (6, 4, 2): 24,
           (6, 3, 3): 48, (5, 5, 2): 64, (5, 4, 3): 60, (4, 4, 4): 0}
assert all(ROW[k] == ROW_II[k] + ROW_III[k] + 8 for k in ROW) and len(ROW) == 19

def check_row(B, n, r=None):
    """Theorem A's row for the multiset, and for (8,2,2) the pieces of the proof; returns failures, info."""
    if r is None:
        r = analyse(B, n)
    F0 = r['F0']
    sizes = r['sizes']
    fails = []
    tot = int((r['bad'] & ~F0).sum())
    ii = int((r['II'] & ~F0).sum())
    iii = int((r['III'] & ~F0).sum())
    npr = int(r['Np'].sum())
    if tot > ROW[sizes]:
        fails.append('ROW EXCEEDED: %r has %d > %d' % (sizes, tot, ROW[sizes]))
    if ii > ROW_II[sizes]:
        fails.append('II exceeded: %r has %d > %d' % (sizes, ii, ROW_II[sizes]))
    if iii > ROW_III[sizes]:
        fails.append('III exceeded: %r has %d > %d' % (sizes, iii, ROW_III[sizes]))
    if npr > 8:
        fails.append("N' %d > 8" % npr)
    if not (r['bad'] == (F0 | r['Np'] | r['II'] | r['III'])).all():
        fails.append('cover of Lemma T fails')
    extra = None
    if sizes == (8, 2, 2):
        j0 = r['j0']
        at3 = r['masks'][3 ** j0] & ~F0
        S = r['S']
        c8, p1, p2 = r['cls']
        s8, sp, sq = S[:, c8].sum(axis=1), S[:, p1].sum(axis=1), S[:, p2].sum(axis=1)
        eq = (s8 == sp) & (sp == sq) & (s8 != 0)
        if int(at3.sum()) != 112 or not (at3 == eq).all():
            fails.append('bad at 3^j0 outside F0 is not the 112 with three equal sums')
        ex = r['II'] & ~F0 & ~at3
        extra = int(ex.sum())
        if extra > 2:
            fails.append('MORE THAN 2 extra signings in II: %d' % extra)
        # III piece: pairs opposite, class of eight bad outside its F0
        bad3 = r['III'] & ~F0
        if bad3.any():
            if not ((sp[bad3] == 0).all() and (sq[bad3] == 0).all() and (s8[bad3] != 0).all()):
                fails.append('III: pairs not opposite')
    return fails, dict(tot=tot, ii=ii, iii=iii, np=npr, extra=extra, sizes=sizes)
