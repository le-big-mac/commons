# Brute-force check of the statements of sec-slices.tex and sec-one.tex as written there,
# by all signings, on small random cases.  Exact integer arithmetic.
import itertools, random, sys
from math import comb

def polydivmod_monic(a, b):
    a = a[:]
    db = len(b) - 1
    q = [0] * max(1, len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
    return q, a[:db]

CYC = {}
def cyc(d):
    if d in CYC:
        return CYC[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            num, r = polydivmod_monic(num, cyc(e))
            assert not any(r)
            while len(num) > 1 and num[-1] == 0:
                num.pop()
    CYC[d] = num
    return num

def divides(d, coeffs):
    b = cyc(d)
    if len(coeffs) < len(b):
        return not any(coeffs)
    _, r = polydivmod_monic(coeffs, b)
    return not any(r)

def vp(p, d):
    v = 0
    while d % p == 0:
        d //= p
        v += 1
    return v

def primes_of(d):
    ps, q = [], 2
    while d > 1:
        if d % q == 0:
            ps.append(q)
            while d % q == 0:
                d //= q
        q += 1
    return ps

def live(e, p, i):
    L = p ** (i - 1)
    M = p ** i
    occ = set(x % M for x in e)
    return any(all((c + t * L) in occ for t in range(p)) for c in range(L))

def rank(e, p, i):
    return sum(1 for j in range(1, i + 1) if live(e, p, j))

def mu(t):
    return max([(p - 1) * vp(p, t) for p in primes_of(t)], default=0)

def flat(e, d):
    r = 1
    for p in primes_of(d):
        r *= p ** rank(e, p, vp(p, d))
    return r

def run(n, m, trials, rng):
    divs = [d for d in range(1, n + 1) if n % d == 0]
    stats = 0
    for _ in range(trials):
        style = rng.random()
        if style < 0.4:
            e = [rng.randrange(n) for _ in range(m)]
        elif style < 0.7:
            base = rng.sample(range(n), min(n, rng.randint(1, 3)))
            e = [rng.choice(base) for _ in range(m)]
        else:
            # arbitrary exponents, not reduced modulo n
            e = [rng.randrange(3 * n) for _ in range(m)]
        deg = max(e) if e else 0
        bad = {d: set() for d in divs}
        signings = list(itertools.product((1, -1), repeat=m))
        for eps in signings:
            co = [0] * (deg + 1)
            for k in range(m):
                co[e[k]] += eps[k]
            for d in divs:
                if divides(d, co):
                    bad[d].add(eps)
        # only residues modulo n matter
        if style >= 0.7:
            e2 = [x % n for x in e]
            for eps in signings[: 16]:
                co = [0] * n
                for k in range(m):
                    co[e2[k]] += eps[k]
                for d in divs:
                    assert divides(d, co) == (eps in bad[d])
        Dstar = [d for d in divs if d > 1 and all(live(e, p, vp(p, d)) for p in primes_of(d))]
        # Lemma aux:one
        assert len(bad[1]) == (comb(m, m // 2) if m % 2 == 0 else 0)
        # descent
        allbad = set().union(*bad.values())
        cover = set(bad[1]).union(*[bad[d] for d in Dstar]) if Dstar else set(bad[1])
        assert allbad == cover, ("descent", n, e)
        # classes
        if m >= 1:
            for p in primes_of(n):
                for j in range(0, vp(p, n) + 2):
                    Nj = len(set(x % p ** j for x in e))
                    assert Nj >= (p - 1) * rank(e, p, j) + 1
                    assert (p - 1) * rank(e, p, j) + 1 <= m
        # step-down
        for d in divs:
            for p in primes_of(d):
                i = vp(p, d)
                if not live(e, p, i):
                    assert bad[d] <= bad[d // p], ("stepdown", n, e, d, p)
        # flat injective
        fl = [flat(e, d) for d in Dstar]
        assert len(set(fl)) == len(fl)
        for d in Dstar:
            f = flat(e, d)
            assert f > 1 and primes_of(f) == primes_of(d)
            M_ = mu(f)
            assert M_ == max((p - 1) * rank(e, p, vp(p, d)) for p in primes_of(d))
            b = len(bad[d])
            # pivots (b)
            assert M_ <= m - 1
            assert b * 2 ** M_ <= 2 ** m, ("pivots b", n, e, d)
            # prime 3
            if f == 3 and m >= 7:
                assert b * 16 <= 3 * 2 ** m, ("three", n, e, d)
            # corollary
            assert b * b * m * 4 ** (M_ - 1) <= (M_ + 1) * 4 ** m, ("cor", n, e, d)
            stats += 1
        # pivots (a) and pieces, for every d = p^i d' with level i of p live
        for d in divs:
            for p in primes_of(d):
                i = vp(p, d)
                if live(e, p, i):
                    b = len(bad[d])
                    assert b * 2 ** ((p - 1) * rank(e, p, i)) <= 2 ** m, ("pivots a", n, e, d, p)
                    L = p ** (i - 1)
                    Mm = p ** i
                    cells = {}
                    for x in e:
                        cells.setdefault(x % L, []).append(x % Mm)
                    K = len(cells)
                    N = K + p - 1
                    assert N >= 2
                    ok = False
                    # the piece structure: any full cell c0 may be chosen; the statement only asserts existence
                    for c0, members in cells.items():
                        if len(set(members)) == p:
                            sizes = [len(v) for c, v in cells.items() if c != c0]
                            sizes += [members.count(c0 + t * L) for t in range(p)]
                            assert len(sizes) == N and sum(sizes) == m and min(sizes) >= 1
                            s = max(sizes)
                            assert s <= m <= s * N
                            # the proof gives the bound for every full cell
                            assert b * 2 ** (N - 2) <= comb(s, s // 2) * 2 ** (m - s), ("pieces", n, e, d, p, c0)
                            ok = True
                    assert ok
        # two factors, odd d, every residue x
        for d in divs:
            if d % 2 == 1:
                for x in range(d):
                    a = sum(1 for y in e if y % d == x)
                    assert len(bad[d]) <= comb(a, a // 2) * comb(m - a, (m - a) // 2), ("two", n, e, d, x)
    return stats

if __name__ == "__main__":
    rng = random.Random(20261128)
    total = 0
    cases = 0
    for n, ms, trials in [(9, range(0, 10), 40), (27, range(1, 10), 30), (15, range(1, 10), 30),
                          (45, range(1, 10), 25), (12, range(1, 9), 25), (18, range(1, 9), 25),
                          (8, range(1, 9), 20), (36, range(1, 9), 15), (25, range(1, 10), 15),
                          (75, range(5, 10), 10), (81, range(3, 10), 15), (3, range(7, 12), 10)]:
        for m in ms:
            total += run(n, m, trials, rng)
            cases += trials
    print("cases (a case is one family of exponents with one n):", cases)
    print("pairs (case, d in D*) checked for pivots (b), the prime 3 and the corollary:", total)
    print("no failure")
