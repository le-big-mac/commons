# Sanity tests of the statements of sec-two.tex on small cases (exact integer arithmetic, all signings).
import itertools, random, sys
from fractions import Fraction as Fr
random.seed(5)

def polydivmod_monic(a, b, mod=None):
    a = a[:]
    db = len(b) - 1
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if mod: c %= mod
        if c:
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
                if mod: a[i - db + j] %= mod
    r = a[:db]
    if mod: r = [x % mod for x in r]
    return r
def polydiv_exact(a, b):
    a = a[:]; db = len(b) - 1; q = [0] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]; q[i - db] = c
        for j in range(db + 1): a[i - db + j] -= c * b[j]
    assert not any(a)
    return q
_phi = {}
def Phi(d):
    if d not in _phi:
        p = [-1] + [0] * (d - 1) + [1]
        for c in range(1, d):
            if d % c == 0: p = polydiv_exact(p, Phi(c))
        _phi[d] = p
    return _phi[d]
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def mask(e, eps, n=None):
    deg = max(e) if n is None else n - 1
    s = [0] * (deg + 1)
    for ek, s_k in zip(e, eps):
        s[ek if n is None else ek % n] += s_k
    return s
def bad_at(e, eps, d):          # Phi_d | S_eps over Z   (reduce exponents mod d: X^d = 1 mod Phi_d)
    s = mask(e, eps, d)
    if d == 1: return sum(s) == 0
    return not any(polydivmod_monic(s + [0] * (len(Phi(d))), Phi(d)))
def bad3_at(e, eps, d):         # Phi_d | S_eps modulo 3 (3 does not divide d)
    assert d % 3
    s = mask(e, eps, d)
    return not any(polydivmod_monic(s + [0] * (len(Phi(d))), Phi(d), 3))
def v(p, t):
    k = 0
    while t % p == 0: t //= p; k += 1
    return k
def primes_of(t): return [p for p in range(2, t + 1) if t % p == 0 and all(p % q for q in range(2, p))]
def live(e, p, i):
    occ = {x % p**i for x in e}
    return any(all((c + t * p**(i - 1)) in occ for t in range(p)) for c in range(p**(i - 1)))
def rank(e, p, i): return sum(1 for j in range(1, i + 1) if live(e, p, j))
def Dstar(e, n): return [d for d in divisors(n) if d > 1 and all(live(e, p, v(p, d)) for p in primes_of(d))]
def flat(e, d):
    r = 1
    for p in primes_of(d): r *= p ** rank(e, p, v(p, d))
    return r
def mu(t): return max([(p - 1) * v(p, t) for p in primes_of(t)], default=0)
def signings(m): return list(itertools.product((1, -1), repeat=m))

tests = 0
# 1. Theorem B with the term |G|; Theorem A; shares
for n in [2, 4, 6, 8, 10, 12, 18, 20, 24, 30, 36, 40]:
    K = v(2, n); n1 = n // 2**K
    for m in range(1, 7):
        for _ in range(25 if m > 2 else 60):
            e = [random.randrange(n) for _ in range(m)]
            sg = signings(m)
            badn = [eps for eps in sg if any(bad_at(e, eps, d) for d in divisors(n))]
            badn1 = [eps for eps in sg if any(bad_at(e, eps, d) for d in divisors(n1))]
            G = 0
            for eps in sg:
                ok = False
                for c in divisors(n1):
                    if all(bad_at([ek for ek in e if ek % 2**K == r] or [0, 0],
                                  [s for ek, s in zip(e, eps) if ek % 2**K == r] or [1, -1], c)
                           for r in range(2**K)):
                        ok = True; break
                G += ok
            assert len(badn) <= 2 * len(badn1) - G, (n, e)
            exc = (m == 2 and (e[0] - e[1]) % 2**K != 0)
            assert (len(badn) == 2**m) == exc, (n, e)
            good = Fr(2**m - len(badn), 2**m)
            if m == 3: assert good >= Fr(1, 2)
            if m == 4: assert good >= Fr(1, 4)
            if m >= 5: assert good > Fr(1, 16)
            tests += 1
print("Theorem B with |G|, Theorem A (a),(b),(c): ok on", tests, "multisets")

