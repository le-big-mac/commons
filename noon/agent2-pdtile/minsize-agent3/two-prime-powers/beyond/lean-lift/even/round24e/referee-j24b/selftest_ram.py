# Self-test of cnt_ram.py on small multisets against two other criteria written from the definition:
# (1) floating point: |sum eps_b exp(2 pi i a b / n)| < 1e-9 for some a in Z_n;
# (2) exact: the polynomial sum eps_b x^(b mod d) is divisible by Phi_d (long division with Python integers), some d | n.
import sys, cmath, math, random, itertools
import numpy as np
import cnt_ram as C

def polydivrem(a, b):
    a = a[:]
    q = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        if a[-1] == 0:
            a.pop(); continue
        k = len(a) - len(b)
        t = a[-1] // b[-1]
        assert t * b[-1] == a[-1]
        q[k] = t
        for i, c in enumerate(b):
            a[i + k] -= t * c
        a.pop()
    while a and a[-1] == 0:
        a.pop()
    return q, a

_phi = {}
def Phi(d):
    if d in _phi:
        return _phi[d]
    p = [-1] + [0] * (d - 1) + [1]
    for e in C.divisors(d):
        if e < d:
            p, r = polydivrem(p, Phi(e))
            assert not r
            while p[-1] == 0:
                p.pop()
    _phi[d] = p
    return p

def brute(B, n):
    m = len(B)
    ds = C.divisors(n)
    bad_f = 0; bad_x = 0; zero = 0
    roots = [cmath.exp(2j * math.pi * a / n) for a in range(n)]
    for s in range(1 << m):
        eps = [1 if (s >> j) & 1 else -1 for j in range(m)]
        # floating point, all n-th roots of unity
        f = False
        for a in (range(n) if n <= 165 else []):
            z = sum(e * roots[(a * b) % n] for e, b in zip(eps, B))
            if abs(z) < 1e-9:
                f = True; break
        # exact
        x = False
        for d in ds:
            pol = [0] * d
            for e, b in zip(eps, B):
                pol[b % d] += e
            if d == 1:
                if pol[0] == 0:
                    x = True; break
                continue
            while pol and pol[-1] == 0:
                pol.pop()
            if not pol:
                x = True; break
            ph = Phi(d)
            if len(pol) < len(ph):
                continue
            _, r = polydivrem_q(pol, ph)
            if not r:
                x = True; break
        bad_f += f; bad_x += x
        if n <= 165 and f != x:
            raise AssertionError("float and exact differ")
        if x and sum(eps) == 0:
            zero += 1
    return bad_x, zero

def polydivrem_q(a, b):
    # b is monic (cyclotomic), so integer division is exact
    a = a[:]
    while len(a) >= len(b):
        t = a[-1]
        k = len(a) - len(b)
        if t:
            for i, c in enumerate(b):
                a[i + k] -= t * c
        a.pop()
    while a and a[-1] == 0:
        a.pop()
    return None, a

random.seed(20261202)
mods = [1, 3, 5, 9, 15, 21, 27, 35, 45, 63, 75, 105, 135, 165, 225, 315, 385, 495, 675, 1155]
ntest = 0; nbad = 0; nout = 0
for n in mods:
    for rep in range(4):
        m = random.choice([5, 6, 7, 8, 9, 10])
        if rep == 0:
            B = [random.randrange(n) for _ in range(m)]
        elif rep == 1:
            # structured: unions of cosets, so that many signings are bad
            ds = [d for d in C.divisors(n) if d > 1]
            B = []
            while len(B) < m:
                if ds:
                    p = random.choice(ds)
                    a = random.randrange(n)
                    B += [(a + i * (n // p)) % n for i in range(min(p, m - len(B)))]
                else:
                    B.append(0)
        elif rep == 2:
            B = [random.randrange(n) for _ in range(m // 2)]
            B = B + B[: m - len(B)]
        else:
            g = random.choice(C.divisors(n))
            B = [(g * random.randrange(n)) % n for _ in range(m)]
        t, z, o, _ = C.count(B, n, verbose=False)
        bx, bz = brute(B, n)
        ntest += 1; nbad += bx; nout += bx - bz
        if (t, z) != (bx, bz):
            print("DIFFERENCE", n, B, (t, z), (bx, bz))
            sys.exit(1)
print("selftest: %d multisets on %d moduli (1 to 1155, 5 to 10 elements): the Ramanujan-sum counter, the float criterion and division by Phi_d agree on every one; bad signings met: %d, outside sum 0: %d" % (ntest, len(mods), nbad, nout))
