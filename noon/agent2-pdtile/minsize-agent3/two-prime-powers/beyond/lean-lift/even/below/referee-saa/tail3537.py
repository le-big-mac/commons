# tail3537.py -- second look.  (1) The patterns (sets of primes >= 5 with ranks) with N(d*) = 35, 37, 39, 41 by a
# plain list of my own: G, P, and the least number of elements 2(G - 1) + P of Proposition A7 (0).
# (2) cnt(N) without 3 for 35 <= N <= 61 by root/one's product formula, against the list for 35..41, and
#     the sum of cnt(N) 2^-(N-2).
# (3) Proposition A7 (0), k >= G, as a count of structure (no signings): random multisets on moduli with
#     two and three primes and several live levels, every fully live divisor.
import sys, random, time
from fractions import Fraction as F

t0 = time.time()


def is_prime(n):
    return n >= 2 and all(n % q for q in range(2, int(n ** 0.5) + 1))


def patterns_with_N(N, pmin=5):
    """all patterns with primes >= pmin and N(d*) = G + P - 1 = N, as tuples of (prime, rank)"""
    out = []
    for P in range(pmin, N + 1):
        if not is_prime(P):
            continue
        g = N - P + 1
        if g < 1:
            continue
        smaller = [q for q in range(pmin, P) if is_prime(q)]

        def ranks(q):
            return [j for j in range(1, g + 1) if 1 + (j - 1) * (q - 1) <= g]

        def rec(i, cur, mx):
            if i == len(smaller):
                for j in ranks(P):
                    if max(mx, 1 + (j - 1) * (P - 1)) == g:
                        out.append(tuple(cur + [(P, j)]))
                return
            rec(i + 1, cur, mx)
            for j in ranks(smaller[i]):
                rec(i + 1, cur + [(smaller[i], j)], max(mx, 1 + (j - 1) * (smaller[i] - 1)))

        rec(0, [], 0)
    return out


def G_of(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat)


listed = {}
for N in (35, 37, 39, 41):
    pats = patterns_with_N(N)
    listed[N] = len(pats)
    by = {}
    for pat in pats:
        G = G_of(pat)
        P = max(p for p, j in pat)
        assert G + P - 1 == N and G % 2 == 1
        key = (P, G)
        cur = by.setdefault(key, [0, 0, 0, 0])
        cur[0] += 1
        cur[1] += (len(pat) == 1)
        cur[2] += (len(pat) == 2)
        cur[3] += (len(pat) >= 3)
    least = min(2 * (G - 1) + P for (P, G) in by)
    print('N(d*) = %d: %d patterns without 3 (prime powers %d, two primes %d, three or more %d)'
          % (N, len(pats), sum(v[1] for v in by.values()), sum(v[2] for v in by.values()), sum(v[3] for v in by.values())))
    print('   P, G, patterns, 2(G-1)+P, least even number of elements:')
    for (P, G) in sorted(by):
        need = 2 * (G - 1) + P
        print('   %3d %3d %6d %4d %4d' % (P, G, by[(P, G)][0], need, need + need % 2))
    print('   least 2(G-1)+P: %d, so the least even number of elements is %d; taken by' % (least, least + least % 2),
          [pat for pat in pats if 2 * (G_of(pat) - 1) + max(p for p, j in pat) == least][:12])
    assert least >= 37
allm = []
for N in (35, 37, 39, 41):
    for pat in patterns_with_N(N):
        allm.append(2 * (G_of(pat) - 1) + max(p for p, j in pat))
print('asserted: no pattern with N = 35, 37, 39, 41 has 2(G-1)+P <= 36; the number with 2(G-1)+P <= 38:', sum(1 for x in allm if x <= 38))


# (2) the product formula of root/one, without 3
def J(q, g):
    return 1 + (g - 1) // (q - 1)


def upto(P, g, pmin=5):
    """patterns with largest prime P and G <= g"""
    if g < 1:
        return 0
    v = J(P, g)
    for q in range(pmin, P):
        if is_prime(q):
            v *= 1 + J(q, g)
    return v


def cnt(N, pmin=5):
    tot = 0
    for P in range(pmin, N + 1):
        if is_prime(P):
            g = N - P + 1
            tot += upto(P, g, pmin) - upto(P, g - 1, pmin)
    return tot


for N in (35, 37, 39, 41):
    assert cnt(N) == listed[N], (N, cnt(N), listed[N])
