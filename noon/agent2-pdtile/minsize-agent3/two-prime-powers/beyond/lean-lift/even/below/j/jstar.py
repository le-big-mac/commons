# Test of Remark R (the modulus L* = lcm of the fully live divisors prime to 3), by exact counts over all signings.
# usage: python -B jstar.py SEED COUNT M [M ...]
# "cell", "p-full", "fully live" as quarter/two/result.md, part 1, defines them:
#   g = rad(d), d_0 = d/g; a cell of d = a nonempty class of B modulo d_0; for b in the cell of c: k_b = (b - c)/d_0 mod g;
#   the cell is p-full if the k_b take every residue modulo p; d > 1 is fully live if for every prime p | d some cell is p-full.
# Asserted for every multiset (even m):
#  (R1) the signings of N'(B) are exactly the signings with sum != 0 that are bad at some FULLY LIVE divisor of L
#  (R2) N'(B) = {sum != 0, bad at some d | L*}
#  (R3) Nprime * 2^h * 10^6 < 9271 * M(h) * 2^m for every occupied class modulo L* (h its size)
import sys, random, time
from math import gcd
import numpy as np
from jlib import divisors, bad_by_divisor, prime_to_3_part, M

A_NUM = 9271
S6 = 10 ** 6


def primes_of(d):
    return [p for p in range(2, d + 1) if d % p == 0 and all(p % q for q in range(2, p))]


def fully_live(B, n, d):
    ps = primes_of(d)
    g = 1
    for p in ps:
        g *= p
    d0 = d // g
    cells = {}
    for b in B:
        cells.setdefault(b % d0, []).append(b % d)
    for p in ps:
        if not any(len(set(((b - c) // d0) % p for b in els)) == p for c, els in cells.items()):
            return False
    return True


def in_class(rng, n, q, c):
    return (c % q) + q * rng.randrange(n // q)


def gen(rng, n, m):
    L = prime_to_3_part(n)
    yield 'random multiset', [rng.randrange(n) for _ in range(m)]
    for p in (5, 7):
        if L % p == 0 and m >= 2 * p:
            sizes = [2] * p
            for _ in range((m - 2 * p) // 2):
                sizes[rng.randrange(p)] += 2
            yield 'even lists modulo %d, random lifts' % p, [in_class(rng, n, p, c) for c in range(p) for _ in range(sizes[c])]
    if L % 5 == 0 and m >= 9:
        x = rng.randrange(n)
        yield 'class of 5 with random lifts + pairs in the four other classes modulo 5', \
            [in_class(rng, n, 5, x) for _ in range(m - 8)] + [in_class(rng, n, 5, x + i) for i in range(1, 5) for _ in range(2)]
    if L % 25 == 0 and m >= 10:
        # second level of 5: one class modulo 5 holds everything, pairs in its five classes modulo 25
        x = rng.randrange(n)
        sizes = [2] * 5
        for _ in range((m - 10) // 2):
            sizes[rng.randrange(5)] += 2
        yield 'even lists at the second level of 5, random lifts', [in_class(rng, n, 25, x + 5 * c) for c in range(5) for _ in range(sizes[c])]


def main():
    seed = int(sys.argv[1])
    count = int(sys.argv[2])
    ms = [int(a) for a in sys.argv[3:]]
    moduli = [35, 55, 65, 105, 175, 385, 275, 25, 75]
    rng = random.Random(seed)
    t0 = time.time()
    fails = []
    st = {}
    for m in ms:
        assert m % 2 == 0
        for n in moduli:
            L = prime_to_3_part(n)
            for _ in range(count):
                for label, B in gen(rng, n, m):
                    assert len(B) == m
                    bad = bad_by_divisor(B, n)
                    Nm = np.zeros(1 << m, dtype=bool)
                    for d in divisors(L):
                        Nm |= bad[d]
                    Nm &= ~bad[1]
                    Nprime = int(np.count_nonzero(Nm))
                    fl = [d for d in divisors(L) if d > 1 and fully_live(B, n, d)]
                    Ls = 1
                    for d in fl:
                        Ls = Ls * d // gcd(Ls, d)
                    F = np.zeros(1 << m, dtype=bool)
                    for d in fl:
                        F |= bad[d]
                    F &= ~bad[1]
                    if not np.array_equal(F, Nm):
                        fails.append(('R1', label, n, B, fl))
                    G = np.zeros(1 << m, dtype=bool)
                    for d in divisors(Ls):
                        G |= bad[d]
                    G &= ~bad[1]
                    if not np.array_equal(G, Nm):
                        fails.append(('R2', label, n, B, Ls))
                    cls = {}
                    for b in B:
                        cls[b % Ls] = cls.get(b % Ls, 0) + 1
                    for x, h in cls.items():
                        if not Nprime * (1 << h) * S6 < A_NUM * M(h) * (1 << m):
                            fails.append(('R3', label, n, B, Ls, x, h, Nprime))
                    hs = max(cls.values())
                    cl = {}
                    for b in B:
                        cl[b % L] = cl.get(b % L, 0) + 1
                    h = max(cl.values())
                    s = st.setdefault((m, label), [0, 0, 0, 0, 0.0, 0.0, None])
                    s[0] += 1
                    s[1] += Nprime > 0
                    s[2] += Ls < L
                    s[3] += hs > h
                    s[4] = max(s[4], Nprime * (1 << h) * S6 / (A_NUM * M(h) * (1 << m)))
                    r = Nprime * (1 << hs) * S6 / (A_NUM * M(hs) * (1 << m))
                    if r > s[5]:
                        s[5] = r
                        s[6] = (n, Ls, sorted(B), h, hs, Nprime)
        print('m = %d done, %.0f s' % (m, time.time() - t0), flush=True)
    print('seed %d, count %d, sizes %s, moduli %s' % (seed, count, ms, moduli))
    print("m | family | multisets | with N' > 0 | with L* < L | with a larger largest class modulo L* | largest N'/(0.009271 c_h 2^m), h modulo L | the same with h* modulo L*")
    for key in sorted(st):
        s = st[key]
        print('%d | %s | %d | %d | %d | %d | %.4f | %.4f' % (key[0], key[1], s[0], s[1], s[2], s[3], s[4], s[5]))
    best = max(st.values(), key=lambda s: s[5])
    print('largest ratio with L*: %.4f at (n, L*, B, h, h*, N\') = %s' % (best[5], best[6]))
    print('multisets: %d' % sum(s[0] for s in st.values()))
    print('FAILURES: %d' % len(fails))
    for f in fails[:30]:
        print('  ', f)
    print('%.0f s' % (time.time() - t0))


main()
