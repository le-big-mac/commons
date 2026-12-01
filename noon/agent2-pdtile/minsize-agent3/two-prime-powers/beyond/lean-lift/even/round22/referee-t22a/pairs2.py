# Referee, second look: pairs of classes (statements 22, 23) and Lemma M10' (statement 21), exact counts from the definition.
# A pair (eta, eta') of bad signings of C and K counts if both are bad at one common divisor and not both have sum 0.
import sys, time, random
import numpy as np
from cnt import factor, divisors, v3, lmat
INF = 99
SIG = {}
def sig(r):
    if r not in SIG:
        idx = np.arange(1 << r); SIG[r] = (((idx[:, None] >> np.arange(r)[None, :]) & 1)*2 - 1).astype(np.int64)
    return SIG[r]
def badsets(A, n):
    S = sig(len(A)); out = {}
    for d in divisors(n):
        L = lmat(A, d)
        out[d] = ~((S @ L.T) != 0).any(axis=1)
    return out
def split_info(A, n):
    k = v3(n)
    for j in range(1, k+1):
        cl = {}
        for a in A: cl.setdefault(a % 3**j, []).append(a)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda c: -len(c))
            return j, tuple(len(c) for c in parts), parts
    return INF, (len(A),), [list(A)]
b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046}
def m(sizes):
    if len(sizes) == 1: return 0
    p = 1
    for c in sizes: p *= b[c]
    return p
def pairs(C, K, n):
    bc = badsets(C, n); bk = badsets(K, n)
    P = np.zeros((1 << len(C), 1 << len(K)), bool)
    for d in bc:
        if bc[d].any() and bk[d].any(): P |= np.outer(bc[d], bk[d])
    sc = sig(len(C)).sum(1); sk = sig(len(K)).sum(1)
    P &= ~np.outer(sc == 0, sk == 0)
    return int(P.sum()), bc, bk, sc, sk
O10 = {(10,): 2, (9, 1): 2, (8, 2): 18, (7, 3): 38, (6, 4): 14, (5, 5): 34, (8, 1, 1): 28, (7, 2, 1): 2, (6, 3, 1): 26, (5, 4, 1): 22, (6, 2, 2): 40, (5, 3, 2): 30, (4, 4, 2): 34, (4, 3, 3): 38}
M10 = {(10,): 0, (9, 1): 0, (8, 2): 140, (7, 3): 20, (6, 4): 120, (5, 5): 20, (8, 1, 1): 26, (7, 2, 1): 0, (6, 3, 1): 24, (5, 4, 1): 0, (6, 2, 2): 80, (5, 3, 2): 12, (4, 4, 2): 72, (4, 3, 3): 36}   # Lemma M10 (b) with Lemma M10'
def cap1010(C, K, n):
    jc, sc, _ = split_info(C, n); jk, sk, _ = split_info(K, n)
    if jc > jk: jc, sc, jk, sk = jk, sk, jc, sc
    if jc == INF: return 1088, 'neither splits'
    if jc < jk: return 40*m(sc) + 2*(292 - m(sc)) + 252*O10[sc], 'first ' + str(sc)          # Remark P1010'
    return O10[sc]*O10[sk] + O10[sc]*M10[sk] + 2*(252 - M10[sk]) + O10[sk]*M10[sc] + 2*(252 - M10[sc]), 'equal ' + str(tuple(sorted([sc, sk])))
Zv = {2: 2, 4: 6, 6: 20, 8: 70, 10: 252, 12: 924}; Ov = {2: 0, 4: 0, 6: 2, 8: 8, 10: 40, 12: 154}
def cap146(C, K, n, ok_empty):
    jc, sc, parts = split_info(C, n); jk, sk, _ = split_info(K, n)
    if ok_empty: return 12280, 'O_K empty'
    if jk <= jc: return 13412, 'j_K <= j_C'
    if sc == (10, 2, 2):
        jx = split_info(parts[0], n)[0]
        return (13528, '(10,2,2), j_K > j_X') if jk > jx else (12984, '(10,2,2), j_C < j_K <= j_X')        # Remark P146'
    oc = 614
    if len(sc) == 2 and sc[0] % 2 == 0: oc = 34 + (Zv[sc[0]] + Ov[sc[0]])*(Zv[sc[1]] + Ov[sc[1]]) - Zv[sc[0]]*Zv[sc[1]]
    return 2*m(sc) + 20*oc, 'j_K > j_C, ' + str(sc)
