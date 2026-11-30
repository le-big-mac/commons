# rf_lead.py SEED SECONDS : tests of three sharpenings that the referee draws (NOT statements of the text):
# (L1) heavy at 5 and at 7: N_7(B) = the set bad at 7^l, 12870 signings; so |N(B)| <= 62702 for every multiset of twenty-one;
# (L2) moduli prime to 5: |N_7(B)| <= 12870; under the 3-split (19,1,1) with B heavy at 7: |N'(D)| <= 26; count <= 198864;
# (L3) moduli prime to 3: count <= 62702.
import sys, time, random
import numpy as np
from rf_cnt import *
from rf_lib2 import *
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
C21 = Counter(21); C20 = Counter(20)
PIC = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
def col_structure(sizes, p, order):
    res = rng.sample(range(p), len(sizes)); out = {}; k = 0
    for s, r in zip(sizes, res):
        for _ in range(s): out[order[k]] = r; k += 1
    return [out[i] for i in range(21)]
def gen():
    idx = list(range(21)); mods = []; cols = []
    def put(p, sizes, order=None):
        e = rng.choice([1, 1, 1, 2]) if p <= 7 else 1; i = rng.randint(1, e)
        if order is None: order = idx[:]; rng.shuffle(order)
        dg = col_structure(sizes, p, order); low = rng.randrange(p ** (i - 1)) if i > 1 else 0
        col = [low + dg[j] * p ** (i - 1) + ((rng.randrange(p) * p ** i) if i < e else 0) for j in idx]
        mods.append(p ** e); cols.append(col)
    o7 = idx[:]; rng.shuffle(o7); T7 = o7[:15]
    def singles_in(k, prob):
        S = rng.sample(T7, k) if rng.random() < prob else rng.sample(idx, k)
        return [j for j in idx if j not in S] + S
    kind = rng.choice(['no3', 'no3', 'no5', 'no5', 'all'])
    if kind != 'no3': put(3, [19, 1, 1], singles_in(2, 0.6))
    if kind != 'no5': put(5, rng.choice([[17, 1, 1, 1, 1]] * 4 + [[15, 3, 1, 1, 1], [16, 2, 1, 1, 1]]), singles_in(4, 0.7))
    put(7, rng.choice([[15, 1, 1, 1, 1, 1, 1]] * 4 + [[13, 3, 1, 1, 1, 1, 1], [11, 5, 1, 1, 1, 1, 1], [14, 2, 1, 1, 1, 1, 1]]), o7)
    for q in (11, 13, 17, 19):
        if rng.random() < 0.75:
            style = rng.choice(['single', 'single', 'single', 'near', 'rand'])
            if style == 'single': put(q, [22 - q] + [1] * (q - 1), singles_in(q - 1, 0.3) if q - 1 <= 15 else None)
            elif style == 'near':
                k = rng.randint(2, min(q - 1, 12)); put(q, [21 - k] + [1] * k)
            else:
                mods.append(q); cols.append([rng.randrange(q) for _ in idx])
    n = 1
    for m in mods: n *= m
    return [crt([c[j] for c in cols], mods) for j in idx], n, kind
def picred():
    p = rng.choice([3, 5]); n = 4849845 // p; B = [b % n for b in PIC]; mods = [q for q in (3, 5, 7, 11, 13, 17, 19) if q != p]
    for _ in range(rng.randint(0, 2)):
        j = rng.randrange(21); q = rng.choice(mods); r = [B[j] % m for m in mods]; r[mods.index(q)] = B[rng.randrange(21)] % q; B[j] = crt(r, mods)
    return B, n, 'picred no%d' % p
stat = {}; big = {}; best5 = [0, None, None, None, None]
def mx(k, v): big[k] = max(big.get(k, v), v)
def add(k): stat[k] = stat.get(k, 0) + 1
nall = 0
while time.time() - t0 < secs:
    B, n, kind = gen() if rng.random() < 0.7 else picred()
    S = Sets(B, n, C21); cnt = S.total; nall += 1; add(kind)
    s3 = single_structure(B, 3, n); s5 = single_structure(B, 5, n); s7 = single_structure(B, 7, n)
    N = S.N(); nN = 2 * int(N.sum()); N7 = S.Nq(7); n7 = 2 * int(N7.sum())
    assert nN <= 62702, ("L1: |N(B)| above 62702", nN, n, B); mx('|N(B)|', nN)
    if s5 is not None and s7 is not None:
        pure = S.sets.get(7 ** s7[0]); assert pure is not None and bool((N7 == pure).all()) and n7 == 12870, ("L1", n7, n, B); add('heavy at 5 and at 7: N_7 = pure asserted')
    if n % 3 != 0:
        assert cnt == nN and cnt <= 62702; mx('count, modulus prime to 3', cnt)
    if s3 is not None and s5 is not None and s7 is not None:
        assert 246246 <= cnt <= 248462, ('M', cnt, n, B); big['least count in the setting M'] = min(big.get('least count in the setting M', cnt), cnt); add('in the setting M: 246246 <= count <= 248462 asserted')
    elif n % 105 == 0:
        assert cnt <= 245760, ('outside M', cnt, n, B); mx('count outside M, modulus with 105', cnt)
    if n % 5 != 0:
        assert n7 <= 12870, ("L2", n7, n, B)
        assert cnt <= 198864, ("L2: above 198864", cnt, n, B); mx('count, modulus prime to 5', cnt)
        if cnt > best5[0]: best5 = [cnt, n, B, dict(S.least), kind]
        if s3 is not None:
            u2 = s3[2][1]; D = B[:u2] + B[u2 + 1:]; SD = Sets(D, n, C20); nd = 2 * int(SD.Nprime().sum())
            assert nd <= 128
            if s7 is not None:
                assert nd <= 26, ("L2: N'(D) above 26", nd, n, B); mx("|N'(D)|, B heavy at 7, modulus prime to 5", nd); add("N'(D) <= 26 asserted")
print("seed %d, %d s: multisets of twenty-one elements counted exactly: %d; by kind and assertion: %s" % (seed, int(time.time() - t0), nall, sorted(stat.items())))
print("  the largest met:", sorted(big.items()))
print("  ASSERTED: |N(B)| <= 62702 in every multiset; N_7(B) = the set bad at 7^l with 12870 signings if heavy at 5 and at 7; count = |N(B)| <= 62702 on moduli prime to 3; in the setting M: 246246 <= count <= 248462, outside it <= 245760; on moduli prime to 5: |N_7(B)| <= 12870, count <= 198864, |N'(D)| <= 128 and <= 26 if B is heavy at 7 (3-split (19,1,1), D = B less u_2)")
print("  the multiset with the largest count on a modulus prime to 5: count %d on Z_%d (%s), family %s: %s" % (best5[0], best5[1], factor(best5[1]), best5[4], sorted(best5[2])))
print("    by least divisor:", best5[3], "; classes at the first split:", {p: classes(best5[2], p, first_split(best5[2], p, best5[1]) or 1) for p, a in factor(best5[1])})
