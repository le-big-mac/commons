"""R20a: Lemma III+ against exact counts.  A class of eight and two classes of six on one modulus; the triples of bad
signings that are bad at one common divisor and not all three of sum 0 (R866's Lemma III866).  ASSERTED: at most 4544;
more than 4464 only if O is not empty for the three, the two classes of six have two different levels, and some signing of
O of the class of eight has a level below both; every signing of O of a class of six has one level, the same for all.
usage: t3.py seconds seed"""
import sys, time, random
import numpy as np
import rlib

def gen(k, base, lev, top, rnd, pforce=0.75):
    """k residues modulo 3^top that are congruent to base modulo 3^(lev-1)"""
    if k == 0:
        return []
    if lev > top:
        return [base] * k
    if k == 1 or rnd.random() > pforce:
        return gen(k, base + rnd.randrange(3) * 3 ** (lev - 1), lev + 1, top, rnd, pforce)
    # part k into three parts, many of them even
    while True:
        a = rnd.choice([0, 1, 2, 2, 2, 3, 4, 4, 6]); b = rnd.choice([0, 1, 2, 2, 2, 3, 4])
        c = k - a - b
        if c >= 0 and max(a, b, c) < k:
            break
    out = []
    for t, s in enumerate(rnd.sample([a, b, c], 3)):
        out += gen(s, base + t * 3 ** (lev - 1), lev + 1, top, rnd, pforce)
    return out

def bad_by_divisor(K, n):
    S = rlib.Sg(len(K))
    return {d: S.bad_at(K, d) for d in rlib.divisors(n)}

def analyse(K8, K1, K2, n):
    ds = rlib.divisors(n)
    info = []
    for K in (K8, K1, K2):
        sets = bad_by_divisor(K, n)
        N = 1 << len(K)
        sig = rlib.sigma_bits(np.arange(N), range(len(K)))
        M = np.zeros((len(ds), N), dtype=bool)
        for k, d in enumerate(ds):
            M[k, sets[d]] = True
        info.append((M, sig))
    (M8, s8), (M1, s1), (M2, s2) = info
    common = np.zeros((1 << 8, 1 << 6, 1 << 6), dtype=bool)
    for k in range(len(ds)):
        common |= M8[k][:, None, None] & M1[k][None, :, None] & M2[k][None, None, :]
    allzero = (s8 == 0)[:, None, None] & (s1 == 0)[None, :, None] & (s2 == 0)[None, None, :]
    T = int((common & ~allzero).sum())
    levels = []
    for (M, sig) in info:
        O = np.flatnonzero(M.any(axis=0) & (sig != 0))
        lv = []
        for s in O:
            vs = sorted(set(rlib.v(3, d) for k, d in enumerate(ds) if M[k, s]))
            lv.append(vs)
        levels.append(lv)
    return T, levels

if __name__ == '__main__':
    limit = float(sys.argv[1]); rnd = random.Random(int(sys.argv[2]))
    t0 = time.time(); cnt = 0; big = 0; best = 0; hist = {}
    while time.time() - t0 < limit:
        n, top = rnd.choice([(729, 6), (243, 5), (1215, 5), (2187, 7)])
        if rnd.random() < 0.5:
            # the record's kind: (4,2,2) and (2,2,2), (2,2,2) at chosen levels, pairs of equal elements below
            lv = [rnd.randrange(1, top + 1) for _ in range(3)]
            def cls(sizes, L):
                base = rnd.randrange(3 ** (L - 1)) if L > 1 else 0
                out = []
                for t, s in enumerate(sizes):
                    x = base + t * 3 ** (L - 1) + (rnd.randrange(3 ** (top - L)) * 3 ** L if top > L else 0)
                    out += [x] * s
                return out
            K8 = cls(rnd.choice([(4, 2, 2), (4, 2, 2), (6, 2, 0), (3, 3, 2), (2, 2, 4)]), lv[0])
            K1 = cls(rnd.choice([(2, 2, 2), (2, 2, 2), (4, 1, 1), (3, 3, 0)]), lv[1]); K2 = cls(rnd.choice([(2, 2, 2), (2, 2, 2), (4, 1, 1)]), lv[2])
        else:
            K8 = gen(8, 0, 1, top, rnd); K1 = gen(6, 0, 1, top, rnd); K2 = gen(6, 0, 1, top, rnd)
        if n == 1215:
            f = lambda K: [rlib_crt(x, rnd.choice([0, 0, 0, 1]), 243, 5) for x in K]
            def rlib_crt(a, b, m1, m2):
                return (a + m1 * (((b - a) * pow(m1, -1, m2)) % m2)) % (m1 * m2)
            K8, K1, K2 = f(K8), f(K1), f(K2)
        T, levels = analyse(K8, K1, K2, n)
        cnt += 1; best = max(best, T); hist[T] = hist.get(T, 0) + 1
        assert T <= 4544, (n, K8, K1, K2, T)
        for lv in levels[1:]:
            # Lemma L6: one common level for a class of six
            assert all(len(x) == 1 for x in lv) and len(set(x[0] for x in lv)) <= 1, (n, K8, K1, K2, lv)
        assert all(len(x) == 1 for x in levels[0]), 'Lemma L8: a level'
        if T > 4464:
            big += 1
            assert levels[0] and levels[1] and levels[2], (n, K8, K1, K2)
            b1, b2 = levels[1][0][0], levels[2][0][0]
            mC = min(x[0] for x in levels[0])
            assert b1 != b2 and mC < min(b1, b2), (n, K8, K1, K2, mC, b1, b2)
    top5 = sorted(hist.items(), reverse=True)[:6]
    print('RESULT: %d triples of classes (8, 6, 6) counted exactly; the largest number of triples %d; more than 4464 in %d of them, each with three levels m_C < b_1 != b_2; the largest values with their numbers: %s' % (cnt, best, big, top5))