def moves_of(n, keep3=False):
    mv = []
    for p, a in factor(n).items():
        for i in range(1, a+1):
            if p == 3 and i == a and keep3: continue
            for t in range(1, p): mv.append((n // p**i)*t % n)
    return sorted(set(mv))
def count_case(what, C, K, n):
    c, bc, bk, sc, sk = pairs(C, K, n)
    if what == 'p146':
        ok = np.zeros(1 << len(K), bool)
        for d in bk: ok |= bk[d]
        cap, case = cap146(C, K, n, not (ok & (sk != 0)).any())
    else: cap, case = cap1010(C, K, n)
    return c, cap, case
X14 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
SEEDS = {'p146': [(2835, [97, 97, 500, 500, 1072, 1072, 2188, 2188, 2359, 2359, 2371, 2371, 2760, 2760], [0, 0, 945, 945, 1890, 1890]),
                  (945, X14, [1, 1, 106, 106, 211, 211]), (945, X14, [1, 1, 316, 316, 631, 631]), (2835, [3*x for x in X14], [3, 3, 318, 318, 633, 633]),
                  (2835, [3*x for x in X14], [3, 3, 948, 948, 1893, 1893]), (945, X14, [4, 4, 109, 109, 214, 214])],
         'p1010': [(405, [18, 81, 135, 162, 180, 189, 198, 279, 297, 351], [0, 0, 165, 165, 245, 245, 325, 325, 330, 330]),
                   (405, [6, 27, 45, 54, 60, 63, 66, 93, 117, 369], [83, 83, 198, 198, 298, 298, 298, 298, 333, 333]),
                   (45, [2, 9, 15, 18, 20, 21, 22, 31, 33, 39], [0]*10)]}
if __name__ == '__main__':
    what = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
    if what == 'm10':
        # Lemma M10': Z_>=(K) = signings of sum 0 bad at some d with v_3(d) >= j_K
        capm = {(7, 3): 20, (5, 5): 20, (5, 3, 2): 12}; best = {}; k = 0
        def zge(K, n):
            j, s, _ = split_info(K, n); bk = badsets(K, n); sk = sig(10).sum(1)
            z = np.zeros(1 << 10, bool)
            for d in bk:
                if j != INF and v3(d) >= j: z |= bk[d]
            return s, int((z & (sk == 0)).sum())
        for nn, K in ((9, [0, 0, 0, 0, 0, 1, 3, 4, 6, 7]), (45, [0, 1, 3, 10, 13, 24, 27, 34, 36, 37]), (27, [0, 0, 0, 1, 2, 2, 9, 10, 18, 19])):
            print('named', nn, K, zge(K, nn))
        mods = [9, 27, 81, 243, 45, 135, 405, 63, 189, 315, 945]
        while time.time() - t0 < secs:
            n = rng.choice(mods); s = rng.choice(list(capm)); q3 = 3**v3(n); rest = n // q3
            res = rng.sample(range(3), len(s)); K = []
            pal = rng.sample(range(rest), rng.randint(1, min(rest, 3)))
            for r, c in zip(res, s):
                pal3 = rng.sample(range(q3 // 3), rng.randint(1, min(q3 // 3, 3)))
                for _ in range(c):
                    x3 = (r + 3*rng.choice(pal3)) % q3; xr = rng.choice(pal)
                    K.append(next(x for x in range(x3, n, q3) if x % rest == xr))
            for step in range(12):
                s2, z = zge(K, n); k += 1
                if s2 in capm:
                    assert z <= capm[s2], (n, K, s2, z)
                    if z > best.get(s2, (-1,))[0]: best[s2] = (z, n, sorted(K))
                i = rng.randrange(10); K = list(K); K[i] = (K[i] + rng.choice(moves_of(n, keep3=True))) % n
        print('m10: seed', seed, ':', k, 'multisets of ten in %.0f seconds; no assertion failed; the largest Z_>= met by 3-split:' % (time.time() - t0), best)
    else:
        size = (14, 6) if what == 'p146' else (10, 10); best = {}; k = 0; top = (0, None)
        for nn, C, K in SEEDS[what]:
            c, cap, case = count_case(what, C, K, nn); print('seed pair: Z_%d' % nn, C, K, ':', c, 'pairs; case', case, 'cap', cap, flush=True); assert c <= cap
        while time.time() - t0 < secs:
            nn, C, K = rng.choice(SEEDS[what]); C = list(C); K = list(K)
            if rng.random() < 0.3:      # a random start: K (and for p1010 also C) from small palettes
                q3 = 3**v3(nn); rest = nn // q3; pal = rng.sample(range(rest), rng.randint(1, min(rest, 3)))
                def rnd(sz, deep):
                    pal3 = rng.sample(range(q3 // 3**deep), rng.randint(1, min(q3 // 3**deep, 4))); base = rng.randrange(3**deep); A = []
                    while len(A) < sz:
                        x3 = (base + 3**deep*rng.choice(pal3)) % q3; xr = rng.choice(pal); x = next(y for y in range(x3, nn, q3) if y % rest == xr)
                        A += [x]*(2 if sz - len(A) >= 2 and rng.random() < 0.8 else 1)
                    return A
                K = rnd(size[1], rng.randint(0, v3(nn) - 1))
                if what == 'p1010' and rng.random() < 0.5: C = rnd(10, rng.randint(0, v3(nn) - 1))
            mv = moves_of(nn, keep3=(what == 'p146'))
            cur, cap, case = count_case(what, C, K, nn); k += 1; assert cur <= cap, (nn, C, K, cur, cap, case)
            for step in range(60):
                C2, K2 = list(C), list(K)
                A = K2 if (what == 'p146' and rng.random() < 0.8) or (what == 'p1010' and rng.random() < 0.5) else C2
                v = rng.choice(A); idx = [i for i, x in enumerate(A) if x == v]
                if len(idx) > 1 and rng.random() < 0.3: idx = idx[:1]
                w = (v + rng.choice(mv)) % nn
                for i in idx: A[i] = w
                c2, cap2, case2 = count_case(what, C2, K2, nn); k += 1
                assert c2 <= cap2, (nn, C2, K2, c2, cap2, case2)
                if c2/cap2 > best.get(case2, (0,))[0]: best[case2] = (c2/cap2, c2, cap2, nn, sorted(C2), sorted(K2))
                if c2*cap >= cur*cap2: C, K, cur, cap, case = C2, K2, c2, cap2, case2      # climb on the share of the case number
                if time.time() - t0 > secs: break
        print(what, ': seed', seed, ':', k, 'pairs of classes counted in %.0f seconds; no pair above the number of its case.' % (time.time() - t0))
        for case, v in sorted(best.items(), key=lambda kv: -kv[1][0])[:14]:
            print('   case %-34s largest share %.4f: %d of %d   Z_%d %s %s' % (case, v[0], v[1], v[2], v[3], v[4], v[5]))
