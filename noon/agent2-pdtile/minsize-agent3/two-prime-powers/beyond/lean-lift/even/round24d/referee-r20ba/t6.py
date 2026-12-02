"""Statement 13 by counts of the referee: classes of twenty elements with 3-split (16,2,2), all 2^20 signings.
Z(C): bad at some 3^j e (j >= 1, 3 not | e) and at no divisor of e.  Y(C): the members of Z(C) with a witness at the
split level j1 whose three class sums are not all equal.  theta(c) = (c|C16, -c|Q)."""
import time
import numpy as np
import refcount as rc, refframe as rf

t0 = time.time()
NAMED = [('the record of twenty (ten pairs on Z_2835)', 2835, [x for x in [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598] for _ in (0, 1)]),
         ('Z20, Fact 8 (c)', 14175, [261, 978, 978, 1677, 1677, 2115, 2430, 3027, 3027, 4375, 5931, 6076, 8346, 8750, 9078, 9078, 10451, 10620, 10935, 14016]),
         ('R16a, B_X', 15015, [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931]),
         ('R16a, B_Y', 15015, [10857, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 1716, 12441, 14157, 9867, 13299, 2926, 1573, 9581, 4928])]
for name, n, C20 in NAMED:
    j1 = rf.split_level(C20)
    cl = sorted(rf.classes5(C20, 3 ** j1).values(), key=lambda v: -len(v))
    assert [len(v) for v in cl] == [16, 2, 2]
    C = [C20[k] for v in cl for k in v]
    N = 1 << 20
    bad = {d: rc.bad_bool(C, d) for d in rc.divisors(n)}
    F0 = bad[1]
    es = [e for e in bad if e % 3]
    Z = np.zeros(N, bool); ZII = np.zeros(N, bool); ZIII = np.zeros(N, bool)
    for e in es:
        low = np.zeros(N, bool)
        for g in es:
            if e % g == 0:
                low |= bad[g]
        j = 1
        while (3 ** j * e) in bad:
            w = bad[3 ** j * e] & ~low
            if j < j1:
                assert not w.any()
            elif j == j1:
                ZII |= w
            else:
                ZIII |= w
            j += 1
    Z = ZII | ZIII
    assert not (Z & F0).any()
    s16 = rc.half_table(np.ones(16, dtype=np.int64))
    sum2 = np.array([-2, 0, 0, 2])
    idx = np.arange(N)
    a = s16[idx & 0xFFFF]; b = sum2[(idx >> 16) & 3]; c = sum2[(idx >> 18) & 3]
    eq = (a == b) & (b == c)
    E = eq & (np.abs(a) == 2)
    assert int(E.sum()) == 22880
    Y = ZII & ~eq
    yi = np.flatnonzero(Y)
    assert (b[yi] == c[yi]).all() and (a[yi] != b[yi]).all()
    assert not (Z & ~(E | Y | ZIII)).any()            # W18's Lemma 1 for three classes
    A18 = C[:18]
    badA = {e: rc.bad_bool(A18, e) for e in es}
    NpA = np.zeros(1 << 18, bool)
    for e in es:
        if e > 1:
            NpA |= badA[e]
    NpA &= ~badA[1]
    ExcA = rf.exc_set(badA, NpA)
    th = (yi & 0xFFFF) | (((~(yi >> 16)) & 3) << 16)
    assert NpA[th].all()
    vals, cnts = np.unique(th, return_counts=True)
    assert cnts.max(initial=0) <= 2
    tw = vals[cnts == 2]
    assert ExcA[tw].all()
    nY, nN, nX = len(yi), int(NpA.sum()), int(ExcA.sum())
    assert nY <= nN + nX <= 544
    nZ = int(Z.sum())
    assert nZ <= 22880 + nY + 8904 and nZ <= 32328
    print('%s on Z_%d: |Z(C)| = %d; |E(C)| = 22880; |Y(C)| = %d, theta takes %d values, %d twice; |N\'(A_18)| = %d, |Exc(A_18)| = %d; |Z_III(C)| = %d' % (
        name, n, nZ, nY, len(vals), len(tw), nN, nX, int(ZIII.sum())), flush=True)
print('ALL ASSERTIONS HELD on %d classes; %.0f s' % (len(NAMED), time.time() - t0))
