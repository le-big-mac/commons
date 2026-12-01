# Twelve elements on moduli prime to 3: what Lemma S1084 takes from T12's Lemma N12, from the definition.
# usage: t12.py SEED SECONDS
import sys, time, random, itertools
import numpy as np
from math import comb
import rf_lib as L
import rf_gen as G

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
m = 12
subs = list(itertools.combinations(range(m), 4))
Ind = np.zeros((len(subs), m), dtype=np.int32)
Bit = np.zeros((len(subs), m), dtype=np.int32)
for s, c in enumerate(subs):
    for t, i in enumerate(c):
        Ind[s, i] = 1
        Bit[s, i] = 1 << t
w10 = {t: comb(10, (10 + t) // 2) for t in (-4, -2, 0, 2, 4)}
wl = np.zeros(9, dtype=np.int64)
for t, v in w10.items():
    wl[t + 4] = v

PP = [[(5, 1)], [(5, 2)], [(5, 1), (7, 1)], [(5, 2), (7, 1)], [(5, 1), (7, 2)], [(5, 2), (7, 2)], [(5, 1), (11, 1)],
      [(5, 1), (13, 1)], [(5, 1), (7, 1), (11, 1)], [(5, 1), (7, 1), (13, 1)], [(7, 1)], [(7, 2)], [(7, 1), (11, 1)],
      [(7, 1), (13, 1)], [(5, 1), (11, 1), (13, 1)], [(5, 2), (7, 1), (11, 1)], [(11, 1), (13, 1)]]
SP5 = [[4, 2, 2, 2, 2], [2, 2, 2, 2, 2, 2], [3, 1, 1, 1, 1], [6, 2, 2, 1, 1], [6, 3, 1, 1, 1], [6, 1, 1, 1, 1, 2], [7, 1, 1, 1, 1, 1],
       [8, 1, 1, 1, 1], [6, 4, 2], [5, 4, 1, 1, 1], [6, 6], [10, 2]]
SP7 = [[6, 1, 1, 1, 1, 1, 1], [4, 3, 1, 1, 1, 1, 1], [4, 1, 1, 1, 1, 1, 1, 2], [1, 1, 1, 1, 1, 1, 1, 5], [2, 2, 2, 2, 2, 2],
       [3, 3, 1, 1, 1, 1, 1], [5, 1, 1, 1, 1, 1, 1]]

def built_n7(rng):
    """the structures (i), (ii) of the case 'largest prime 7' of T12's proof of Lemma N12, laid as the proof says"""
    kind = rng.choice(['i', 'iia', 'iib'])
    r7 = rng.sample(range(7), 7)
    r5 = rng.sample(range(5), 5)
    a = r5[0]
    others = r5[1:]
    res7, res5 = [0] * 12, [0] * 12
    if kind == 'i':
        for i in range(6):
            res7[i] = r7[0]
        for t in range(6):
            res7[6 + t] = r7[1 + t]
            res5[6 + t] = a
        res5[0] = res5[1] = a
        for t in range(4):
            res5[2 + t] = others[t]
    else:
        for i in range(4):
            res7[i] = r7[0]
            res5[i] = others[i]
        for i in range(4, 7):
            res7[i] = r7[1]
        for t in range(5):
            res7[7 + t] = r7[2 + t]
            res5[7 + t] = a
        if kind == 'iia':
            res5[4] = res5[5] = res5[6] = a
        else:
            res5[4] = a
            res5[5] = res5[6] = others[rng.randrange(4)]
    mods = [5, 7]
    res = [res5, res7]
    extra = rng.choice([None, None, (5, 2), (7, 2), 11, 13])
    if extra == (5, 2):
        dig = rng.randrange(5)
        res[0] = [dig + 5 * x for x in res5]      # the structure at level 2 of 5, one class modulo 5
        mods[0] = 25
    elif extra == (7, 2):
        dig = rng.randrange(7)
        res[1] = [dig + 7 * x for x in res7]
        mods[1] = 49
    elif extra in (11, 13):
        c = rng.randrange(extra)
        res.append([c] * 12 if rng.random() < 0.6 else G.residues_prime_power(12, extra, 1, rng))
        mods.append(extra)
    n, B = G.crt(res, mods)
    if rng.random() < 0.3:
        B[rng.randrange(12)] = rng.randrange(n)
    return n, B

t0 = time.time()
count = 0
sizes = {}
maxWY = (0, None)
maxpart = (0, None)
not10 = 0          # multisets with a signing of N' of a sum other than +-10
not10_big = 0      # ... beside |N'| > 6
both = 0           # signings bad at a power of 5 AND signings not bad at any power of 5, both in N'
sums_seen = {}
bymod = {}
maxWY_by = {}
formula_checked = 0
other5 = 0
while time.time() - t0 < secs:
    pp = rng.choice(PP)
    specials = {}
    r = rng.random()
    if r < 0.45:
        for q, a in pp:
            if q == 5 and rng.random() < 0.7:
                sp = rng.choice(SP5)
                specials[5] = [x for x in sp[:5]] if len(sp) <= 5 else sp
            if q == 7 and rng.random() < 0.7:
                specials[7] = rng.choice(SP7)
        # a forced list must fit the number of residues and add up to 12
        specials = {q: sp for q, sp in specials.items() if len(sp) <= q and sum(sp) == m}
    n, B = G.multiset(m, pp, rng, specials)
    if rng.random() < 0.25:
        n, B = built_n7(rng)
    if rng.random() < 0.15:
        i = rng.randrange(m)
        B[i] = rng.randrange(n)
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
    assert k <= 8, ('|N\'| > 8', n, B)
    assert k in (0, 4, 6, 8), ('|N\'| not 0, 4, 6, 8', n, B, k)
    if k == 0:
        continue
    rows = L.signs(m)[Np]
    sm = rows.sum(axis=1)
    n5 = Np & P5
    k5 = int(n5.sum())
    for s in sm:
        sums_seen[(int(abs(s)), 'pow5' if k5 else 'other')] = sums_seen.get((int(abs(s)), 'pow5' if k5 else 'other'), 0) + 1
    # the dichotomy of Lemma N12 as Lemma S1084 uses it
    if k5 and k5 < k:
        both += 1
    assert k5 == 0 or k5 == k, ('N_5 and N_7 both nonempty', n, B, k5, k)
    if k5:
        assert all(abs(int(s)) == 10 for s in sm), ('bad at a power of 5, sum not +-10', n, B)
    else:
        assert k <= 6, ('N_5 empty and |N\'| > 6', n, B)
    if any(abs(int(s)) != 10 for s in sm):
        not10 += 1
        if k > 6:
            not10_big += 1
    assert not10_big == 0, ('a sum other than +-10 beside |N\'| > 6', n, B)
    # the weight of S_Y for every marked set of four: sum over theta in N' of C(10, (10 + tau)/2), tau = - sum on Z
    tau = -(rows @ Ind.T)                     # k x 495
    WY = wl[tau + 4].sum(axis=0)
    # (referee's Statement Y) for |N'| = 8: the weight is 960 + 180 a, a = the number of marked elements in the class of four
    if k == 8:
        minority = np.zeros(m, dtype=bool)
        for r_ in rows:
            sgn = 1 if r_.sum() > 0 else -1
            minority |= (r_ != sgn)
        assert int(minority.sum()) == 4, ('the class of four', n, B)
        a_ = Ind[:, minority].sum(axis=1)
        assert np.array_equal(WY, 960 + 180 * a_), ('weight formula 960 + 180 a', n, B)
        formula_checked += 1
    elif k5:
        assert WY.max() <= 1260, ('other N_5 structures above 1260', n, B)
        other5 = max(other5, int(WY.max()))
    else:
        assert WY.max() <= 1512
    j = int(WY.argmax())
    if WY[j] > maxWY[0]:
        maxWY = (int(WY[j]), (n, B, subs[j], k))
    key = 'bad at a power of 5' if k5 else 'not bad at a power of 5'
    if WY[j] > maxWY_by.get(key, (0,))[0]:
        maxWY_by[key] = (int(WY[j]), n, list(B), subs[j], k)
    assert WY.max() <= 1680, ('S_Y weight above 1680', n, B, subs[j], int(WY[j]))
    # at most 4 signings of N' with a given part on a marked set of four
    codes = (rows > 0).astype(np.int32) @ Bit.T      # k x 495
    mx = 1
    for i in range(k):
        mult = (codes == codes[i][None, :]).sum(axis=0)
        mm = int(mult.max())
        if mm > mx:
            mx = mm
            jj = int(mult.argmax())
    if mx > maxpart[0]:
        maxpart = (mx, (n, B, subs[jj], k))
    assert mx <= 4, ('more than 4 signings of N\' with one part on four', n, B)
print(f'seed {seed}: {count} multisets of twelve elements on moduli prime to 3, all signings, every divisor; no assertion failed')
print('   |N\'| met:', dict(sorted(sizes.items())))
print('   sums of the signings of N\' (absolute value, kind of the multiset): number of signings:', dict(sorted(sums_seen.items())))
print('   multisets with a signing of N\' of a sum other than +-10:', not10, '; of them with |N\'| > 6:', not10_big)
print('   multisets with N\' partly bad at a power of 5 and partly not:', both)
print('   largest weight of S_Y over all marked sets of four (bound 1680):', maxWY)
print('   by kind:', maxWY_by)
print('   largest number of signings of N\' with one part on a marked set of four (bound 4):', maxpart)
print('   moduli:', dict(sorted(bymod.items())))
print('   Statement Y: the weight equals 960 + 180 a for every marked set of four, asserted on', formula_checked, 'multisets with |N\'| = 8;',
      'largest weight for the other structures bad at a power of 5 (bound 1260):', other5)
