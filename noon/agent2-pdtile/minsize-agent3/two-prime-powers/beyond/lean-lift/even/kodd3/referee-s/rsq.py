"""Referee: SQ (enclosure), SQ - G(S_7), K_fam(3..61), all in exact integers/fractions; decimals rounded outward by hand below."""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext, ROUND_FLOOR, ROUND_CEILING
import itertools
getcontext().prec = 60
def primes(lo, hi): return [p for p in range(lo, hi + 1) if p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))]
def f(p): return Fr(1, 2 ** (p - 2))
def dec(x, places, mode): return (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(10) ** -places, rounding=mode)
# SQ(S) = 1/2 + prod(1+f) - 1 - (1/2) e_2
def SQ(S):
    pr = Fr(1); s1 = Fr(0); s2 = Fr(0)
    for p in S: pr *= 1 + f(p); s1 += f(p); s2 += f(p) ** 2
    return Fr(1, 2) + pr - 1 - (s1 * s1 - s2) / 4
N = 97; S = primes(5, N); lo = SQ(S)
pr = Fr(1)
for p in S: pr *= 1 + f(p)
t = Fr(4, 3) * Fr(1, 2 ** (N + 2 - 2))             # sum of f_q over the odd q >= N+2
# every pattern with a prime > N: at most prod_{p<=N}(1+f_p) * (prod_{q>N}(1+f_q) - 1) <= pr * (e^t - 1) <= pr * 2t  (t < 1)
hi = lo + pr * 2 * t
print("SQ between", dec(lo, 30, ROUND_FLOOR), "and", dec(hi, 30, ROUND_CEILING))
def kfam(V):
    V = sorted(V); n = len(V)
    bits = [1] * (1 << n); num = [1] * (1 << n)
    full = (1 << n) - 1
    # num[mask] = prod over p NOT in mask of (2^(p-2) - 1): build by complement
    comp = [1] * (1 << n)
    for mask in range(1, 1 << n):
        low = mask & -mask; i = low.bit_length() - 1; rest = mask ^ low
        bits[mask] = bits[rest] | (bits[rest] << V[i])
        comp[mask] = comp[rest] * (2 ** (V[i] - 2) - 1)
    tot = 0
    for mask in range(1, 1 << n):
        tot += bin(bits[mask]).count("1") * comp[full ^ mask]
    return Fr(tot, 2 * 2 ** sum(p - 2 for p in V))
S7 = [5, 7, 11, 13, 17, 19, 23]
G7 = SQ(S7) - kfam([3] + S7)
print("G(S_7) =", G7, "; 2^83 * G =", G7 * 2 ** 83, "=", dec(G7, 30, ROUND_FLOOR))
print("SQ - G(S_7) <", dec(hi - G7, 30, ROUND_CEILING), "; >", dec(lo - G7, 30, ROUND_FLOOR))
K61 = kfam(primes(3, 61))
print("K_fam(3..61) >", dec(K61, 36, ROUND_FLOOR))
print("(SQ - G(S_7)) - K_fam(3..61) <", dec(hi - G7 - K61, 30, ROUND_CEILING))
for Sk in ([5, 7, 11, 13], [5, 7, 11, 13, 19], [5, 7, 11, 13, 17, 19]):
    g = SQ(Sk) - kfam([3] + Sk)
    print("S_k", Sk, ": SQ - G <", dec(hi - g, 22, ROUND_CEILING), "; room above K_fam(3..61) <", dec(hi - g - K61, 22, ROUND_CEILING))
print("SQ - K_fam(3..61) <", dec(hi - K61, 22, ROUND_CEILING), "(the room before)")
print("f_23/4 =", float(f(23) / 4), " 0.66088726098038062 - 0.660887260980332245 =", Decimal("0.66088726098038062") - Decimal("0.660887260980332245"))
