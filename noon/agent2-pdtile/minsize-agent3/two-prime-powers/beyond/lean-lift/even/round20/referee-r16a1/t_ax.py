# Lemma U18 (IV): A_X on Z_5005, counted from the definition by rc.py; and a self-test of rc.py against a slow direct count.
import sys, itertools
import numpy as np
import rc

def slow_total(B, n):
    """all signings, every divisor, exact integer vectors modulo Phi_d: no screen"""
    m = len(B); tot = 0
    Rs = {d: np.stack([rc.redrow(d, b) for b in B]) for d in rc.divisors(n) if d > 1}
    for eps in itertools.product((1, -1), repeat=m):
        e = np.array(eps, dtype=np.int64)
        bad = (e.sum() == 0) or any(not (e @ R).any() for R in Rs.values())
        tot += bad
    return tot

# self-test: small multisets, against the slow count
import random
rng = random.Random(5)
ntest = 0
for n in (15, 21, 35, 45, 63, 75, 105, 77, 175):
    for _ in range(6):
        m = rng.choice((6, 8, 9, 10))
        base = [rng.randrange(n) for _ in range(m // 2)]
        B = base + [rng.choice(base) if rng.random() < .5 else rng.randrange(n) for _ in range(m - m // 2)]
        a = rc.total_bad(B, n); b = slow_total(B, n)
        assert a == b, (n, B, a, b)
        ntest += 1
print("self-test: rc.total_bad equals the slow direct count on", ntest, "multisets")
# a known value: the brief's best sixteen? skip; a known small value: beta(8) = 39/128 on some multiset is not needed here.

AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
n = 5005
print("A_X residues (mod 5, 7, 11, 13):", [(b % 5, b % 7, b % 11, b % 13) for b in AX])
ds, M, S = rc.masks(AX, n)
m = len(AX)
def idx_of(signs):
    assert signs[0] == 1
    return sum(1 << (k - 1) for k in range(1, m) if signs[k] == -1)
def where(i):
    return [d for j, d in enumerate(ds) if (int(M[i]) >> j) & 1]
eta = [1] * 12 + [-1] * 6
print("signing + on the first twelve, - on the last six: sum", sum(eta), "bad exactly at", where(idx_of(eta)))
print("signing with eighteen equal signs: sum 18, bad exactly at", where(0))
prime3 = [j for j, d in enumerate(ds) if d % 3 != 0 and d > 1]
mask3 = sum(1 << j for j in prime3)
NP = np.nonzero(((M & mask3) != 0) & (S != 0))[0]
print("|N'(A_X)| =", 2 * len(NP), "; total bad signings", 2 * int((M != 0).sum()), "of", 2**m)
def minimal(dl):
    return [d for d in dl if not any(e != d and d % e == 0 for e in dl)]
exc = 0; lst = []
for i in NP:
    D = where(int(i)); Mi = minimal(D)
    lst.append((int(S[i]), D))
    if len(Mi) >= 2: exc += 1
print("Exc(A_X): ", 2 * exc, "signings; by signing (half): (sum, D):", sorted(lst))
