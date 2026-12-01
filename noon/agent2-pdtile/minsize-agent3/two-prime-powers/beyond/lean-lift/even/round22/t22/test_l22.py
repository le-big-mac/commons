"""T22: Lemmas L193, L175, L157 on BUILT multisets of twenty-two elements.  usage: test_l22.py SEED SECONDS l193|l175|l157 MODE [MOD ...]
B = C + K on Z_n: C (19, 17 or 15 elements) in the class 0 modulo 3, K (3, 5 or 7 elements) in the class 1; the
3-adic digits of the elements come from random trees of splits (tlib22; for K the first split is forced to one that
has bad signings, at a level drawn from 2, 3, 4), the residues at the other primes from small palettes.
MODE def:   III(B) \\ F_0 = the signings outside F_0 bad at some d with 9 | d, counted over all 2^22 signings from the
            definition (fast22), AND as the number of pairs (bad signing of C, bad signing of K) with a common divisor d,
            9 | d, whose sums do not add up to 0; ASSERTED: the two counts are equal.
MODE pairs: only the count by pairs (more multisets), with a climb of 20 steps.
ASSERTED in both: the count is at most the number of its CASE in the lemma's proof (by the 3-splits and the split
levels of C and K), and so at most the lemma's number."""
import sys, time, random
import numpy as np
import fast22, lib22, tlib22, tables22, after22
seed, secs, what, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], sys.argv[4]
MODS = [int(x) for x in sys.argv[5:] if x.isdigit()] or [81, 243, 135, 405, 945, 1215]
rng = random.Random(seed); SZ = {'l193': (19, 3), 'l175': (17, 5), 'l157': (15, 7)}[what]
CAP = {'l193': tables22.L193()[1], 'l175': tables22.L175()[0], 'l157': after22.L157b(2796)[0]}[what]      # l157: the sharper number, given T15's column II; AFTER THE REPORTS with the second referee's E1 (87632)
FORCE = {'l193': [(1, 1, 1)], 'l175': [(3, 1, 1), (3, 1, 1), (3, 2)], 'l157': [(5, 1, 1), (5, 1, 1), (3, 3, 1), (5, 2), (4, 3), (3, 2, 2)]}[what]
INF = 10 ** 6
PALC, PALK = ([1, 1, 2, 3], [1, 1, 1, 2]) if 'flat' in sys.argv else ([2, 3, 5], [1, 1, 2, 5])      # 'flat': mostly one residue at the primes other than 3 (more signings of III)
def case_cap(C, K, n):
    (jC, sC, _), (jK, sK, _) = tlib22.split3(C, n), tlib22.split3(K, n); jC = INF if jC is None else jC; jK = INF if jK is None else jK
    if what == 'l193':
        if sK != (1, 1, 1): return 0
        return 65526 + 17212 if sC == (17, 1, 1) else 2 * 57346
    if what == 'l175':
        cs = tables22.L175()[1]
        if sK == (3, 1, 1):
            if jK == jC and sC == (15, 1, 1): return 2 * 4448 + 3 * 12870 + 6 * 136                 # the sub-case of the proof: C of 3-split (15,1,1)
            return cs['K (3,1,1), j_K < j_C'] if jK < jC else cs['K (3,1,1), j_K = j_C'] if jK == jC else cs['K (3,1,1), j_K > j_C']
        if sK == (3, 2): return cs['K (3,2), j_K >= j_C'] if jK >= jC else cs['K (3,2), j_K < j_C']
        return cs['K another 3-split']
    lt, eq, gt = after22.L157b(2796)[1][sK]                # AFTER THE REPORTS: the case j_K < j_C by the second referee's E1
    if jK == jC and sC == (13, 1, 1) and sK in ((5, 1, 1), (3, 3, 1)): return 8 * 1202 + (35000 if sK == (5, 1, 1) else 31500)      # the sub-case of the proof: C of 3-split (13,1,1), by the sum
    return lt if jK < jC else eq if jK == jC else gt
def build(n):
    a = tlib22.v3(n); lk = rng.choice([1, 1, 2, 3]); lc = rng.choice([1, 1, 2, 3])
    if lk >= a: lk = a - 1
    if lc >= a: lc = a - 1
    C = tlib22.built_class(rng, n, SZ[0], lead=[0] + [0] * (lc - 1), force=rng.choice([None, (SZ[0] - 2, 1, 1), None, (SZ[0] - 2, 2)]), palsize=rng.choice(PALC))
    K = tlib22.built_class(rng, n, SZ[1], lead=[1] + [0] * (lk - 1), force=rng.choice(FORCE), palsize=rng.choice(PALK), pairs=rng.choice([0.0, 1.0]))
    return C, K
