"""R866: test of Fact X14 and of what Lemma S866 takes from T14 (Lemma N14 with Remark N14') on multisets of fourteen
elements built by their structures of 7 and of 5; exact counts over all signings at the divisors prime to 3.
Asserted for every multiset A: |N'(A)| <= 34; if N_5(A) is empty, |N'(A)| <= 22; if N_5(A) is not empty, N'(A) lies in
N_5(A) and the two constant signings; if |N_5(A)| > 20, A is one full group (4,4,2,2,2) or (6,2,2,2,2) at its first live
level of 5; and Fact X14: if A has no live level of 5, or no class of A modulo 5^(i_1) has six elements or more, then
N'(A) lies in N_5(A) and the two constant signings.   usage: test_x14.py SEED SECONDS"""
import sys, time, random
import numpy as np
from collections import Counter
import lib20, fast20
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
def v5part(m):
    k = 0
    while m % 5 == 0: m //= 5; k += 1
    return k
def first_live5(A, m):
    for i in range(1, v5part(m) + 1):
        g = {}
        for b in A: g.setdefault(b % 5 ** (i - 1), Counter())[b % 5 ** i] += 1
        if any(len(c) == 5 for c in g.values()): return i, g
    return None, None
S7 = [((1,) * 7, 7), ((3,) + (1,) * 6, 5), ((4,) + (1,) * 6, 4), ((6,) + (1,) * 6, 2), ((8,) + (1,) * 6, 0), ((4, 3) + (1,) * 5, 2), ((6, 3) + (1,) * 5, 0),
      ((5, 4) + (1,) * 5, 0), ((4, 3, 3) + (1,) * 4, 0), ((2,) * 7, 0), ((4, 4, 2, 2, 2), 0), ((6, 2, 2, 2, 2), 0), ((5,) + (1,) * 6, 3), ((4, 2, 2, 2, 2, 1, 1), 0)]
