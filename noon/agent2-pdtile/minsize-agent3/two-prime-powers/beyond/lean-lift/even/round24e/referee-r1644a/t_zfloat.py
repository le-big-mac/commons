# |Z(C)| from the definition in floating point (a second way), for three classes of sixteen
import numpy as np, cmath
import refcnt as rc, rowlib as rl
def zfloat(C, n):
    S = rc.signs(16).astype(float)
    bad = {}
    for d in rc.divisors(n):
        z = np.array([cmath.exp(2j * cmath.pi * (b % d) / d) for b in C])
        bad[d] = np.abs(S @ z) < 1e-8
    Z = np.zeros(65536, dtype=bool)
    for e in rc.divisors(n):
        if e % 3 == 0: continue
        NE = np.zeros(65536, dtype=bool)
        for g in rc.divisors(e): NE |= bad[g]
        j = 1
        while n % (3 ** j * e) == 0:
            Z |= bad[3 ** j * e] & ~NE; j += 1
    return int(Z.sum())
for name, n, C in (('built (7,7,2) with the residues modulo 81 of the class of Z20\'s part 3', 2025, [6, 19, 164, 496, 569, 586, 651, 654, 739, 891, 1134, 1136, 1299, 1378, 1378, 1946]),
                   ('Z20 part 3', 405, [0, 0, 2, 3, 83, 87, 91, 164, 246, 249, 262, 325, 325, 326, 334, 343]),
                   ('class of the best multiset', 8505, [x for x in [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319] for _ in range(2)])):
    zf = zfloat(C, n); ze = int(rl.zc_table(C, n, 8)[0].sum())
    i, cl = rc.level5(C, n)
    print(name, ': Z_%d' % n, sorted(C), '; classes modulo 5^%d:' % i, sorted((len(v) for v in cl.values()), reverse=True), '; clause of (b):', rl.clause_b(C, n)[0], '; |Z(C)| floating point', zf, ', exact', ze)
    assert zf == ze
