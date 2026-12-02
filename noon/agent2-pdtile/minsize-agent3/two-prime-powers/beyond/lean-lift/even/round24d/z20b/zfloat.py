"""Z20b: a second counter of |Z(C)|, of its own make: floating point.  A signing is bad at d iff sum eps_b exp(2 pi i b / d)
is 0 (the sum has integer coefficients, so it vanishes at one primitive d-th root iff at all); here: iff its absolute value
is below 1e-7 (a sum of twenty roots of unity that is not 0 is far larger than that for these moduli; a tolerance, not a proof).
Z(C): bad at some 3^j e (j >= 1, 3 not dividing e) and at no divisor of e.  All 2^20 signings by two halves.
Prints |Z(C)| and the numbers of signings by their LEAST witness divisor 3^j e.
usage: zfloat.py   (the multisets are in the program)"""
import numpy as np, cmath, math
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def bad_at(C, d):
    m = len(C); h = m // 2
    w = np.array([cmath.exp(2j * math.pi * (b % d) / d) for b in C])
    lo = np.arange(1 << h); hi = np.arange(1 << (m - h))
    slo = (1 - 2 * ((lo[:, None] >> np.arange(h)) & 1)) @ w[:h]
    shi = (1 - 2 * ((hi[:, None] >> np.arange(m - h)) & 1)) @ w[h:]
    return (np.abs(shi[:, None] + slo[None, :]) < 1e-7).ravel()
def zcount(C, n):
    bad = {d: bad_at(C, d) for d in divisors(n)}
    Z = np.zeros(1 << len(C), dtype=bool); first = {}
    for d in sorted(bad):
        j = 0; e = d
        while e % 3 == 0: e //= 3; j += 1
        if j == 0: continue
        ok = bad[d].copy()
        for g in divisors(e): ok &= ~bad[g]
        new = ok & ~Z
        if new.any(): first[d] = int(new.sum())
        Z |= ok
    return int(Z.sum()), first
def crt(res, mods):
    x, M = 0, 1
    for r, q in zip(res, mods):
        while x % q != r % q: x += M
        M *= q
    return x
F8B = [209, 209, 515, 640, 787, 915, 1045, 1082, 1450, 1482, 1698, 1698, 1717, 1833, 1833, 1855, 2002, 2122, 2819, 2819]
REC20 = [x for x in [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598] for _ in (0, 1)]
if __name__ == '__main__':
    M = []
    for lst in ((8, 4, 4, 4), (10, 4, 4, 2)):
        r5 = [k for k, s in enumerate(lst) for _ in range(s)]
        M.append(("Fact 8 (b) of Z20 with %s modulo 5" % (lst,), [crt([x % 81, x % 7, r], [81, 7, 5]) for x, r in zip(sorted(F8B), r5)], 2835, 31778))
    c16 = [x for x in REC20 if x % 3 == 0]; P = [x for x in REC20 if x % 3 == 1]; Q = [x for x in REC20 if x % 3 == 2]
    for dres, mod5, nm in (([0, 5, 10, 15, 20] * 2, 25, 'D = (2,2,2,2,2) modulo 25'), ([25 * x for x in range(5)] + [5 + 25 * x for x in range(5)], 125, 'D = (5,5) modulo 25, (1^5),(1^5) modulo 125')):
        r = list(dres) + [1, 2] + [3, 3, 3, 3]
        C = [crt([x % 81, x % 7, y], [81, 7, mod5]) for x, y in zip(c16, r)] + [crt([x % 81, x % 7, y], [81, 7, mod5]) for x, y in zip(P + Q, [1, 2, 1, 2])]
        M.append(("record20's residues modulo 81 and 7, (10,4,3,3) modulo 5, " + nm, C, 81 * 7 * mod5, 31792))
    d = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (5, 0), (10, 0), (15, 0), (20, 0)]
    f = [(1, 0)] * 3 + [(2, 3)] * 3 + [(3, 5)] * 4
    r3 = [0] * 10 + [0, 1, 2] + [0, 1, 2] + [0, 0, 0, 0]
    M.append(("D = (6,1,1,1,1) modulo 25 with seven classes modulo 7, Z_525", [crt([a, b[0], b[1]], [3, 25, 7]) for a, b in zip(r3, d + f)], 525, 22928))
    M.append(("record20 (section 36's record as a class)", REC20, 2835, 32256))
    for name, C, n, expect in M:
        z, first = zcount(C, n)
        print('%s: %s on Z_%d: |Z(C)| = %d (the exact counter had %d); by least witness divisor: %s' % (name, sorted(C), n, z, expect, first), flush=True)
        assert z == expect
