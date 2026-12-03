# Test of Theorem J by exact counts: every signing, every divisor (role J).
# usage: python -B jtest.py SEED COUNT M [M ...]
#   COUNT = number of multisets per (family, modulus, m)
# For each multiset B of m elements on Z_n it counts, from the definition (jlib.bad_by_divisor):
#   Nprime = #{signings with sum != 0 that are bad at some e | L},  L = part of n prime to 3
#   nbad   = #{signings bad at some d | n}
# and asserts (a failure is recorded and printed, the run goes on; the last line says how many):
#  (A)  even m: Nprime * 2^h * 10^6 < 9271 * M(h) * 2^m            for EVERY occupied class modulo L (h its size)
#  (B)  Nprime == sum over the signings of D' of sum_{v in V minus v_1} #{h signs with sum v}   (largest class; the identity)
#  (C)  even m: Nprime <= M(h) * sum over the signings of D' of #{v in V minus v_1, v = r mod 2}  (= c_h (K_same(D')-1) 2^m)
#  (D)  even m: K_same(D') - 1 < 0.009271, D' on Z_L (Theorem V (a) on the decorations met)
#  (E)  even m: nbad * 2^h * 10^6 < 1182175 * M(h) * 2^m           for EVERY distinct element (h its multiplicity)
#  (F)  nbad == sum over the signings of D'' of sum_{v in V} #{h signs with sum v}    (element of largest multiplicity, on Z_n)
#  (G)  even m: K_same(D'') - 1 <= 0.182174603146 (Theorem V (b) on the decorations met)
# For odd m only (B) and (F) are asserted; the number of multisets at which (A) or (E) WOULD fail is printed
# (the theorem is for even m; this shows that the parity is needed).
import sys, random, time
import numpy as np
from jlib import divisors, bad_by_divisor, prime_to_3_part, decoration_values, new_values, weight_table, M, signs

A_NUM = 9271            # 0.009271 * 10^6
B_NUM = 1182175         # 1.182175 * 10^6
KB_NUM = 182174603146   # 0.182174603146 * 10^12
S6 = 10 ** 6


