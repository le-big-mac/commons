# What Statement 6 (iii) takes: the least K with W_K + 7.7*2^(-K/3) <= 0.1901091160; keys of the listing; equality cases.
import json
from fractions import Fraction as Fr
from math import comb
from refcore import primes_from5, tally_dp, keys_of
KW = 400
w = [0] * (KW + 3)
for q, s, one, multi in tally_dp(primes_from5(KW + 2), lambda q: KW - q + 1):
    for cnt, mu in ((one, False), (multi, True)):
        if cnt:
            k, need = keys_of(q, s, mu)
            if k <= KW: w[k] += cnt
def tail(K):
    c = [Fr(1), Fr(7937006, 10 ** 7), Fr(6299606, 10 ** 7)][K % 3]
    return Fr(77, 10) * c / 2 ** (K // 3)
WK = Fr(0); first = None
for K in range(1, KW + 1):
    WK += Fr(w[K], 2 ** (K - 1))
    if first is None and WK + tail(K) <= Fr(1901091160, 10 ** 10): first = K
    if K in (100, 153, 154, 155, 156):
        v = WK + tail(K)
        print(f"K = {K}: W_K + 7.7*2^(-K/3) = {float(v):.13f}; <= 0.1901091160: {v <= Fr(1901091160, 10**10)}")
print(f"least K with W_K + 7.7*2^(-K/3) <= 0.1901091160: {first}")
J = json.load(open('list-100.json'))
for T in (44, 60, 72, 100):
    keys = 0; n = 0
    for k, c in J['tally'].items():
        kk, need = (int(x) for x in k.split(','))
        kap = kk if kk % 2 == 0 else kk - 1
        if kap <= T: keys += 1; n += c
    print(f"my listing, kappa <= {T}: {n} patterns, {keys} keys (kappa+, need)")
# (B3): where the bounds are equalities
def M(r): return comb(r, r // 2)
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def E(x, y, z):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-min(x, y, z), min(x, y, z) + 1) if (x + s) % 2 == 0 and s != 0)
eqo = [(x, y, z) for x in range(1, 40, 2) for y in range(1, 40, 2) for z in range(1, 40, 2) if E(x, y, z) == M(x) * Z(y + z)]
print(f"(B3) (c), odd sizes to 39: equality in {len(eqo)} ordered triples; all of them have x = 1 or min(y, z) = 1: {all(x == 1 or min(y, z) == 1 for x, y, z in eqo)}; every triple with x = 1 or min(y, z) = 1 is one: {len(eqo) == sum(1 for x in range(1, 40, 2) for y in range(1, 40, 2) for z in range(1, 40, 2) if x == 1 or min(y, z) == 1)}")
eqe = [(x, y, z) for x in range(2, 41, 2) for y in range(2, 41, 2) for z in range(2, 41, 2) if E(x, y, z) == comb(x, x // 2 + 1) * (Z(y + z) - Z(y) * Z(z))]
print(f"(B3) (b), even sizes to 40: equality with the finer bound in {len(eqe)} ordered triples; all of them have x = 2 or min(y, z) = 2: {all(x == 2 or min(y, z) == 2 for x, y, z in eqe)}")
