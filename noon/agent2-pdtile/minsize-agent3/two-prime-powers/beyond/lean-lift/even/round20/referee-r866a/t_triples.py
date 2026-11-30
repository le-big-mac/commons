# t_triples.py SEED SECONDS -- Lemma III866 on triples of classes (eight, six, six) on one modulus:
# the exact number of triples of bad signings that are bad at one common divisor and not all three of sum 0 (all 256*64*64
# triples, every divisor) <= F' (the formula with the exact o_t(v), z_t(v)) <= F (the text's, with zeta_t) <= 4544.
import sys, time
from itertools import product
import numpy as np
import exact3 as ex, chk, gen, built

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
t0 = time.time()
ZT, OB, ZB = (70, 20, 20), (8, 2, 2), (24, 8, 8)


def G(levels):
    tot = 0
    for v in sorted(set(levels)):
        a = 1
        b = 1
        for t in range(3):
            ze = ZT[t] if v < levels[t] else ZB[t]
            a *= (OB[t] if v == levels[t] else 0) + ze
            b *= ze
        tot += a - b
    return tot


def ranks(lv):
    s = sorted(set(lv))
    return tuple(s.index(x) for x in lv)


def exact_triples(As):
    groups = []
    for a in As:
        g = {}
        for mk, sm in zip(a['masks'].tolist(), a['sums'].tolist()):
            if mk:
                e = g.setdefault(mk, [0, 0])
                e[0 if sm else 1] += 1
        groups.append(g)
    tot = 0
    for (m0, c0), (m1, c1), (m2, c2) in product(*[g.items() for g in groups]):
        if m0 & m1 & m2:
            tot += (c0[0] + c0[1]) * (c1[0] + c1[1]) * (c2[0] + c2[1]) - c0[1] * c1[1] * c2[1]
    return tot


def formula(As, kmax):
    """returns (F', F, ok): F' with the exact z_t(v), F with the text's zeta_t(v); ok = every O has one level and z_t <= zeta_t."""
    o, z, zeta = [], [], []
    ok = True
    for t, a in enumerate(As):
        levs = list(a['lev'].values())
        if None in levs:
            return None, None, False
        m = min(levs) if levs else kmax + 1
        o.append([sum(1 for l in levs if l == v) for v in range(kmax + 1)])
        z.append(a['z'])
        zeta.append([ZT[t] if v < m else ZB[t] for v in range(kmax + 1)])
        if len(levs) > OB[t] or any(a['z'][v] > zeta[t][v] for v in range(kmax + 1)):
            ok = False
    F1 = sum((o[0][v] + z[0][v]) * (o[1][v] + z[1][v]) * (o[2][v] + z[2][v]) - z[0][v] * z[1][v] * z[2][v] for v in range(kmax + 1))
    F = sum((o[0][v] + zeta[0][v]) * (o[1][v] + zeta[1][v]) * (o[2][v] + zeta[2][v]) - zeta[0][v] * zeta[1][v] * zeta[2][v] for v in range(kmax + 1))
    return F1, F, ok


FAIL = []
best = {}          # weak order -> largest exact count met
bestall = 0
ntr = 0
nallO = 0
gap = 0            # F - exact, largest
tight = 0          # triples with exact == F
hi = 0             # triples at 4000 or more


def one(Ks, n, tag):
    global bestall, ntr, nallO, gap, tight, hi
    As = [chk.analyse(K, n) for K in Ks]
    kmax = ex.v3(n)
    ex_ct = exact_triples(As)
    F1, F, ok = formula(As, kmax)
    ntr += 1
    if not ok or not (ex_ct <= F1 <= F <= 4544):
        FAIL.append((tag, Ks, n, ex_ct, F1, F, ok))
        if len(FAIL) <= 10:
            print("FAIL", tag, Ks, n, ex_ct, F1, F, ok, flush=True)
        return ex_ct
    bestall = max(bestall, ex_ct)
    hi += ex_ct >= 4000
    tight += ex_ct == F
    gap = max(gap, F - ex_ct)
    if all(a['O'] for a in As):
        nallO += 1
        w = ranks(tuple(min(a['lev'].values()) for a in As))
        if ex_ct > best.get(w, (-1,))[0]:
            best[w] = (ex_ct, n, [list(K) for K in Ks])
    return ex_ct


# (a) built extreme shapes, every triple of levels 1..k: C = (4,2,2) of equal elements, K_i = three pairs
nbuilt = 0
for k, q in ((3, 1), (3, 5), (4, 1), (3, 7), (4, 5)):
    P = 3 ** k
    for aC, a1, a2 in product(range(1, k + 1), repeat=3):
        C = [3 ** (aC - 1) * x for x in (0, 0, 0, 0, 1, 1, 2, 2)]
        K1 = [3 ** (a1 - 1) * x for x in (0, 0, 1, 1, 2, 2)]
        K2 = [3 ** (a2 - 1) * x for x in (0, 0, 1, 1, 2, 2)]
        r = int(rng.integers(q))
        Ks = [[gen.crt(t, r, P, q) for t in K] for K in (C, K1, K2)]
        ct = one(Ks, P * q, 'built')
        nbuilt += 1
        w = ranks((aC, a1, a2))
        if ct != G(w):
            FAIL.append(('built: exact != G', Ks, P * q, ct, G(w)))
print("built extreme triples:", nbuilt, " failures so far:", len(FAIL), flush=True)
allG = {w: G(w) for w in set(ranks(l) for l in product(range(3), repeat=3))}
print("every one of the 13 values G met exactly by a built triple:", all(best.get(w, (0,))[0] == g for w, g in allG.items()))

# (b) random and built classes on a common modulus
S8 = [(4, 2, 2), (6, 2), (5, 3), (6, 1, 1), (4, 3, 1), (3, 3, 2), None]
S6 = [(2, 2, 2), (3, 3), (4, 1, 1), (2, 2, 2), None]
while time.time() - t0 < secs:
    k = int(rng.integers(2, 6))
    q = [1, 5, 7, 35][int(rng.integers(4))]
    if k == 5 and q == 35 and rng.random() < 0.8:
        q = 5
    P = 3 ** k
    Ks = []
    for m, SL in ((8, S8), (6, S6), (6, S6)):
        if q % 5 == 0 and rng.random() < 0.3:
            sh = [1, 2, 3, 5, 6][int(rng.integers(5))] if m == 8 else 0
            K, n_, m_, name = built.built(rng, k=k, q=q, shape=sh)
            assert n_ == P * q and m_ == m
        else:
            j = int(rng.integers(1, k + 1))
            T3 = gen.class3(m, SL[int(rng.integers(len(SL)))], j, k, rng)
            K = gen.build(T3, P, q, rng)
        Ks.append(K)
    one(Ks, P * q, 'random')

print("seed", seed, "seconds %.0f" % (time.time() - t0))
print("triples in all:", ntr, " with all three O nonempty:", nallO, " at 4000 or more:", hi, " with exact = F:", tight, " largest F - exact:", gap)
print("largest exact count met:", bestall)
print("by the weak order of the least levels (ranks of C, K_1, K_2): largest exact count met / G")
for w in sorted(allG, key=lambda w: -allG[w]):
    print("   ", w, best.get(w, ('-',))[0], "/", allG[w])
print("FAILURES:", len(FAIL))
for f in FAIL[:20]:
    print("   ", f)
