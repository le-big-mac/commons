# Fourteen elements on moduli prime to 3: what Lemma S1084+ takes from T14's Lemma N14 and Remark N14', and the
# weight Wt(A) = sum over eta' in N'(A) of C(8, (8 + tau)/2), tau = - sum of eta' on the marked set of four,
# for EVERY marked set of four, from the definition.
# usage: t14.py SEED SECONDS
import sys, time, random, itertools
import numpy as np
from math import comb
import rf_lib as L
import rf_gen as G

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
m = 14
subs = list(itertools.combinations(range(m), 4))
Ind = np.zeros((len(subs), m), dtype=np.int32)
for s, c in enumerate(subs):
    for i in c:
        Ind[s, i] = 1
wl = np.zeros(9, dtype=np.int64)
for t in (-4, -2, 0, 2, 4):
    wl[t + 4] = comb(8, (8 + t) // 2)

PP = [[(5, 1)], [(5, 2)], [(5, 1), (7, 1)], [(5, 2), (7, 1)], [(5, 1), (7, 2)], [(5, 2), (7, 2)], [(5, 1), (11, 1)],
      [(5, 1), (13, 1)], [(5, 1), (7, 1), (11, 1)], [(5, 1), (7, 1), (13, 1)], [(7, 1)], [(7, 2)], [(7, 1), (11, 1)],
      [(5, 1), (11, 1), (13, 1)], [(5, 2), (7, 1), (11, 1)]]
SP5 = [[4, 4, 2, 2, 2], [6, 2, 2, 2, 2], [5, 1, 1, 1, 1], [3, 1, 1, 1, 1], [3, 3, 1, 1, 1], [4, 2, 2, 2, 2], [10, 1, 1, 1, 1],
       [8, 3, 1, 1, 1], [6, 5, 1, 1, 1], [6, 3, 3, 1, 1], [4, 4, 4, 2], [6, 4, 2, 2], [8, 2, 2, 2], [2, 2, 2, 2, 2]]
SP7 = [[2, 2, 2, 2, 2, 2, 2], [8, 1, 1, 1, 1, 1, 1], [5, 4, 1, 1, 1, 1, 1], [6, 3, 1, 1, 1, 1, 1], [4, 3, 3, 1, 1, 1, 1],
       [1, 1, 1, 1, 1, 1, 1]]
NAMED = [(385, [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345])]   # T14, Remark N14': |N'| = 22

def built_7x(rng):
    """case (C) of T14's proof of Lemma N14 (one full group of 7 with single elements), laid as the proof says"""
    st = rng.choice([[8], [5, 4], [6, 3], [4, 3, 3]])
    r7 = rng.sample(range(7), 7)
    r5 = rng.sample(range(5), 5)
    a, o = r5[0], r5[1:]
    res7, res5 = [], []
    for t, r in enumerate(st):
        res7 += [r7[t]] * r
        b, c = rng.sample(o, 2)
        if r == 3:
            x = rng.choice([a] + o)
            res5 += [a, x, x]
        elif r == 4:
            res5 += o
        elif r == 5:
            res5 += rng.choice([[a] * 5, [a, a, a, b, b], [a, b, b, b, b], [a, b, b, c, c]])
        elif r == 6:
            oo = rng.sample(o, 4)
            res5 += rng.choice([[a, a] + oo, [oo[0]] * 3 + oo[1:], [a, a, a, a, b, b], [a] * 6])
        elif r == 8:
            oo = rng.sample(o, 4)
            res5 += rng.choice([[a] * 4 + oo, [oo[0]] * 5 + oo[1:], [a, a] + [oo[0]] * 3 + oo[1:],
                                [oo[0]] * 3 + [oo[1]] * 3 + oo[2:], [a, a] + [oo[0]] * 2 + oo])
    ns = 14 - len(res7)
    for t in range(ns):
        res7.append(r7[len(st) + t])
        res5.append(a)
    assert len(res7) == 14 and len(res5) == 14 and len(set(res7)) == 7
    mods, res = [5, 7], [res5, res7]
    extra = rng.choice([None, None, (5, 2), (7, 2), 11, 11, 13])
    if extra == (5, 2):
        dig = rng.randrange(5)
        res[0] = [dig + 5 * x for x in res5]
        mods[0] = 25
    elif extra == (7, 2):
        dig = rng.randrange(7)
        res[1] = [dig + 7 * x for x in res7]
        mods[1] = 49
    elif extra in (11, 13):
        c = rng.randrange(extra)
        r = rng.random()
        if r < 0.4:
            res.append([c] * 14)
        elif r < 0.7 and extra == 11:
            # the structure ((4,1^10); 0) of 11 beside (10,1,1,1,1) of 5: the four of 11 are the single elements of 5
            cnt = {}
            for x in res5:
                cnt[x] = cnt.get(x, 0) + 1
            big = max(cnt, key=cnt.get)
            others = [x for x in range(11) if x != c]
            rng.shuffle(others)
            r11 = []
            for x in res5:
                r11.append(c if x != big else others.pop() if others else c)
            res.append(r11)
        else:
            res.append(G.residues_prime_power(14, extra, 1, rng))
        mods.append(extra)
    n, B = G.crt(res, mods)
    if rng.random() < 0.3:
        B[rng.randrange(14)] = rng.randrange(n)
    return n, B

t0 = time.time()
count = 0
sizes = {}
maxW = {}
maxNp = {}
k5seen = {}
bymod = {}
named_done = False
while time.time() - t0 < secs:
    if not named_done:
        n, B = NAMED[0]
        B = list(B)
        named_done = True
        tag = 'named'
    else:
        tag = 'gen'
        pp = rng.choice(PP)
        specials = {}
        if rng.random() < 0.6:
            for q, a in pp:
                if q == 5 and rng.random() < 0.8:
                    specials[5] = rng.choice(SP5)
                if q == 7 and rng.random() < 0.7:
                    specials[7] = rng.choice(SP7)
            specials = {q: sp for q, sp in specials.items() if len(sp) <= q and sum(sp) == m}
        n, B = G.multiset(m, pp, rng, specials)
        if rng.random() < 0.3:
            n, B = built_7x(rng)
            tag = 'built7x'
        elif rng.random() < 0.15:
            B[rng.randrange(m)] = rng.randrange(n)
    f0 = L.bad_at(B, 1)
    N = np.zeros(1 << m, dtype=bool)
    P5 = np.zeros(1 << m, dtype=bool)
    for e in L.divisors(n):
        if e == 1:
            continue
        bd = L.bad_at(B, e)
        N |= bd
        if set(L.primes_of(e)) == {5}:
            P5 |= bd
    Np = N & ~f0
    k = int(Np.sum())
    count += 1
    sizes[k] = sizes.get(k, 0) + 1
    bymod[n] = bymod.get(n, 0) + 1
    assert k <= 34, ('|N\'| > 34', n, B)
    if tag == 'named':
        print(f'T14 Remark N14\' multiset on Z_385: |N\'| = {k}')
    if k == 0:
        continue
    rows = L.signs(m)[Np]
    sm = rows.sum(axis=1)
    in5 = P5[Np]
    k5 = int(in5.sum())
    k5seen[k5] = k5seen.get(k5, 0) + 1
    if k5:
        kind = 'N_5 of 32' if k5 == 32 else 'N_5 of 30' if k5 == 30 else 'N_5 of at most 20'
        assert k5 in (32, 30) or k5 <= 20, ('|N_5| is not 32, 30 or at most 20', n, B, k5)
        assert all(abs(int(s)) == 10 for s in sm[in5]), ('bad at a power of 5, sum not +-10', n, B)
        assert all(abs(int(s)) == 14 for s in sm[~in5]), ('N_5 not empty and a signing of N\' outside N_5 without fourteen equal signs', n, B)
    else:
        kind = 'N_5 empty'
        assert k <= 22, ('N_5 empty and |N\'| > 22 (Remark N14\')', n, B, k)
    if k > maxNp.get(kind, (0,))[0]:
        maxNp[kind] = (k, n, list(B))
    tau = -(rows @ Ind.T)
    W = wl[tau + 4].sum(axis=0)
    j = int(W.argmax())
    wmax = int(W[j])
    if wmax > maxW.get(kind, (0,))[0]:
        maxW[kind] = (wmax, n, list(B), subs[j], k)
    assert wmax <= 1848, ('weight above 1848', n, B, subs[j], wmax)
    if kind == 'N_5 empty':
        assert wmax <= 1540
    if kind == 'N_5 of at most 20':
        assert wmax <= 1456
print(f'seed {seed}: {count} multisets of fourteen elements on moduli prime to 3, all signings, every divisor, every marked set of four; no assertion failed')
print('   |N\'| met:', dict(sorted(sizes.items())))
print('   number of signings of N\' bad at a power of 5, by multiset:', dict(sorted(k5seen.items())))
print('   largest |N\'| by kind:', maxNp)
print('   largest weight over all marked sets of four, by kind (bounds: N_5 empty 2100, 1540 given N14\'; N_5 of 32 or 30: 1848; other: 1456):')
for kk, v in sorted(maxW.items()):
    print('     ', kk, ':', v)
print('   moduli:', dict(sorted(bymod.items())))
