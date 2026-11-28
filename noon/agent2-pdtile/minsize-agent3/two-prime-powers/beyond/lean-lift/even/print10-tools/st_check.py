# Exact test of statement (ST): reads no download.  One thread, small memory.
# For random multisets D modulo L (odd, squarefree) with a set QQ of primes having "singles",
# and ALL sign vectors, compare "Q_eps(zeta) rational" (exactly: remainder mod Phi_d is constant)
# with conditions (i), (ii), and compare the value with Q_eps(1) - sum s_p p.
import random, itertools, sys
from math import gcd

def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r

def polydivexact(a, b):  # a / b, both integer lists low->high, b monic, exact
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = a[i + len(b) - 1]
        q[i] = c
        if c:
            for j, y in enumerate(b):
                a[i + j] -= c * y
    assert all(x == 0 for x in a)
    return q

def cyclo(n, cache={}):
    if n in cache:
        return cache[n]
    p = [-1] + [0] * (n - 1) + [1]  # x^n - 1
    for d in range(1, n):
        if n % d == 0:
            p = polydivexact(p, cyclo(d))
    cache[n] = p
    return p

def rem(a, b):  # remainder of a mod monic b
    a = a[:]
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1]
        if c:
            for j, y in enumerate(b):
                a[i + j] -= c * y
    return a[:len(b) - 1]

def crt(res, primes, L):
    for x in range(L):
        if all(x % p == r for p, r in zip(primes, res)):
            return x

def make(L, primes, rng):
    QQ = [p for p in primes if rng.random() < 0.8]
    if not QQ:
        QQ = [rng.choice(primes)]
    slots = {p: list(range(1, p)) for p in QQ}
    for p in QQ:
        rng.shuffle(slots[p])
    D = []
    while any(slots[p] for p in QQ):
        res = []
        used = False
        for p in primes:
            if p in QQ:
                if slots[p] and (rng.random() < 0.6):
                    res.append(slots[p].pop()); used = True
                else:
                    res.append(0)
            else:
                res.append(rng.randrange(p))
        if used:
            D.append(crt(res, primes, L))
    for _ in range(rng.randrange(0, 4)):  # extra elements, 0 modulo every prime of QQ
        res = [0 if p in QQ else rng.randrange(p) for p in primes]
        D.append(crt(res, primes, L))
    return QQ, D

def run(L, primes, trials, seed, maxsize):
    rng = random.Random(seed)
    cases = signings = rational = 0
    for _ in range(trials):
        QQ, D = make(L, primes, rng)
        if len(D) > maxsize:
            continue
        cases += 1
        for r in range(0, len(QQ) + 1):
            for T in itertools.combinations(QQ, r):
                d = 1
                for p in T:
                    d *= p
                phi = cyclo(d)
                singles = {p: [i for i, b in enumerate(D) if b % p != 0] for p in T}
                for p in T:
                    assert len(singles[p]) == p - 1
                shared = any(set(singles[p]) & set(singles[q]) for p in T for q in T if p < q)
                for eps in itertools.product((1, -1), repeat=len(D)):
                    signings += 1
                    poly = [0] * d
                    for e, b in zip(eps, D):
                        poly[b % d] += e
                    rr = rem(poly + [0] * max(0, len(phi) - len(poly)), phi) if d > 1 else [sum(poly)]
                    is_rat = all(x == 0 for x in rr[1:])
                    flat = all(len({eps[i] for i in singles[p]}) == 1 for p in T)
                    pred = flat and not shared
                    if is_rat != pred:
                        print("MISMATCH", L, QQ, D, T, eps); sys.exit(1)
                    if is_rat:
                        rational += 1
                        val = rr[0]
                        want = sum(eps) - sum(eps[singles[p][0]] * p for p in T)
                        if val != want:
                            print("VALUE MISMATCH", L, QQ, D, T, eps, val, want); sys.exit(1)
    print(f"L={L}: {cases} multisets, {signings} (T, signing) pairs, {rational} rational, no mismatch")

if __name__ == "__main__":
    run(15, [3, 5], 60, 1, 12)
    run(21, [3, 7], 60, 2, 12)
    run(35, [5, 7], 40, 3, 13)
    run(105, [3, 5, 7], 60, 4, 13)
    run(165, [3, 5, 11], 30, 5, 14)