print('cnt(N) without 3 by the product formula equals my list at N = 35, 37, 39, 41 (asserted):', [listed[N] for N in (35, 37, 39, 41)])
s5 = sum(F(cnt(N), 2 ** (N - 2)) for N in range(35, 62, 2))
s3 = sum(F(cnt(N, 3), 2 ** (N - 2)) for N in range(35, 62, 2))
print('sum over 35 <= N <= 61 (odd N) of cnt(N) 2^-(N-2): without 3: %.4e ; with 3: %.4e' % (float(s5), float(s3)))
assert all(cnt(N) == 0 and cnt(N, 3) == 0 for N in range(34, 62, 2))
s5b = sum(F(cnt(N), 2 ** (N - 2)) for N in range(63, 302, 2))
s3b = sum(F(cnt(N, 3), 2 ** (N - 2)) for N in range(63, 302, 2))
print('sum over 63 <= N <= 301: without 3: %.2e ; with 3: %.2e' % (float(s5b), float(s3b)))


# (3) k >= G for every fully live divisor (structure only)
def primes_of(n):
    out = []
    p = 2
    while n > 1:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    return out


def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def cells_of(B, d):
    g = 1
    for p in primes_of(d):
        g *= p
    d0 = d // g
    cells = {}
    for b in B:
        c = b % d0
        cells.setdefault(c, []).append(((b % d) - c) // d0)
    return cells


def fully_live(B, d):
    cells = cells_of(B, d)
    return all(any(len(set(k % p for k in pl)) == p for pl in cells.values()) for p in primes_of(d))


def level_live(B, p, i):
    cl = {}
    for b in B:
        cl.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
    return any(len(s) == p for s in cl.values())


rng = random.Random(77)
stats = dict(multisets=0, fl=0, fl_two_primes=0, fl_three_primes=0, fl_rank_above_1=0, fl_two_primes_rank_above_1=0, equal=0, fails=0)
maxrank = 0
mods = [1225, 875, 6125, 13475, 175, 245, 2695, 4375, 1715]
budget = 60.0
while time.time() - t0 < budget:
    n = rng.choice(mods)
    ps = primes_of(n)
    # digits: for every prime power a random set of allowed residues, so that several levels are live
    allowed = {}
    for p in ps:
        q = p ** vp(n, p)
        size = rng.choice([p, p + 2, 2 * p, 3 * p, q // 2, q])
        size = max(2, min(q, size))
        if rng.random() < 0.5:
            base = rng.sample(range(q), size)
        else:   # a union of whole classes modulo a lower power, then thinned
            low = p ** rng.randrange(0, vp(n, p))
            cls = rng.sample(range(low), max(1, min(low, rng.choice([1, 2, 3, p]))))
            base = [x for x in range(q) if x % low in cls]
            if len(base) > size and rng.random() < 0.5:
                base = rng.sample(base, size)
        allowed[p] = base
    m = rng.choice([20, 30, 40, 60, 90, 150])
    B = []
    for _ in range(m):
        res = {p: rng.choice(allowed[p]) for p in ps}
        b = next(y for y in range(n) if all(y % (p ** vp(n, p)) == res[p] for p in ps)) if n <= 2000 else None
        if b is None:
            # Chinese remainder by search over one prime power at a time
            y, mod = 0, 1
            for p in ps:
                q = p ** vp(n, p)
                while y % q != res[p]:
                    y += mod
                mod *= q
            b = y
        B.append(b)
    stats['multisets'] += 1
    for d in range(2, n + 1):
        if n % d or not fully_live(B, d):
            continue
        pd = primes_of(d)
        ranks = []
        for p in pd:
            a = vp(d, p)
            assert level_live(B, p, a), ('a fully live d whose level is not live', B, n, d, p)
            ranks.append(sum(1 for i in range(1, a + 1) if level_live(B, p, i)))
        G = max(1 + (j - 1) * (p - 1) for p, j in zip(pd, ranks))
        k = len(cells_of(B, d))
        stats['fl'] += 1
        stats['fl_two_primes'] += (len(pd) == 2)
        stats['fl_three_primes'] += (len(pd) >= 3)
        stats['fl_rank_above_1'] += (max(ranks) > 1)
        stats['fl_two_primes_rank_above_1'] += (len(pd) >= 2 and max(ranks) > 1)
        maxrank = max(maxrank, max(ranks))
        stats['equal'] += (k == G)
        if k < G:
            stats['fails'] += 1
            print('FAIL k < G', n, d, k, G, sorted(B))
print('Proposition A7 (0), k >= G, structure only:', stats, ' largest rank met:', maxrank)
print('done %.1f s' % (time.time() - t0))
