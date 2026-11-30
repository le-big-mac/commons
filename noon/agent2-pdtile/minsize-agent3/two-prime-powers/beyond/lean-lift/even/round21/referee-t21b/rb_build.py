# Builders and the formula of Proposition M2 (c), (d) read from a multiset (referee's own).
import random
from math import comb, prod
from itertools import product, combinations
import numpy as np
import rb_cnt as C

M = 21
SMALL = (3, 5, 7)
BIG = (11, 13, 17, 19)


def crt(resid, mods):
    n = prod(mods)
    out = [0] * M
    for r, mo in zip(resid, mods):
        c = n // mo
        inv = pow(c, -1, mo)
        for i in range(M):
            out[i] = (out[i] + r[i] * c * inv) % n
    return out, n


def level1(blocks, p, rng):
    """residues modulo p: one class for each block"""
    assert len(blocks) <= p and sorted(i for b in blocks for i in b) == list(range(M))
    labels = rng.sample(range(p), len(blocks))
    r = [None] * M
    for lab, bl in zip(labels, blocks):
        for i in bl:
            r[i] = lab
    return r


def single_blocks(S):
    S = sorted(S)
    return [[i for i in range(M) if i not in S]] + [[s] for s in S]


def nsum(f, s):
    if abs(s) > f or (f + s) % 2:
        return 0
    return comb(f, (f + s) // 2)


def zq_formula(B, n, q, S):
    """|Z_q| by Proposition M2 (c), (d), read from the multiset; S[p] = S_p (frozensets); also the list of admissible pairs"""
    st = C.q_structure(B, q, n)
    if st is None:
        return 0, [], None
    a, singles, T, U = st
    pieces = [('T', t) for t in T] + [('U', u) for u in U]

    def where(p):
        for c in pieces:
            if S[p] <= c[1]:
                return c
        return None

    tot = 0
    adm = []
    for P in [()] + list(combinations(SMALL, 2)):
        if len(P) == 2:
            if S[P[0]] & S[P[1]] or where(P[0]) is None or where(P[1]) is None:
                continue
            adm.append(P)
        for v in (1, -1):
            for e in product((1, -1), repeat=len(P)):
                pr = 1
                for c in pieces:
                    free = len(c[1])
                    s = v if c[0] == 'T' else 0
                    for p, ep in zip(P, e):
                        if where(p) == c:
                            free -= p - 1
                            s += ep
                    pr *= nsum(free, s)
                tot += pr
    return tot, adm, (a, len(singles), sorted((len(t) for t in T), reverse=True), sorted((len(u) for u in U), reverse=True))


def analyse(B, n):
    """exact count with W and Z_q from the divisors, against M1's number and the formula of M2 (c), (d).
    Returns a dict; asserts nothing itself."""
    cnt, least, masks = C.count(B, n, want_masks=True)
    pf = C.factor(n)
    live = {p: set(C.live_levels(B, p, n)) for p in pf}
    half = 1 << (M - 1)
    W = np.zeros(half, dtype=bool)
    Z = {q: np.zeros(half, dtype=bool) for q in BIG}
    other = np.zeros(half, dtype=bool)
    for d, mk in masks.items():
        f = C.factor(d)
        if not f:
            other |= mk
            continue
        big = max(f)
        if big <= 7:
            W |= mk
        elif all(a in live[p] for p, a in f.items()):
            Z[big] |= mk
        else:
            other |= mk
    S = {}
    setting = True
    for p in SMALL:
        ss = C.single_structure(B, p, n)
        if ss is None:
            setting = False
        else:
            S[p] = ss[1]
    out = dict(count=cnt, least=least, W=2 * int(W.sum()), Z={q: 2 * int(Z[q].sum()) for q in BIG}, setting=setting, S=S)
    union = W.copy()
    for q in BIG:
        union |= Z[q]
    out['union'] = 2 * int(union.sum())
    out['other_outside_union'] = 2 * int((other & ~union).sum())
    if setting:
        out['disjoint'] = not (S[3] & S[5] or S[3] & S[7] or S[5] & S[7])
        out['formula'] = {}
        out['adm'] = {}
        out['struct'] = {}
        for q in BIG:
            out['formula'][q], out['adm'][q], out['struct'][q] = zq_formula(B, n, q, S)
    out['masks'] = (W, Z)
    return out


def theorem2_data(B, n, S):
    """conditions (iv) to (viii) read from the multiset, and j, h; None if some condition (v)-(viii) fails"""
    if S[3] & S[5] or S[3] & S[7] or S[5] & S[7]:
        return None
    T = {}
    for q, size in ((11, 11), (13, 9), (17, 5), (19, 3)):
        st = C.q_structure(B, q, n)
        if st is None:
            return None
        a, singles, Tp, U = st
        if U or len(Tp) != 1 or len(Tp[0]) != size or len(singles) != q - 1:
            return None
        T[q] = Tp[0]
    S35 = S[3] | S[5]
    if not (S35 <= T[11] and S35 <= T[13]):
        return None
    Y = T[11] - S35
    Zs = T[13] - S35
    return len(Zs & T[11]), len(T[19] & Y)