# 2. the statements modulo 3
tests = 0
for n in [5, 7, 10, 14, 20, 25, 28, 35, 50, 70]:
    K = v(2, n); N = n // 2**K
    for m in range(3, 9):
        for trial in range(12):
            if trial % 3 == 0 and m >= 5:   # structured: a full set of residues modulo a prime of N
                p = primes_of(N)[0]
                e = [(t * (n // p) + random.randrange(p) * p * 0) % n for t in range(p)] + [random.randrange(n) for _ in range(m - p)] if m >= p else [random.randrange(n) for _ in range(m)]
            else:
                e = [random.randrange(n) for _ in range(m)]
            m_ = len(e); sg = signings(m_)
            D = Dstar(e, N)
            b3 = {d: {eps for eps in sg if bad3_at(e, eps, d)} for d in divisors(n)}
            T = (2**m_ + 2 * (-1)**m_) // 3
            assert len(b3[1]) == T
            # (i) descent
            for j in range(K + 1):
                for t in divisors(N):
                    for eps in b3[2**j * t]:
                        assert eps in b3[2**j] or any(eps in b3[2**j * t2] for t2 in D), (n, e, j, t)
            # (ii) pivots and m >= 5
            for t in D:
                assert len(b3[t]) * 2**mu(flat(e, t)) <= 2**m_ and m_ >= 5, (n, e, t)
            assert len({flat(e, t) for t in D}) == len(D)
            # ladder
            for t in divisors(N):
                lad = set().union(*[b3[2**j * t] for j in range(K + 1)])
                assert len(lad) <= 2 * len(b3[t])
            allbad3 = set().union(*b3.values())
            assert len(allbad3) <= 2 * T + 2 * sum(len(b3[t]) for t in D)
            assert len(allbad3) < 2**m_
            # step-down and flatness consequences: 3-bad at p^i d with level i not live => 3-bad at p^(i-1) d
            for d in divisors(n):
                for p in primes_of(d):
                    i = v(p, d)
                    if not live(e, p, i):
                        assert b3[d] <= b3[d // p], (n, e, d, p)
                    else:
                        assert len(b3[d]) * 2**((p - 1) * rank(e, p, i)) <= 2**m_, (n, e, d, p)
            tests += 1
print("modulo 3 (count, descent, pivots, ladder, step-down): ok on", tests, "multisets")
# lemma mod3: bad at 3^i d  =>  3-bad at d
tests = 0
for n in [6, 9, 12, 18, 30, 36, 45]:
    for m in range(2, 8):
        for _ in range(15):
            e = [random.randrange(n) for _ in range(m)]
            for eps in signings(m):
                for d in divisors(n):
                    if bad_at(e, eps, d):
                        d1 = d
                        while d1 % 3 == 0: d1 //= 3
                        assert bad3_at(e, eps, d1)
            tests += 1
print("reduction modulo 3: ok on", tests, "multisets")

# 3. the lift of the corollary, built as in the proof
tests = 0
for N in [1, 2, 3, 4, 6, 9, 10, 12, 15, 20, 30]:
    K = v(2, N); N1 = N // 2**K
    for m in range(1, 7):
        for _ in range(20):
            b = [random.randrange(N) for _ in range(m)]
            r0 = b[0] % 2**K
            A = [k for k in range(m) if b[k] % 2**K == r0]
            good = None
            for eps in signings(len(A)):
                if not any(bad_at([b[k] for k in A], eps, c) for c in divisors(N1)):
                    good = eps; break
            assert good is not None
            epsA = dict(zip(A, good))
            y = []
            for k in range(m):
                lifts = sorted([b[k], b[k] + N], key=lambda x: x % 2**(K + 1))
                assert lifts[0] % 2**(K + 1) < 2**K <= lifts[1] % 2**(K + 1)
                y.append(lifts[1] if epsA.get(k, 1) == -1 else lifts[0])
            plus = [1] * m
            for d in divisors(2 * N):
                if N % d: assert not bad_at(y, plus, d), (N, b, y, d)
                else: assert bad_at(y, plus, d) == bad_at(b, plus, d)
            tests += 1
print("lifting: ok on", tests, "multisets")
# remark: {0,1,2} on Z_12 and {0,0,0,1} on Z_2
for e, n, share in [([0, 1, 2], 12, Fr(1, 2)), ([0, 0, 0, 1], 2, Fr(1, 4))]:
    sg = signings(len(e))
    g = sum(1 for eps in sg if not any(bad_at(e, eps, d) for d in divisors(n)))
    assert Fr(g, len(sg)) == share
print("attained shares ok")
