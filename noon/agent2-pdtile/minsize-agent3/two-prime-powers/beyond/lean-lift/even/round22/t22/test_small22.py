"""T22: the facts on single classes that the row lemmas use, by exact counts over all signings of the class.
usage: test_small22.py SEED SECONDS R [MOD ...]      R in 6, 7, 8, 10, 12, 14, 15, 17, 19
For a multiset A of R elements on Z_n with split level j and 3-split s: F0 = sum 0; N = bad at some e prime to 3
(1 included); II = bad at some d with v_3(d) = j; III = bad at some d with v_3(d) > j; O = bad outside F0.
ASSERTED for every multiset: every bad signing outside N is bad only at d with v_3(d) >= j (Lemma T), and
 R = 10: |O| <= N1's Theorem 5 by 3-split; |N'| <= 2; the signings of sum 0 in II u III number at most TEN_M[s] (Lemma M10); |III| <= the product
 R = 7:  |N| <= 8; |II outside N| and |III outside N| at most the table SEVEN; under (5,1,1), (3,3,1) the signings of II outside N have sum +-3, half of the bound with each sign; all bad <= 28
 R = 6:  Lemma K6 as P146 uses it: |O| <= 2; O is bad only at d with v_3(d) >= j; if O is not empty at most 8 signings of sum 0 lie in II u III
 R = 8:  Lemma S8 as P128 uses it: |O| <= 8, O bad only at d with v_3(d) >= j, (|O|, M) by 3-split
 R = 12, 14: |O| <= the number oC_two(s) of the proofs of P128, P146; |III| <= the product of the b(c_t); |N'| <= 8, 34; all bad <= 1078, 4046
 R = 15: not (13,1,1): |II| <= T15's column (II15[s]), |III| <= the product (<= 2520); (13,1,1): III empty, II has at most 3432 signings of sum +-3 and at most 34 others; |N| <= 1202; all bad <= 4654
 R = 17: not (15,1,1): |III| <= the product (<= 9308), all bad <= 15344; (15,1,1): III empty, II at most 12870 of sum +-3 and 136 others; |N| <= 4448
 R = 19: (17,1,1): III empty, II at most 48620 of sum +-3 and 544 others, at most 17212 bad signings with a sum other than +-3 (Lemma L193 (i)); otherwise all bad <= 57346; |N| <= 16668"""
import sys, time, random
from math import comb
import numpy as np
import lib22, tlib22, tables22, after22
seed, secs, R = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
MODS = [int(x) for x in sys.argv[4:]] or [81, 243, 135, 405, 189, 567, 945, 1215]
rng = random.Random(seed); MAX = {}; CNT = {}
def gen(n):
    r = rng.random()
    if r < 0.55: return tlib22.built_class(rng, n, R, lead=[0] * rng.choice([0, 0, 1]), palsize=rng.choice([2, 3, 5, 7]), pairs=rng.choice([0.0, 0.5, 0.9]))
    qs = [q for p, q in lib22.ppfac(n)]; pal = {q: rng.sample(range(q), rng.randint(1, min(q, 6))) for q in qs}; A = []
    while len(A) < R:
        v = tlib22.crt([(q, rng.choice(pal[q])) for q in qs]); A += [v] * (2 if len(A) + 2 <= R and rng.random() < (0.6 if r < 0.8 else 0.0) else 1)
    return A
