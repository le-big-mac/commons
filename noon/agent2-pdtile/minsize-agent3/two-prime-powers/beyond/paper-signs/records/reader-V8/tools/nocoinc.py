"""The family's value without coincidences, (prod(1+f_p) - prod(1-f_p))/2 over the odd primes, f_p = 2^-(p-2),
in exact fractions with the primes up to 199 (the tail beyond is below 2^-190), and its distance from the
enclosure of c*.  Also sigma for the first coincidence."""
from fractions import Fraction as Fr
ps = [p for p in range(3, 200, 2) if all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]
X = Fr(1); Y = Fr(1)
for p in ps:
    f = Fr(1, 2 ** (p - 2)); X *= 1 + f; Y *= 1 - f
v = (X - Y) / 2
def dec(x, d=24):
    n = int(x * 10 ** d); s = str(n).rjust(d + 1, '0'); return s[:-d] + '.' + s[-d:]
print("without coincidences (primes to 199):", dec(v))
c_lo = Fr(660887260980332245939973, 10 ** 24); c_hi = Fr(660887260980332245940468, 10 ** 24)
print("minus c*: between", float(v - c_hi), "and", float(v - c_lo))
# smallest sum with two representations as a sum of distinct odd primes
from itertools import combinations
small = [p for p in ps if p <= 31]
seen = {}
best = None
for k in range(1, 6):
    for S in combinations(small, k):
        s = sum(S)
        if s in seen and (best is None or s < best[0]):
            best = (s, seen[s], S)
        seen.setdefault(s, S)
print("least sum with two representations among subsets (size <= 5) of the odd primes to 31:", best)
