# Theorem J at the sizes 26 to 38, by exact counts "by values" (role J).
# A multiset with few distinct elements: the signed mask depends only on the sum of the signs on each distinct element,
# so the signings are counted by the tuples of these sums, each tuple with its number of signings (a product of
# binomial coefficients).  Every tuple, every divisor; integers only.  (For m <= 16 the same counter is compared with
# the listing of all signings: the first lines of the output.)
# usage: python -B jbig.py SEED RANDOMCOUNT
import sys, random, time
from math import comb
import numpy as np
from jlib import divisors, powvecs, prime_to_3_part, M, bad_by_divisor

A_NUM = 9271
B_NUM = 1182175
S6 = 10 ** 6


def count_by_values(vals, mults, n):
    """returns (Nprime, nbad) for the multiset with the distinct elements vals of Z_n and their multiplicities"""
    assert len(set(v % n for v in vals)) == len(vals)
    rngs = [np.arange(-mu, mu + 1, 2, dtype=np.int64) for mu in mults]
    wts = [np.array([comb(mu, (mu + int(s)) // 2) for s in rg], dtype=np.int64) for mu, rg in zip(mults, rngs)]
    grids = np.meshgrid(*rngs, indexing='ij')
    sums = np.stack([g.ravel() for g in grids], axis=1)
    wg = np.meshgrid(*wts, indexing='ij')
    W = np.ones(sums.shape[0], dtype=np.int64)
    for g in wg:
        W = W * g.ravel()
    assert int(W.sum()) == 1 << sum(mults)
    L = prime_to_3_part(n)
    bad = {}
    for d in divisors(n):
        V = powvecs(d)[[v % d for v in vals]]
        bd = np.empty(sums.shape[0], dtype=bool)
        for a in range(0, sums.shape[0], 200000):
            bd[a:a + 200000] = ~np.any(sums[a:a + 200000] @ V, axis=1)
        bad[d] = bd
    Nm = np.zeros(sums.shape[0], dtype=bool)
    for d in divisors(L):
        Nm |= bad[d]
    Nprime = int(W[Nm & ~bad[1]].sum())
    al = np.zeros(sums.shape[0], dtype=bool)
    for d in divisors(n):
        al |= bad[d]
    return Nprime, int(W[al].sum())


def listing(vals, mults, n):
    B = [v for v, mu in zip(vals, mults) for _ in range(mu)]
    m = len(B)
    bad = bad_by_divisor(B, n)
    L = prime_to_3_part(n)
    Nm = np.zeros(1 << m, dtype=bool)
    for d in divisors(L):
        Nm |= bad[d]
    al = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        al |= bad[d]
    return int(np.count_nonzero(Nm & ~bad[1])), int(np.count_nonzero(al))


def ppart(n, p):
    q = 1
    while n % (q * p) == 0:
        q *= p
    return q


def check(label, vals, mults, n, res, fails):
    m = sum(mults)
    assert m % 2 == 0
    Nprime, nbad = count_by_values(vals, mults, n)
    L = prime_to_3_part(n)
    cls = {}
    for v, mu in zip(vals, mults):
        cls[v % L] = cls.get(v % L, 0) + mu
    for x, h in cls.items():
        if not Nprime * (1 << h) * S6 < A_NUM * M(h) * (1 << m):
            fails.append(('A', label, n, vals, mults, x, h, Nprime))
    for v, g in zip(vals, mults):
        if not nbad * (1 << g) * S6 < B_NUM * M(g) * (1 << m):
            fails.append(('E', label, n, vals, mults, v, g, nbad))
    h = max(cls.values())
    g = max(mults)
    rA = Nprime * (1 << h) * S6 / (A_NUM * M(h) * (1 << m))
    rE = nbad * (1 << g) * S6 / (B_NUM * M(g) * (1 << m))
    res.append((m, label, n, h, Nprime, rA, Nprime / comb(m, m // 2), Nprime * 10 ** 7 / (46355 * (1 << m)), g, nbad, rE,
                nbad * nbad * m / float(1 << (2 * m))))


def designed(m):
    """designed multisets of m elements: (label, vals, mults, n)"""
    out = []
    # heavy element beside pairs for 5 (depth 1), on Z_5 and with the heavy class spread on Z_15
    h = m - 8
    out.append(('h copies + pairs for 5, Z_5', [3, 4, 0, 1, 2], [h, 2, 2, 2, 2], 5))
    out.append(('heavy class of 5 spread on Z_15 + pairs for 5', [3, 8, 13, 4, 0, 1, 2], [h - 2 * (h // 3), h // 3, h // 3, 2, 2, 2, 2], 15))
    # depth 2 on Z_25
    h = m - 16
    out.append(('h copies + pairs for 5, two levels, Z_25', [7, 12, 17, 22, 2, 8, 9, 10, 11], [h, 2, 2, 2, 2, 2, 2, 2, 2], 25))
    # fours in the first layer of 5
    out.append(('h copies + fours for 5, Z_5', [0, 1, 2, 3, 4], [m - 16, 4, 4, 4, 4], 5))
    # pairs for 5 and pairs for 7 on Z_35
    h = m - 20
    out.append(('h copies + pairs for 5 and for 7, Z_35', [1] + [(1 + 7 * i) % 35 for i in range(1, 5)] + [(1 + 5 * j) % 35 for j in range(1, 7)], [h] + [2] * 10, 35))
    h = m - 16
    out.append(('heavy class of 25 spread on Z_75 + pairs for 5, two levels', [7, 32, 12, 17, 22, 2, 8, 9, 10, 11], [h - h // 2, h // 2, 2, 2, 2, 2, 2, 2, 2, 2], 75))
    # pairs for 7
    out.append(('h copies + pairs for 7, Z_7', [0, 1, 2, 3, 4, 5, 6], [m - 12] + [2] * 6, 7))
    # even lists modulo 5, as balanced as possible, and the neighbours
    base = (m // 5) // 2 * 2
    rest = m - 5 * base
    lists = set()
    for a in range(-2, 5, 2):
        for b in range(-2, 5, 2):
            for c in range(-2, 5, 2):
                for d in range(-2, 5, 2):
                    e = rest - a - b - c - d
                    s = tuple(sorted((base + a, base + b, base + c, base + d, base + e), reverse=True))
                    if min(s) >= 2 and max(s) - min(s) <= 4:
                        lists.add(s)
    for s in sorted(lists):
        out.append(('even lists modulo 5: %s' % (s,), [0, 1, 2, 3, 4], list(s), 5))
    # even lists modulo 7, balanced
    base = (m // 7) // 2 * 2
    s = [base] * 7
    i = 0
    while sum(s) < m:
        s[i] += 2
        i += 1
    out.append(('even lists modulo 7: %s' % (tuple(s),), list(range(7)), s, 7))
    # share: heavy element beside pairs along the 3-chain (two and three levels) and beside one pair for 3 and 5
    out.append(('h copies + pairs along the 3-chain, two levels, Z_9', [4, 5, 6, 7, 1], [m - 8, 2, 2, 2, 2], 9))
    out.append(('h copies + pairs along the 3-chain, three levels, Z_27', [4, 5, 6, 7, 10, 13, 22], [m - 12, 2, 2, 2, 2, 2, 2], 27))
    out.append(('h copies + pairs for 3 and pairs for 5, Z_15', [2, 7, 12, 5, 8, 11, 14], [m - 12, 2, 2, 2, 2, 2, 2], 15))
    return out


def main():
    seed = int(sys.argv[1])
    rc = int(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    # the counter by values against the listing of all signings, m <= 16
    agree = 0
    for _ in range(60):
        n = rng.choice([5, 15, 25, 35, 45, 75, 105])
        k = rng.randrange(2, 7)
        vals = rng.sample(range(n), min(k, n))
        mults = [rng.randrange(1, 4) for _ in vals]
        while sum(mults) > 16:
            mults[rng.randrange(len(mults))] = 1
        a = count_by_values(vals, mults, n)
        b = listing(vals, mults, n)
        assert a == b, (vals, mults, n, a, b)
        agree += 1
    for m in (10, 12, 14, 16):
        for label, vals, mults, n in designed(m):
            if min(mults) >= 1:
                a = count_by_values(vals, mults, n)
                b = listing(vals, mults, n)
                assert a == b, (label, m, a, b)
                agree += 1
    print('the counter by values agrees with the listing of all signings on %d multisets of at most 16 elements' % agree)
    res = []
    fails = []
    nd = 0
    nr = 0
    for m in range(26, 39, 2):
        for label, vals, mults, n in designed(m):
            assert min(mults) >= 1 and sum(mults) == m, (label, m, mults)
            check(label, vals, mults, n, res, fails)
            nd += 1
        # random multisets on few values, even multiplicities and any multiplicities
        for _ in range(rc):
            n = rng.choice([5, 25, 35, 15, 75, 105, 175, 7, 49])
            k = rng.randrange(3, 9)
            vals = rng.sample(range(n), min(k, n))
            ev = rng.random() < 0.7
            mults = [2 if ev else 1] * len(vals)
            while sum(mults) < m:
                mults[rng.randrange(len(mults))] += 2 if ev else 1
            if sum(mults) != m:
                continue
            tup = 1
            for mu in mults:
                tup *= mu + 1
            if tup > 1500000:
                continue
            check('random on %d values%s' % (len(vals), ', even multiplicities' if ev else ''), vals, mults, n, res, fails)
            nr += 1
        print('m = %d done, %.0f s' % (m, time.time() - t0), flush=True)
    print('designed multisets: %d, random multisets on few values: %d' % (nd, nr))
    print("m | multiset | n | h (largest class mod L) | N' | N'/(0.009271 c_h 2^m) | N'/C(m,m/2) | N'/(0.0046355 2^m) | g (largest multiplicity) | bad | bad/(1.182175 c_g 2^m) | (bad/2^m)^2 m")
    for r in res:
        if not r[1].startswith('random'):
            print('%d | %s | %d | %d | %d | %.4f | %.5f | %.4f | %d | %d | %.4f | %.4f' % r)
    for m in range(26, 39, 2):
        rr = [r for r in res if r[0] == m]
        ra = max(rr, key=lambda r: r[5])
        rs = max(rr, key=lambda r: r[7])
        re_ = max(rr, key=lambda r: r[10])
        npos = sum(1 for r in rr if r[1].startswith('random') and r[4] > 0)
        print("m = %d: %d multisets (random ones with N' > 0: %d); largest N'/(0.009271 c_h 2^m) = %.4f (%s, n = %d); largest N'/(0.0046355 2^m) = %.4f (%s), there N'/C(m,m/2) = %.5f; largest bad/(1.182175 c_g 2^m) = %.4f (%s)" % (
            m, len(rr), npos, ra[5], ra[1], ra[2], rs[7], rs[1], rs[6], re_[10], re_[1]))
    print('FAILURES: %d' % len(fails))
    for f in fails[:30]:
        print('  ', f)
    print('%.0f s' % (time.time() - t0))


main()