def check(A, n):
    j, s, parts = tlib22.split3(A, n); divs = lib22.divisors(n); t = tlib22.bad_table(A, divs)
    S = tlib22.signs(R); sm = S.sum(axis=1); F0 = t[1]; z = np.zeros(len(S), dtype=bool)
    U = lambda ds: np.any([t[d] for d in ds], axis=0) if ds else z
    N = U([d for d in divs if d % 3]); bad = U(divs); INF = 99 if j is None else j
    low = U([d for d in divs if d % 3 == 0 and tlib22.v3(d) < INF]); II = U([d for d in divs if tlib22.v3(d) == INF]); III = U([d for d in divs if tlib22.v3(d) > INF and d % 3 == 0])
    assert not (low & ~N).any(), ('Lemma T', A, n)
    c = lambda x: int(x.sum()); O = bad & ~F0; Np = N & ~F0; mp = tables22.mprod(s)
    assert c(III) <= mp, ('III', A, n, s, c(III), mp)
    rec = {'O': c(O), 'N': c(N), "N'": c(Np), 'II': c(II), 'III': c(III), 'bad': c(bad)}
    if R == 10:
        Mz = c((II | III) & F0); rec['M'] = Mz
        assert c(O) <= tables22.TEN_O[s] and c(Np) <= 2 and Mz <= after22.TEN_M2[s] <= tables22.TEN_M[s], (A, n, s, c(O), c(Np), Mz)      # AFTER THE REPORTS: the sharper numbers at (7,3), (5,5), (5,3,2)
    elif R == 7:
        ii, iii = tables22.SEVEN[s]; rec['II-N'] = c(II & ~N); rec['III-N'] = c(III & ~N)
        assert c(N) <= 8 and c(II) <= ii and c(III) <= iii and c(bad) <= 28, (A, n, s, rec)
        if s in ((5, 2), (4, 3), (6, 1)): assert not (II & ~N).any(), (A, n, s)
        if s in ((5, 1, 1), (3, 3, 1)):
            x = II; assert set(np.unique(sm[x]).tolist()) <= {3, -3} and c(x & (sm == 3)) <= ii // 2 and c(x & (sm == -3)) <= ii // 2 and c(III) == 0, (A, n, s)
    elif R == 6:
        Mz = c((II | III) & F0); rec['M'] = Mz
        assert c(O) <= 2 and not (O & low).any() and (c(O) == 0 or Mz <= 8), (A, n, s, c(O), Mz)
    elif R == 8:
        Mz = c((II | III) & F0); rec['M'] = Mz; cap = dict(tables22.S8)
        assert c(O) <= 8 and not (O & low).any(), (A, n, s)
        if c(O):
            if s == (6, 1, 1): assert c(O) + Mz <= 8, (A, n, s, c(O), Mz)
            else: assert s in cap and c(O) <= cap[s][0] and Mz <= cap[s][1], (A, n, s, c(O), Mz)
    elif R in (12, 14):
        assert c(O) <= tables22.oC_two(s, R) and c(Np) <= tables22.NP[R] and c(bad) <= tables22.b[R], (A, n, s, rec)
    elif R in (15, 17, 19):
        main = (R - 2, 1, 1); assert c(N) <= tables22.NUodd[R] and c(bad) <= tables22.b[R], (A, n, s, rec)
        if s == main:
            x3 = II & (np.abs(sm) == 3); oth = II & (np.abs(sm) != 3); rec['II sum 3'] = c(x3); rec['II other'] = c(oth); rec['bad, sum not 3'] = c(bad & (np.abs(sm) != 3))
            assert c(III) == 0 and c(x3) <= 2 * comb(R - 2, (R - 1) // 2) and c(oth) <= tables22.NP[R - 1], (A, n, s, rec)
            assert c(bad & (np.abs(sm) != 3)) <= tables22.NUodd[R] + tables22.NP[R - 1], (A, n, s, rec)
        else:
            if R == 15: assert c(II) <= tables22.II15[s] and c(III) <= 2520, (A, n, s, rec)
            if R == 17: assert c(III) <= 9308 and c(bad) <= 15344, (A, n, s, rec)
            if R == 19: assert c(bad) <= 57346, (A, n, s, rec)
    CNT[s] = CNT.get(s, 0) + 1; m = MAX.setdefault(s, {})
    for k, v in rec.items(): m[k] = max(m.get(k, 0), v)
t0 = time.time(); nb = 0
while time.time() - t0 < secs:
    n = rng.choice(MODS); A = gen(n); check(A, n); nb += 1
    for _ in range(3 if R <= 10 else 1):                      # neighbours
        A2 = list(A); i = rng.randrange(R); x = rng.choice([rng.randrange(n), A2[rng.randrange(R)], (A2[i] + 3 * rng.randrange(n // 3)) % n])
        for jx in [jj for jj in range(R) if A2[jj] == A2[i]][:rng.choice([1, 2])]: A2[jx] = x
        check(A2, n); nb += 1; A = A2
print('R = %d, seed %d, moduli %s: %d multisets in %.0f seconds; no assertion failed.  Largest values met by 3-split (multisets):' % (R, seed, MODS, nb, time.time() - t0))
for s in sorted(MAX, key=lambda s: (len(s), tuple(-x for x in s))): print('  ', str(s).replace(' ', ''), CNT[s], MAX[s])
