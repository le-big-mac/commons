r"""Referee's search among the LIFTS of the best multisets: B0 on Z_n0, and B = (b_i + n0 t_i) on Z_(n0 k).  Every lift
is bad wherever B0 is (the divisors of n0 see the same residues), so a lift has at least the count of B0; a lift of the
4046-multiset with more than 4046 would refute Theorem A14, a lift of a 4044-multiset with more than 4046 too.
The t_i are drawn from small pools (so that coincidences modulo the new prime powers occur), half of the time equal
within each pair of equal elements.  Count on the way: for every divisor d a random prime p = 1 mod d and g of order d modulo p; a signing bad at d has
sum eps_b g^b = 0 mod p (exact integers in float64); every lift whose count differs from the count of B0, and a sample
of the others, is recounted (exactly by rlib.count for moduli up to 6615, by three further primes beyond).
usage: lift.py SEED SECONDS"""
import sys, time, random
from collections import Counter
import numpy as np
import rlib

SEED = int(sys.argv[1]); SECS = float(sys.argv[2]); rng = random.Random(SEED)
A = rlib.signsf(14)
BASES = [('E2', [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], 945, [3, 5, 7, 11, 13]),
         ('E1', [19, 19, 28, 28, 51, 51, 56, 56, 112, 112, 115, 115, 118, 118], 135, [7, 7, 35, 49, 77, 11, 13, 5, 3, 91]),
         ('E1b', [10, 10, 25, 40, 73, 73, 82, 82, 99, 99, 104, 104, 106, 121], 135, [7, 7, 35, 49, 77, 11, 5]),
         ('brief', [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110], 135, [7, 7, 35, 49, 77, 11, 5])]
def is_prime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def prime_and_root(d):
    """a random prime p = 1 mod d below 2^45 and an element g of order exactly d modulo p"""
    if d == 1: return None
    qs = [q for q in (3, 5, 7, 11, 13) if d % q == 0]
    while True:
        p = 1 + d * rng.randrange((1 << 43) // d, (1 << 45) // d)
        if p % 2 == 0 or not is_prime(p): continue
        while True:
            g = pow(rng.randrange(2, p - 1), (p - 1) // d, p)
            if all(pow(g, d // q, p) != 1 for q in qs): return p, g
tabs = {}
def table(n, key=0):
    """for every divisor d > 1 of n: a prime p_d = 1 mod d and the powers g_d^b mod p_d.  A signing bad at d has
    sum eps_b g_d^b = 0 mod p_d (Phi_d(g_d) = 0 mod p_d); the converse fails only by chance (p_d random, about 2^44)."""
    if (n, key) not in tabs:
        divs = [d for d in rlib.divisors(n) if d > 1]; tab = np.zeros((n, len(divs)), dtype=np.float64); ps = np.zeros(len(divs))
        for k, d in enumerate(divs):
            p, g = prime_and_root(d); pw = [1] * d
            for j in range(1, d): pw[j] = pw[j - 1] * g % p
            tab[:, k] = np.array([float(pw[b % d]) for b in range(n)]); ps[k] = float(p)
        tabs[(n, key)] = (tab, ps)
    return tabs[(n, key)]
SUM0 = rlib.signs(14).sum(axis=1) == 0
def hmask(B, n, key=0):
    tab, ps = table(n, key)
    return (np.fmod(A @ tab[B], ps[None, :]) == 0).any(axis=1) | SUM0
def hcount(B, n): return 2 * int(hmask(B, n).sum())
def recount(B, n):
    """exact by rlib.count for n up to 6615; beyond, the signings found bad with three further independent primes each"""
    if n <= 6615: return rlib.count(B, n)
    m = hmask(B, n, 1) & hmask(B, n, 2) & hmask(B, n, 3)
    return 2 * int(m.sum())
t0 = time.time(); res = Counter(); exact_checked = 0; exact_diff = 0; above = []
while time.time() - t0 < SECS:
    name, B0, n0, ks = rng.choice(BASES); k = rng.choice(ks); n = n0 * k
    base = {'E2': 4046, 'E1': 4044, 'E1b': 4044, 'brief': 4038}[name]
    for _ in range(300):
        s = rng.choice([1, 2, 2, 3, 3, 4, 5, 7, k]); pool = [rng.randrange(k) for _ in range(s)]
        t = [rng.choice(pool) for _ in range(14)]
        if rng.random() < 0.5:
            for i in range(1, 14):
                if B0[i] == B0[i - 1]: t[i] = t[i - 1]
        B = [b + n0 * ti for b, ti in zip(B0, t)]
        c = hcount(B, n); res[(name, n, c)] += 1
        if c > 4046 or c < base or rng.random() < 0.003:
            e = recount(B, n); exact_checked += 1
            if e != c: exact_diff += 1; print('HASH AND EXACT DIFFER', name, n, B, c, e, flush=True)
            if e > 4046: above.append((name, n, B, e)); print('REFUTATION CANDIDATE: Z_%d %s has %d' % (n, B, e), flush=True)
        if time.time() - t0 > SECS: break
print('seed %d: lifts counted %d, recounted exactly %d (hash and exact differ: %d), above 4046: %d, seconds %d'
      % (SEED, sum(res.values()), exact_checked, exact_diff, len(above), time.time() - t0))
by = {}
for (name, n, c), v in sorted(res.items()): by.setdefault((name, n), []).append('%d: %d' % (c, v))
for (name, n), v in by.items(): print('   lifts of %s to Z_%d (count: lifts): %s' % (name, n, ', '.join(v)))