def in_class(rng, n, q, c):
    return (c % q) + q * rng.randrange(n // q)


def ppart(n, p):
    q = 1
    while n % (q * p) == 0:
        q *= p
    return q


def families(rng, n, m):
    """yield (label, B) for one modulus n and one m"""
    L = prime_to_3_part(n)
    yield 'random multiset', [rng.randrange(n) for _ in range(m)]
    if m % 2 == 0:
        A = [rng.randrange(n) for _ in range(m // 2)]
        yield 'random doubled multiset (every element twice)', A + A
    if n >= m:
        yield 'random set (no repeated element)', rng.sample(range(n), m)
    if L > 1:
        # heavy class modulo L, not at 0; when 3 | n it is spread over several elements of Z_n
        x = rng.randrange(1, L)
        h = rng.randrange(m // 2, m - 1)
        H = [in_class(rng, n, L, x) for _ in range(h)]
        rest = []
        while len(rest) < m - h:
            y = rng.randrange(n)
            if y % L != x:
                rest.append(y)
        yield 'heavy class mod L (not at 0), others random', H + rest
        # heavy class with a first layer of a prime p | L around it: k elements in each class x + i (mod p), i != 0
        for p in (5, 7):
            if L % p == 0:
                for k in (1, 2, 3):
                    r = k * (p - 1)
                    if r <= m - 1:
                        h = m - r
                        x = rng.randrange(1, L)
                        H = [in_class(rng, n, L, x) for _ in range(h)]
                        if rng.random() < 0.5:
                            u = n // ppart(n, p)
                            rest = [(H[0] + i * u) % n for i in range(1, p) for _ in range(k)]
                            kind = 'clean'
                        else:
                            rest = [in_class(rng, n, p, x + i) for i in range(1, p) for _ in range(k)]
                            kind = 'random lifts'
                        yield 'heavy class + layer of %d, %d in each class, %s' % (p, k, kind), H + rest
        # balanced lists: every class modulo p occupied, even sizes
        for p in (5, 7):
            if L % p == 0 and m % 2 == 0 and m >= 2 * p:
                sizes = [2] * p
                for _ in range((m - 2 * p) // 2):
                    sizes[rng.randrange(p)] += 2
                B = [in_class(rng, n, p, c) for c in range(p) for _ in range(sizes[c])]
                yield 'even lists modulo %d (random lifts)' % p, B
                x = rng.randrange(n)
                u = n // ppart(n, p)
                B = [(x + c * u) % n for c in range(p) for _ in range(sizes[c])]
                yield 'even lists modulo %d (clean)' % p, B
        if L % 35 == 0 and m - 10 >= 1:
            # ten single elements around x: one in each nonzero class modulo 5 and modulo 7
            x = rng.randrange(1, n)
            u5 = n // ppart(n, 5)
            u7 = n // ppart(n, 7)
            B = [x] * (m - 10) + [(x + i * u5) % n for i in range(1, 5)] + [(x + j * u7) % n for j in range(1, 7)]
            yield 'heavy element + single elements for 5 and 7', B
    # heavy element (multiplicity h) not at 0
    x = rng.randrange(1, n)
    h = rng.randrange(m // 2, m - 1)
    yield 'heavy element (not at 0), others random', [x] * h + [rng.randrange(n) for _ in range(m - h)]
    for p in (3, 5, 7):
        if n % p == 0:
            for k in (1, 2, 3, 4):
                r = k * (p - 1)
                if r <= m - 1:
                    u = n // ppart(n, p)
                    x = rng.randrange(1, n)
                    yield 'heavy element + layer of %d, %d in each class' % (p, k), \
                        [x] * (m - r) + [(x + i * u) % n for i in range(1, p) for _ in range(k)]
    if n % 9 == 0 and m >= 9:
        # pairs along the 3-chain, two levels
        x = rng.randrange(1, n)
        u = n // ppart(n, 3)
        B = [x] * (m - 8) + [(x + i * u) % n for i in (1, 2) for _ in range(2)] + [(x + 3 * i * u) % n for i in (1, 2) for _ in range(2)]
        yield 'heavy element + pairs along the 3-chain, two levels', B


class Stats:
    def __init__(self):
        self.n = 0
        self.pos = 0          # multisets with Nprime > 0
        self.maxA = (0.0, None)
        self.maxE = (0.0, None)
        self.maxK = 0.0
        self.maxK2 = 0.0
        self.eqC = 0          # equality in (C) with Nprime > 0
        self.oddA = 0
        self.oddE = 0


def check(B, n, st, fails, label, floatcheck):
    m = len(B)
    bad = bad_by_divisor(B, n)
    if floatcheck:
        S = signs(m)
        for d in divisors(n):
            z = np.exp(2j * np.pi * np.array([b % d for b in B]) / d)
            fb = np.abs(S @ z) < 1e-7
            if not np.array_equal(fb, bad[d]):
                fails.append(('FLOAT', label, n, B, d))
    L = prime_to_3_part(n)
    Nmask = np.zeros(1 << m, dtype=bool)
    for d in divisors(L):
        Nmask |= bad[d]
    Nprime = int(np.count_nonzero(Nmask & ~bad[1]))
    allbad = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        allbad |= bad[d]
    nbad = int(np.count_nonzero(allbad))
    even = (m % 2 == 0)
    st.n += 1
    if Nprime > 0:
        st.pos += 1
    # classes modulo L
    cls = {}
    for b in B:
        cls[b % L] = cls.get(b % L, 0) + 1
    wouldA = False
    for x, h in cls.items():
        okA = Nprime * (1 << h) * S6 < A_NUM * M(h) * (1 << m)
        if not okA:
            if even:
                fails.append(('A', label, n, B, x, h, Nprime))
            wouldA = True
    if not even and wouldA:
        st.oddA += 1
    x, h = max(cls.items(), key=lambda t: (t[1], -t[0]))
    if even:
        ratio = Nprime * (1 << h) * S6 / (A_NUM * M(h) * (1 << m))
        if ratio > st.maxA[0]:
            st.maxA = (ratio, (n, sorted(B), h, Nprime))
    # the decoration modulo L beside the largest class
    Dp = [(b - x) % L for b in B if b % L != x]
    r = m - h
    divs, ex, va = decoration_values(Dp, L)
    new = new_values(divs, ex, va)
    w = weight_table(h, r)
    pred = 0
    same = 0
    for j in range(1, len(divs)):
        vals = va[j][new[j]]
        pred += int(w[vals + r].sum())
        same += int(np.count_nonzero((vals - r) % 2 == 0))
    if pred != Nprime:
        fails.append(('B', label, n, B, x, h, Nprime, pred))
    if even:
        if not Nprime <= M(h) * same:
            fails.append(('C', label, n, B, x, h, Nprime, same))
        if Nprime > 0 and Nprime == M(h) * same:
            st.eqC += 1
        if not same * S6 < A_NUM * (1 << r):
            fails.append(('D', label, n, B, x, h, same, r))
        st.maxK = max(st.maxK, same / (1 << r))
    # elements with their multiplicities, on Z_n
    mult = {}
    for b in B:
        mult[b % n] = mult.get(b % n, 0) + 1
    wouldE = False
    for y, g in mult.items():
        okE = nbad * (1 << g) * S6 < B_NUM * M(g) * (1 << m)
        if not okE:
            if even:
                fails.append(('E', label, n, B, y, g, nbad))
            wouldE = True
    if not even and wouldE:
        st.oddE += 1
    y, g = max(mult.items(), key=lambda t: (t[1], -t[0]))
    if even:
        ratio = nbad * (1 << g) * S6 / (B_NUM * M(g) * (1 << m))
        if ratio > st.maxE[0]:
            st.maxE = (ratio, (n, sorted(B), g, nbad))
    D2 = [(b - y) % n for b in B if b % n != y]
    r2 = m - g
    divs2, ex2, va2 = decoration_values(D2, n)
    new2 = new_values(divs2, ex2, va2)
    w2 = weight_table(g, r2)
    pred2 = int(w2[va2[0] + r2].sum())
    same2 = 0
    for j in range(1, len(divs2)):
        vals = va2[j][new2[j]]
        pred2 += int(w2[vals + r2].sum())
        same2 += int(np.count_nonzero((vals - r2) % 2 == 0))
    if pred2 != nbad:
        fails.append(('F', label, n, B, y, g, nbad, pred2))
    if even:
        if not same2 * 10 ** 12 <= KB_NUM * (1 << r2):
            fails.append(('G', label, n, B, y, g, same2, r2))
        st.maxK2 = max(st.maxK2, same2 / (1 << r2))


def main():
    seed = int(sys.argv[1])
    count = int(sys.argv[2])
    ms = [int(a) for a in sys.argv[3:]]
    moduli = [5, 7, 15, 21, 25, 35, 45, 49, 55, 65, 75, 105, 175]
    rng = random.Random(seed)
    t0 = time.time()
    fails = []
    stats = {}
    k = 0
    for m in ms:
        for n in moduli:
            for _ in range(count):
                for label, B in families(rng, n, m):
                    assert len(B) == m, (label, n, m, B)
                    key = (m, label.split(',')[0] if label.startswith('heavy class + layer') or label.startswith('heavy element + layer') else label)
                    st = stats.setdefault(key, Stats())
                    k += 1
                    check(B, n, st, fails, label, floatcheck=(k % 10 == 0))
        print('m = %d done, %d multisets so far, %.0f s' % (m, k, time.time() - t0), flush=True)
    print('seed %d, count %d, sizes %s, moduli %s' % (seed, count, ms, moduli))
    print('m | family | multisets | with N\' > 0 | equality in (C) with N\' > 0 | largest N\'/(0.009271 c_h 2^m) (largest class) | largest bad/(1.182175 c_h 2^m) (largest multiplicity) | largest K_same(D\')-1 | largest K_same(D\'\')-1 | odd m: (A) would fail | odd m: (E) would fail')
    tot = 0
    totpos = 0
    for key in sorted(stats):
        st = stats[key]
        tot += st.n
        totpos += st.pos
        print('%d | %s | %d | %d | %d | %.4f | %.4f | %.6f | %.6f | %d | %d' % (key[0], key[1], st.n, st.pos, st.eqC, st.maxA[0], st.maxE[0], st.maxK, st.maxK2, st.oddA, st.oddE))
    for m in ms:
        if m % 2 == 0:
            bestA = max((stats[key].maxA for key in stats if key[0] == m), key=lambda t: t[0])
            bestE = max((stats[key].maxE for key in stats if key[0] == m), key=lambda t: t[0])
            print('m = %d: largest ratio in (A): %.4f at (n, B, h, N\') = %s' % (m, bestA[0], bestA[1]))
            print('m = %d: largest ratio in (E): %.4f at (n, B, h, bad) = %s' % (m, bestE[0], bestE[1]))
    print('multisets: %d; with N\' > 0: %d; float cross-checks of the counter: every tenth multiset' % (tot, totpos))
    print('FAILURES: %d' % len(fails))
    for f in fails[:40]:
        print('  ', f)
    print('%.0f s' % (time.time() - t0))


main()
