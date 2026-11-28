"""The counting step of Lemma Y+: over ALL families of blocks (rho_i, gamma_i) >= 0, rho_i + gamma_i >= 1, sum rho = p,
sum gamma = q, at least two blocks with rows and two with columns: the deficit (p-1)(q-1) + 3 - Phi, Phi = sum rho_i gamma_i + m,
is 0 exactly for the structures (I) = {(1,1), (p-1,q-1)} and (II) = {(1,0), (0,1), (p-1,q-1)}, and otherwise >= 3 (p, q >= 5).
Also P_n(w) <= 3/8 for n >= 2, w != 0, and <= 1/4 for even n >= 2, w != 0 (n <= 80)."""
import sys
from math import comb
from fractions import Fraction as Fr
def families(p, q, minblock=(0, 0)):
    """multisets of blocks in nondecreasing order"""
    if p == 0 and q == 0:
        yield []; return
    for a in range(minblock[0], p + 1):
        for b in range(q + 1):
            if a + b == 0 or (a, b) < minblock: continue
            for rest in families(p - a, q - b, (a, b)):
                yield [(a, b)] + rest
for p, q in ((5, 5), (5, 7), (7, 7), (5, 11), (7, 11), (5, 13)):
    n = 0; hist = {}; zero = set()
    for fam in families(p, q):
        if sum(1 for a, b in fam if a) < 2 or sum(1 for a, b in fam if b) < 2: continue
        n += 1
        d = (p - 1) * (q - 1) + 3 - (sum(a * b for a, b in fam) + len(fam))
        hist[d] = hist.get(d, 0) + 1
        if d == 0: zero.add(tuple(fam))
    ok = min(hist) == 0 and zero == {((1, 1), (p - 1, q - 1)), ((0, 1), (1, 0), (p - 1, q - 1))} and all(d == 0 or d >= 3 for d in hist)
    print(f'p, q = {p}, {q}: {n} families; deficit 0: {sorted(zero)}; smallest deficits {sorted(hist)[:4]}; claim holds: {ok}')
def P(n, w): return Fr(comb(n, (n + w) // 2), 2**n) if (n + w) % 2 == 0 and abs(w) <= n else Fr(0)
ok1 = all(P(n, w) <= Fr(3, 8) for n in range(2, 81) for w in range(-n, n + 1) if w != 0)
ok2 = all(P(n, w) <= Fr(1, 4) for n in range(2, 81, 2) for w in range(-n, n + 1) if w != 0)
ok3 = all(P(n, w) <= Fr(1, 2) for n in range(1, 81) for w in range(-n, n + 1))
print('P_n(w) <= 3/8 (n >= 2, w != 0):', ok1, '; <= 1/4 (n even, w != 0):', ok2, '; <= 1/2 (n >= 1):', ok3)
