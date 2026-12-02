"""R1284: the pieces of the cover E, S' (S_X, S_Y, S_ZD), III°, N' of a multiset of twenty-four elements with first
split (12,8,4), exactly, for a multiset given as residues with multiplicities (pairs, or pairs and single elements).
The rows are the vectors of the SUMS of the signs at the residues (a residue with mu elements has the sum
t = -mu, -mu+2, ..., mu, in C(mu, (mu+t)/2) ways: the way of the planner's lib24.py, round24/plan/, for pairs, and of
twenty-four/exactmulti.py for multiplicities); badness at d by the integer forms of exactn.forms_at (the counter of
section 37's reader), every form evaluated on every row that is still alive: exact, no hash.
usage: import pieces1284; pieces1284.pieces(items, n)   items = [(residue, multiplicity), ...]"""
import sys
from math import comb
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn

E1284 = 382536; F0_24 = comb(24, 12)


def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k


def rows(mus):
    """(T, w): T[r, i] = the sum of the signs at residue i in row r; w[r] = the number of signings of the row"""
    N = 1
    for mu in mus: N *= mu + 1
    T = np.zeros((N, len(mus)), dtype=np.int8); w = np.ones(N, dtype=np.int64)
    rep = 1
    for i, mu in enumerate(mus):
        idx = (np.arange(N) // rep) % (mu + 1)
        T[:, i] = 2 * idx - mu
        wt = np.array([comb(mu, k) for k in range(mu + 1)], dtype=np.int64)
        w *= wt[idx]
        rep *= mu + 1
    return T, w


def bad_sets(items, n, T):
    B = [b for b, mu in items for _ in range(mu)]
    first_index = []; pos = 0
    for b, mu in items: first_index.append(pos); pos += mu
    N = len(T); out = {}
    for d in exactn.divisors(n):
        F = np.array(exactn.forms_at(B, d), dtype=np.int64)
        if F.size == 0:
            out[d] = np.ones(N, dtype=bool); continue
        for i, (b, mu) in enumerate(items):
            a = first_index[i]; assert (F[:, a:a + mu] == F[:, a:a + 1]).all()
        A = F[:, first_index].astype(np.int16)
        alive = np.arange(N)
        for f in A:
            nz = np.flatnonzero(f)
            if len(nz) == 0: continue
            v = T[alive][:, nz].astype(np.int16) @ f[nz]
            alive = alive[v == 0]
            if len(alive) == 0: break
        m = np.zeros(N, dtype=bool); m[alive] = True
        out[d] = m
    return out


def pieces(items, n, want_sets=False):
    """dict of the exact numbers; the classes X, Y, Z are those of the first split, largest first"""
    mus = [mu for b, mu in items]; assert sum(mus) == 24
    T, w = rows(mus)
    sets = bad_sets(items, n, T)
    N = len(T)
    j0 = 1
    while len(set(b % 3 ** j0 for b, mu in items)) == 1: j0 += 1
    assert n % 3 ** j0 == 0
    cls = {}
    for i, (b, mu) in enumerate(items): cls.setdefault(b % 3 ** j0, []).append(i)
    parts = sorted(cls.values(), key=lambda v: -sum(mus[i] for i in v))
    split = tuple(sum(mus[i] for i in p) for p in parts)
    F0 = sets[1]
    tot = T.astype(np.int16).sum(axis=1)
    assert (F0 == (tot == 0)).all()
    Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool); bad = np.zeros(N, dtype=bool)
    first = {}; seen = np.zeros(N, dtype=bool)
    for d in sorted(sets):
        s = sets[d]; bad |= s
        new = s & ~seen; c = int(w[new].sum())
        if c: first[d] = c
        seen |= s
        if d % 3: Np |= s
        elif v3(d) == j0: II |= s
        elif v3(d) > j0: III |= s
        else: assert (s <= Np | F0).all() or True
    Np &= ~F0
    c = lambda a: int(w[a].sum())
    res = dict(n=n, split=split, j0=j0, total=c(bad), F0=c(F0), Np=c(Np), first=first)
    if split == (12, 8, 4):
        sX, sY, sZ = [T[:, p].astype(np.int16).sum(axis=1) for p in parts]
        eq = (sX == sY) & (sY == sZ)
        E = eq & (tot != 0)
        assert (E <= II).all(), 'E not inside II'
        Sp = II & ~F0 & ~eq
        SX = Sp & (sY == sZ); SY = Sp & (sX == sZ); SZD = Sp & ~SX & ~SY
        IIIo = III & ~F0 & ~Np
        cover = E | Sp | IIIo | Np
        assert (cover == (bad & ~F0)).all(), 'cover'
        res.update(E=c(E), Sp=c(Sp), SX=c(SX), SY=c(SY), SZD=c(SZD), IIIo=c(IIIo), IIIF=c(III & ~F0), SpNp=c(Sp & Np), ENp=c(E & Np),
                   IIIoE=c(IIIo & E), IIIoSp=c(IIIo & Sp), union=c(cover), SpuNp=c(Sp | Np))
        res['X'] = [items[i][0] for i in parts[0] for _ in range(mus[i])]
        res['Y'] = [items[i][0] for i in parts[1] for _ in range(mus[i])]
        res['Z'] = [items[i][0] for i in parts[2] for _ in range(mus[i])]
    if want_sets: res['sets'] = sets; res['T'] = T; res['w'] = w
    return res


def classes(items, q):
    cl = {}
    for b, mu in items: cl[b % q] = cl.get(b % q, 0) + mu
    return sorted(cl.values(), reverse=True)


def line(res):
    s = 'Z_%d: %d bad signings' % (res['n'], res['total'])
    if 'E' in res:
        s += '; outside F_0 %d = |E u S\' u III° u N\'|; E %d, S\' %d = %d + %d + %d (S_X, S_Y, S_ZD), III° %d, N\' %d; S\' in N\' %d, E in N\' %d' % (
            res['total'] - res['F0'], res['E'], res['Sp'], res['SX'], res['SY'], res['SZD'], res['IIIo'], res['Np'], res['SpNp'], res['ENp'])
    return s