def capn(C, K, n):
    """AFTER THE REPORTS (the second referee, E4): the number of the case for the pairs that have a common d with 9 | d and NO common divisor e > 1 prime to 3"""
    (jC, sC, _), (jK, sK, _) = tlib22.split3(C, n), tlib22.split3(K, n); jC = INF if jC is None else jC; jK = INF if jK is None else jK
    if what == "l193": return case_cap(C, K, n)
    if what == "l175":
        cs = after22.L175n()
        if sK == (3, 1, 1):
            if jK == jC and sC == (15, 1, 1): return cs["K (3,1,1), j_K = j_C, C (15,1,1)"]
            return cs["K (3,1,1), j_K < j_C"] if jK < jC else cs["K (3,1,1), j_K = j_C"] if jK == jC else cs["K (3,1,1), j_K > j_C"]
        if sK == (3, 2): return cs["K (3,2), j_K >= j_C"] if jK >= jC else cs["K (3,2), j_K < j_C"]
        return cs["K another 3-split"]
    lt, eq, gt = after22.L157n(2796)[1][sK]
    if jK == jC and sC == (13, 1, 1) and sK in ((5, 1, 1), (3, 3, 1)): return 35000 if sK == (5, 1, 1) else 31500
    return lt if jK < jC else eq if jK == jC else gt
BESTN = [0]
def by_pairs(C, K, n):
    ds = [d for d in lib22.divisors(n) if d % 9 == 0]; d0 = [d for d in lib22.divisors(n) if d % 3 and d > 1]
    tC, tK = tlib22.bad_table(C, ds + d0), tlib22.bad_table(K, ds + d0); sC, sK = tlib22.signs(len(C)).sum(axis=1), tlib22.signs(len(K)).sum(axis=1)
    M = (np.array([tC[d] for d in ds]).astype(np.int32).T @ np.array([tK[d] for d in ds]).astype(np.int32)) > 0
    M &= (sC[:, None] + sK[None, :]) != 0
    if d0:
        M0 = (np.array([tC[d] for d in d0]).astype(np.int32).T @ np.array([tK[d] for d in d0]).astype(np.int32)) > 0; c2 = int((M & ~M0).sum())
    else: c2 = int(M.sum())
    cn = capn(C, K, n); assert c2 <= cn, ("E4", C, K, n, c2, cn); BESTN[0] = max(BESTN[0], c2)
    return int(M.sum())
t0 = time.time(); nb = 0; best = (0, None); pos = 0; near = (10 ** 9, None)
while time.time() - t0 < secs:
    n = rng.choice(MODS); C, K = build(n)
    if len(C) + len(K) != 22: continue
    c = by_pairs(C, K, n); cc = case_cap(C, K, n); assert c <= cc <= CAP, (C, K, n, c, cc)
    if mode == 'def':
        B = C + K; ds = [d for d in lib22.divisors(n) if d % 9 == 0]; bs = fast22.bad_sets(B, n, ds + [1])
        c2 = 2 * int((np.any([bs[d] for d in ds], axis=0) & ~bs[1]).sum()); assert c2 == c, (B, n, c, c2)
    else:
        for _ in range(20):
            C2, K2 = list(C), list(K); T = C2 if rng.random() < 0.7 else K2; i = rng.randrange(len(T))
            x = rng.choice([(T[i] + 9 * rng.randrange(n // 9)) % n, (T[i] + 27 * rng.randrange(n // 27)) % n, (T[i] + (n // rng.choice([p for p, q in lib22.ppfac(n)])) * rng.randrange(1, 3)) % n, T[rng.randrange(len(T))]])
            x = (x - x % 3 + (0 if T is C2 else 1)) % n
            for jx in [jj for jj in range(len(T)) if T[jj] == T[i]][:rng.choice([1, 2])]: T[jx] = x
            v = by_pairs(C2, K2, n); cc = case_cap(C2, K2, n); assert v <= cc <= CAP, (C2, K2, n, v, cc); nb += 1
            if v and cc - v < near[0]: near = (cc - v, (n, sorted(C2), sorted(K2), v, cc))
            if v >= c: C, K, c = C2, K2, v
    nb += 1; pos += c > 0
    if c and case_cap(C, K, n) - c < near[0]: near = (case_cap(C, K, n) - c, (n, sorted(C), sorted(K), c, case_cap(C, K, n)))
    if c > best[0]: best = (c, (n, sorted(C), sorted(K), tlib22.split3(C, n)[:2], tlib22.split3(K, n)[:2]))
print('%s on built multisets, mode %s, seed %d, moduli %s: %d multisets in %.0f seconds (%d starts ended with a signing of III outside F_0), no assertion failed; the lemma\'s number %d; the largest |III \\ F_0| met %d at %s' % (what, mode, seed, MODS, nb, time.time() - t0, pos, CAP, best[0], best[1]))
print('   nearest to the number of its own case: %d below, at %s' % near)
print('   AFTER THE REPORTS: the pairs with a common d, 9 | d, and no common divisor e > 1 prime to 3: asserted at most the number of their case without "N with N"; the largest count met %d' % BESTN[0])