def gen(m):
    m5 = 5 ** v5part(m); rest = m // m5; has7 = rest % 7 == 0
    sizes, R = rng.choice(S7); cls7 = []
    for t, r in enumerate(sizes): cls7 += [t % 7] * r
    out7 = [7 + rng.randrange(3) for _ in range(R)]          # outside elements: another class modulo 7 at the level below (if 49 | m) or a class of the group
    c0 = rng.randrange(5); mode = rng.random(); A = []
    lab = cls7 + out7
    for idx, t in enumerate(lab):
        single = t < 7 and sizes[t] == 1 if t < len(sizes) else False
        if mode < 0.5: x5 = c0 if (single or rng.random() < 0.35) else rng.randrange(5)
        elif mode < 0.8: x5 = c0 if single and rng.random() < 0.8 else rng.randrange(5)
        else: x5 = rng.randrange(5)
        if m5 > 5: x5 += 5 * rng.choice([0, 0, 1, rng.randrange(m5 // 5)])
        if has7: x7 = (t % 7) if t < 7 else rng.randrange(7)
        else: x7 = 0
        xr = x7 * (rest // 7) + 7 * rng.randrange(max(1, rest // 7)) if has7 else rng.randrange(rest)
        b = 0
        for ai, mi in ((x5, m5), (xr % rest, rest)):
            if mi > 1: M = m // mi; b += ai * M * pow(M, -1, mi)
        A.append(b % m)
    return A
mx16 = {}; mxw = {}; st = Counter(); t0 = time.time(); hist = Counter(); nA = 0; sg = fast20.signsf(14); const = np.abs(sg.sum(axis=1)) == 14; ex = {}
while time.time() - t0 < secs:
    m = rng.choice([35, 35, 35, 175, 385, 245, 55, 5, 25])
    A = gen(m); assert len(A) == 14; nA += 1
    if rng.random() < 0.12:          # a large multiset with a structure of 7 that makes the constant signings bad
        m = rng.choice([35, 35, 175, 245, 385]); pi = rng.choice([[4, 4, 2, 2, 2], [6, 2, 2, 2, 2]]); c5 = []
        for t, r in enumerate(pi): c5 += [t] * r
        rng.shuffle(c5); k7 = rng.choice(['pairs', 'pairs', 'rand', 'one']); r7 = [q // 2 for q in range(14)] if k7 == 'pairs' else ([rng.randrange(7) for _ in range(14)] if k7 == 'rand' else [0] * 14)
        rng.shuffle(r7); A = []
        for q in range(14):
            mods = [(c5[q], 5), (r7[q], 7)]; rest = m // 35
            if rest > 1: mods.append((rng.choice([0, 0, rng.randrange(rest)]) , rest)) if rest in (11,) else None
            if rest == 5: mods[0] = (c5[q] + 5 * rng.choice([0, 0, 1, 2]), 25)
            if rest == 7: mods[1] = (r7[q] + 7 * rng.choice([0, 0, 1]), 49)
            b = 0
            for ai, mi in mods: M = m // mi; b += ai * M * pow(M, -1, mi)
            A.append(b % m)
    bs = fast20.bad_sets(A, m); F0 = bs[1]; N = np.zeros(len(F0), dtype=bool)
    for d, s in bs.items(): N |= s
    N &= ~F0; i1, g = first_live5(A, m)
    N5 = (bs[5 ** i1] & ~F0) if i1 else np.zeros(len(F0), dtype=bool)
    nn, n5 = 2 * int(N.sum()), 2 * int(N5.sum()); rest = N & ~N5 & ~const; nr = 2 * int(rest.sum())
    assert nn <= 34
    if n5 == 0:
        assert nn <= 22, ('Remark N14\' fails', A, m); hist[nn] += 1
        if nn >= 20 and nn not in ex: ex[nn] = (m, sorted(A))
    else:
        assert nr == 0, ('N_5 not empty and a signing outside N_5 and the constants', A, m); st['N_5 not empty'] += 1
        R = sg[N]; R = np.concatenate([R, -R])
        subsets = [rng.sample(range(14), 8) for _ in range(12)]
        byc = {}
        for q, b in enumerate(A): byc.setdefault(b % 5 ** i1, []).append(q)
        small = [q for c in sorted(byc.values(), key=len) for q in c]; subsets += [small[:8], small[-8:]]
        for X in subsets:
            u, cnt = np.unique(R[:, X], axis=0, return_counts=True); mult = int(cnt.max())
            assert mult <= 16, ('more than 16 signings of N\' with one part on eight elements', A, m, X)
            st['the count 16: subsets of eight tried'] += 1; mx16[n5] = max(mx16.get(n5, 0), mult)
            if n5 == 30:      # the second referee's E1: the counts by a part, by the number w of elements of the six others in the class of six
                c6 = max(byc.values(), key=len); Yi = [q for q in range(14) if q not in X]; w = len(set(Yi) & set(c6))
                multY = int(np.unique(R[:, Yi], axis=0, return_counts=True)[1].max()); MW = [1, 1, 2, 3, 6, 10, 15]
                assert mult <= MW[w] + 1 and multY <= (MW[6 - w] + 1 if w <= 5 else 1), ('the count by a part fails', A, m, X)
                st['the counts by a part for (6,2,2,2,2) (asserted)'] += 1; mxw[w] = (max(mxw.get(w, (0, 0))[0], mult), max(mxw.get(w, (0, 0))[1], multY))
    if n5 > 20:
        assert len(g) == 1 and sorted(list(g.values())[0].values()) in ([2, 2, 2, 4, 4], [2, 2, 2, 2, 6]), ('more than 20 without one group', A, m); st['|N_5| > 20'] += 1
        for d, sd in bs.items():      # the second referee's Claims K and K' for a large A
            if d == 1: continue
            if d % 5 ** i1 == 0: assert not np.any(sd & const), ('Claim K fails', A, m, d)
            else: assert not np.any(sd & N & ~const), ('Claim K\' fails', A, m, d)
        st['large: Claims K and K\' (asserted)'] += 1; st['large with a constant signing in N\''] += bool(np.any(N & const))
    big = i1 is not None and max(max(c.values()) for c in g.values()) >= 6
    if not big:
        assert nr == 0, ('Fact X14 fails', A, m); st['no live level of 5 or no class of six: N\' inside N_5 and the constants (asserted)'] += 1
    else:
        st['a class of six or more'] += 1; st['a class of six or more and a signing outside N_5 and the constants'] += nr > 0
print('seed %d, %.0f seconds: multisets of fourteen %d; every assertion held' % (seed, time.time() - t0, nA))
for k, v in sorted(st.items()): print('   count  %s: %d' % (k, v))
print('   the count 16: |N_5|: largest number of signings of N\' with one part on eight elements:', sorted(mx16.items()))
print('   the counts by a part for (6,2,2,2,2): w: (largest with one part on the eight, largest with one part on the six):', sorted(mxw.items()))
print('   |N\'| when N_5 is empty, value: number of multisets:', sorted(hist.items()))
for k, v in sorted(ex.items()): print('   a multiset with N_5 empty and |N\'| = %d: Z_%d %s' % (k, v[0], v[1]))
