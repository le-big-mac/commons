# Twenty-two elements with first split (18,2,2): the sets T, S', S, W, N'(B), X_W, Z(C) from their definitions,
# held against Proposition 1 and Lemma W22 of the text.  usage: t22frame.py SEED SECONDS FAMILY
import sys, time, random
import numpy as np
import reflib as L
import refgen as G

seed, budget, fam = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(seed)
t0 = time.time()
REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
M18 = (1 << 18) - 1
M20 = (1 << 20) - 1

def embed(Cp, depth, m, dig):
    """Cp on Z_(3^(depth-1) m)  ->  elements of Z_(3^depth m) with 3-part dig + 3*(c mod 3^(depth-1)), same part mod m"""
    out = []
    for c in Cp:
        r3 = dig + 3 * (c % 3 ** (depth - 1))
        out.append(G.crt(r3, 3 ** depth, c % m, m) if m > 1 else r3)
    return out

def pair(depth, m, dig, rng, kind):
    r3 = dig + 3 * rng.randrange(3 ** (depth - 1))
    rm = rng.randrange(m)
    a = G.crt(r3, 3 ** depth, rm, m) if m > 1 else r3
    if kind == 'eq':
        return [a, a]
    if kind == 'm':      # same modulo the power of 3, another residue modulo one prime of m
        ps = G.primeparts(m)
        p, q = rng.choice(ps)
        rm2 = (rm + (m // q) * rng.randrange(1, q)) % m
        return [a, G.crt(r3, 3 ** depth, rm2, m)]
    if kind == '3':      # same modulo m, another residue modulo a higher power of 3
        r32 = dig + 3 * rng.randrange(3 ** (depth - 1))
        return [a, G.crt(r32, 3 ** depth, rm, m) if m > 1 else r32]
    r32 = dig + 3 * rng.randrange(3 ** (depth - 1))
    rm2 = rng.randrange(m)
    return [a, G.crt(r32, 3 ** depth, rm2, m) if m > 1 else r32]

def make():
    if fam == 'rec':
        # the record's class of eighteen, the two pairs moved
        n = 93555
        B = sorted(REC + REC)
        j0, cls = L.split3(B)
        C = [B[i] for i in cls[0]]
        dP = B[cls[1][0]] % 3
        dP2 = B[cls[2][0]] % 3
        k = rng.random()
        if k < 0.15:
            P = [B[i] for i in cls[1]]
            P2 = [B[i] for i in cls[2]]
        else:
            kind = rng.choice(['eq', 'eq', 'm', '3', 'x'])
            P = pair(5, 385, dP, rng, kind)
            P2 = pair(5, 385, dP2, rng, rng.choice(['eq', kind]))
            if rng.random() < 0.5:
                # keep the record's residues modulo 5 and 7 of the pairs (a class of four there), change the rest
                P0 = [B[i] for i in cls[1]]
                Q0 = [B[i] for i in cls[2]]
                P = [G.crt(G.crt(x % 243, 243, P0[0] % 35, 35), 8505, x % 11, 11) for x in P]
                P2 = [G.crt(G.crt(x % 243, 243, Q0[0] % 35, 35), 8505, x % 11, 11) for x in P2]
        return n, C + P + P2, 'rec'
    if fam == 'c8464':
        # the class of eighteen with |Z(C)| = 8464 that my search met (3-split (6,6,6), Z_2835), one level up,
        # with two pairs of equal elements on a grid of residues modulo 35
        Cp = [579, 579, 829, 829, 864, 864, 1297, 1297, 1298, 1298, 1797, 1797, 1811, 1811, 1954, 1954, 2810, 2810]
        C = embed(Cp, 5, 35, 0)
        P = pair(5, 35, 1, rng, 'eq')
        P2 = pair(5, 35, 2, rng, 'eq')
        if rng.random() < 0.6:
            # both pairs in one class modulo 5 and modulo 7 (as in the record)
            P2 = [G.crt(x % 243, 243, P[0] % 35, 35) for x in P2]
        return 8505, C + P + P2, 'c8464'
    # built classes of eighteen
    depth, m = rng.choice([(5, 35), (5, 35), (4, 35), (4, 385), (4, 175), (4, 245), (5, 5), (5, 7), (3, 385), (4, 55)])
    split = rng.choice([(6, 6, 6), (6, 6, 6), (14, 2, 2), (10, 4, 4), (8, 6, 4), (10, 6, 2), (12, 4, 2), (8, 8, 2), (15, 3),
                        (12, 6), (16, 2), (18,), (9, 9), (13, 5), (7, 6, 5)])
    ps = rng.choice([0.0, 0.0, 0.1, 0.3])
    if len(split) == 1:
        gm = [G.mults(18, rng, ps)]
        Cp = G.build(gm, depth - 1, m, rng, j0=1, pskip=0.3)
    else:
        gm = [G.mults(s, rng, ps) for s in split]
        j1 = rng.choice([1, 1, 2]) if depth >= 4 else 1
        shapes = ['d'] * len(split) if rng.random() < 0.5 else None
        Cp = G.build(gm, depth - 1, m, rng, j0=j1, shapes=shapes, pskip=0.3)
    digs = rng.sample([0, 1, 2], 3)
    C = embed(Cp, depth, m, digs[0])
    kind = rng.choice(['eq', 'eq', 'eq', 'm', '3', 'x'])
    P = pair(depth, m, digs[1], rng, kind)
    P2 = pair(depth, m, digs[2], rng, rng.choice(['eq', kind]))
    if rng.random() < 0.5 and m > 1:
        # put the pairs on residues modulo m of elements of C (so that they join classes there)
        for X in (P, P2):
            for k in range(2):
                c = rng.choice(C)
                X[k] = G.crt(X[k] % 3 ** depth, 3 ** depth, c % m, m)
            if rng.random() < 0.6:
                X[1] = G.crt(X[1] % 3 ** depth, 3 ** depth, X[0] % m, m)
    return 3 ** depth * m, C + P + P2, str(split)

nms = 0
best = 0
mets = dict(W4X=0, XZ=0, Wpos=0, Spos=0)
while time.time() - t0 < budget:
    n, B, tag = make()
    m = 22
    j0, cls = L.split3(B)
    assert [len(c) for c in cls] == [18, 2, 2] and cls[0] == list(range(18)), (B, cls)
    if set(cls[1]) != {18, 19}:
        B = B[:18] + B[20:] + B[18:20]
        j0, cls = L.split3(B)
    assert cls[1] == [18, 19] and cls[2] == [20, 21]
    C, P, P2 = B[:18], B[18:20], B[20:]
    tab = L.bad_table(B, n)
    F0 = tab[1]
    bad = np.zeros(1 << m, dtype=bool)
    N = np.zeros(1 << m, dtype=bool)
    II = np.zeros(1 << m, dtype=bool)
    III = np.zeros(1 << m, dtype=bool)
    for d, a in tab.items():
        bad |= a
        j = L.v3(d)
        if j == 0:
            N |= a
        elif j == j0:
            II |= a
        elif j > j0:
            III |= a
    Np = N & ~F0
    sC = L.sigma(m, range(18))
    sP = L.sigma(m, [18, 19])
    sQ = L.sigma(m, [20, 21])
    eq = (sC == sP) & (sP == sQ)
    T = II & ~F0 & eq
    Sp = II & ~F0 & ~eq
    S = Sp & ~Np
    W = III & ~F0 & ~Np
    out0 = bad & ~F0
    n_out0 = int(out0.sum())
    # Proposition 1
    assert not np.any(out0 & ~(T | S | W | Np)), ("cover", n, B)
    assert int(T.sum()) == 87516, ("T", n, B, int(T.sum()))
    # all signings with three equal sums 2 or -2 are in T (so T is that set)
    assert int((eq & ~F0).sum()) == 87516
    assert not np.any(Sp & (sP != sQ)), ("tau", n, B)
    # eta, eta'
    A = C + P
    A2 = C + P2
    tabA = L.bad_table(A, n)
    tabA2 = L.bad_table(A2, n)
    x = np.arange(1 << m, dtype=np.int64)
    eta = (x & M20) ^ (3 << 18)
    eta2 = (x & M18) | ((((x >> 20) & 3) ^ 3) << 18)
    NA = np.zeros(1 << 20, dtype=bool)
    NA2 = np.zeros(1 << 20, dtype=bool)
    for d in tabA:
        if d % 3:
            NA |= tabA[d]
            NA2 |= tabA2[d]
    NpA = NA & ~tabA[1]
    NpA2 = NA2 & ~tabA2[1]
    si = np.flatnonzero(Sp)
    assert NpA[eta[si]].all() and NpA2[eta2[si]].all(), ("eta in N'", n, B)
    for d in tab:
        if L.v3(d) == j0:
            e = d // 3 ** j0
            ii = np.flatnonzero(Sp & tab[d])
            assert tabA[e][eta[ii]].all() and tabA2[e][eta2[ii]].all(), ("eta bad at e", n, B, e)
    # Lemma W22
    wi = np.flatnonzero(W)
    cw = np.unique(wi & M18)
    XW = len(cw)
    nW = len(wi)
    assert nW <= 4 * XW, ("W<=4X", n, B)
    pc = L.pieces(C, n)
    Z = pc['Z']
    nZ = int(Z.sum())
    assert Z[cw].all(), ("W restricted not in Z(C)", n, B)
    assert XW <= nZ
    # (star) literally: for every eps in W and every d = 3^j e (j > j0) at which eps is bad: eps|C bad at d, at no g | e;
    # the two pairs have opposite signs
    assert not np.any(W & ((sP != 0) | (sQ != 0))), ("pairs opposite", n, B)
    tabC = pc['tab']
    es = [d for d in tab if d % 3]
    for d in tab:
        j = L.v3(d)
        if j > j0:
            e = d // 3 ** j
            ii = np.flatnonzero(W & tab[d])
            if len(ii):
                c = ii & M18
                assert tabC[d][c].all(), ("star: bad at d", n, B, d)
                for g in es:
                    if e % g == 0:
                        assert not tabC[g][c].any(), ("star: not at g", n, B, d, g)
    # the referee's (E): pairs of equal elements: the signings counted in X_W are exactly Bad(C) \ (F_0(C) u N'(C))
    badC = np.zeros(1 << 18, dtype=bool)
    for d, a in tabC.items():
        badC |= a
    core = badC & ~pc['F0'] & ~pc['N']
    assert not np.any(core & ~Z)
    if P[0] == P[1] and P2[0] == P2[1]:
        assert XW == int(core.sum()) and core[cw].all(), ("equal pairs", n, B)
        mets['eqpairs'] = mets.get('eqpairs', 0) + 1
    mets['ZinN'] = mets.get('ZinN', 0) + bool(np.any(Z & pc['N']))
    nS = int(S.sum()); nSp = int(Sp.sum()); nNp = int(Np.sum())
    assert n_out0 <= 87516 + 4 * nZ + nS + nNp
    csplit = tuple(len(c) for c in pc['cls'])
    nms += 1
    best = max(best, n_out0)
    mets['W4X'] += (nW == 4 * XW and nW > 0)
    mets['XZ'] += (XW == nZ and nZ > 0)
    mets['Wpos'] += nW > 0
    mets['Spos'] += nS > 0
    flag = ''
    if n_out0 > 131498:
        flag = ' RECORD BEATEN'
    print("n=%d j0=%d C-split=%s out0=%d T=87516 S'=%d S=%d W=%d N'=%d XW=%d Z(C)=%d%s  B=%s" % (
        n, j0, csplit, n_out0, nSp, nS, nW, nNp, XW, nZ, flag, B if (flag or n_out0 >= 131000) else ''), flush=True)
print("done: %d multisets, family %s, seed %d, largest out0 %d; no assertion failed; with W nonempty %d, |W| = 4 X_W in %d, X_W = |Z(C)| > 0 in %d, S nonempty %d; pairs of equal elements (X_W = |Bad(C) - F_0(C) - N'(C)| asserted) %d; Z(C) meets N'(C) in %d; seconds %.0f" % (
    nms, fam, seed, best, mets['Wpos'], mets['W4X'], mets['XZ'], mets['Spos'], mets.get('eqpairs', 0), mets.get('ZinN', 0), time.time() - t0))
