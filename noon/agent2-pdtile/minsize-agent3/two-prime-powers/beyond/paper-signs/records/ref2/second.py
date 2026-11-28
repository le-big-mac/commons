# Referee 2, second look: the numbers of the new remark (aux:odd:more), exact arithmetic.
from fractions import Fraction as Fr
from math import comb
def primes_upto(N):
    return [p for p in range(2, N + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
ODDPR = [p for p in primes_upto(6100) if p > 2]
def a(u):
    r = 1
    for p in ODDPR:
        if p > 2 * u + 1: break
        r *= 1 + (2 * u) // (p - 1)
    return r
UM = 3000
A = [a(u) for u in range(UM + 1)]
W = [Fr(0)]
for u in range(1, UM + 1): W.append(W[-1] + Fr(A[u] - A[u - 1], 4 ** u))
c = lambda s: Fr(comb(s, s // 2), 2 ** s)
print("W_7 =", W[7], "(remark: 839/1024)", W[7] == Fr(839, 1024), "; W_8 =", W[8], "(remark: 6799/8192)", W[8] == Fr(6799, 8192))
print("c_20 =", c(20), "(remark: 46189/262144)", c(20) == Fr(46189, 262144), "< 0.1762:", c(20) < Fr(1762, 10000))
rhs = lambda m: c(m) + W[(m - 2) // 2] - Fr(1, 16)
want = {8: Fr(111, 128), 10: Fr(229, 256), 12: Fr(937, 1024), 14: Fr(1973, 2048), 16: Fr(31235, 32768), 18: Fr(62451, 65536)}
for m, v in want.items():
    print("m=%d: c_m + W_{(m-2)/2} - 1/16 = %s ; remark %s : %s ; good share >= %s" % (m, rhs(m), v, rhs(m) == v, 1 - rhs(m)))
print("shares 17/128, 27/256, 87/1024, 75/2048:", [1 - rhs(m) for m in (8, 10, 12, 14)] == [Fr(17, 128), Fr(27, 256), Fr(87, 1024), Fr(75, 2048)], "; 75/2048 > 0.036:", Fr(75, 2048) > Fr(36, 1000))
print("0.1762 + 0.84448 - 0.0625 =", Fr(1762, 10000) + Fr(84448, 100000) - Fr(625, 10000), "< 0.9582:", Fr(1762, 10000) + Fr(84448, 100000) - Fr(625, 10000) < Fr(9582, 10000))
print("0.9582 < 1973/2048:", Fr(9582, 10000) < Fr(1973, 2048), "; 31235/32768 and 62451/65536 < 1973/2048:", Fr(31235, 32768) < Fr(1973, 2048), Fr(62451, 65536) < Fr(1973, 2048))
mx = max(range(14, 2 * UM, 2), key=rhs)
print("largest c_m + W_{(m-2)/2} - 1/16 over even m in [14, %d): at m = %d" % (2 * UM, mx))
print("c_m decreasing in even m up to %d:" % (2 * UM), all(c(m + 2) < c(m) for m in range(0, 2 * UM, 2)))
print("the bound of the remark holds for small even m too?  m=2,4,6 excluded by the remark (prop:three needs m>=7): rhs =", [str(rhs(m)) for m in (2, 4, 6)])
# Theorem C
print("1 + 4.38985 = 5.38985 < 5.39:", Fr(538985, 100000) < Fr(539, 100), "; 5.38985^2 =", float(Fr(538985, 100000) ** 2), "; 5.39^2 =", float(Fr(539, 100) ** 2))
V = Fr(0)
for u in range(1, UM + 1): V += Fr((A[u] - A[u - 1]) * (2 * u + 5), 2 * 4 ** u)
VUP = V + (Fr(5 * UM, 2) + 15) * Fr(5, 7) ** UM
print("true (1+V)^2 in [%.8f, %.8f]; < 29.05: %s ; but (1 + 4.38985)^2 < 29.05: %s ; (1 + 4.389843)^2 < 29.05: %s"
      % (float((1 + V) ** 2), float((1 + VUP) ** 2), (1 + VUP) ** 2 < Fr(2905, 100), Fr(538985, 100000) ** 2 < Fr(2905, 100), Fr(5389843, 1000000) ** 2 < Fr(2905, 100)))
