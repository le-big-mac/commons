"""The constants of result.md, in exact fractions, with the tails bounded as said there.  usage: const.py"""
from fractions import Fraction as Fr
from math import comb
import itertools

def P(n, v):
    return Fr(comb(n, (n + v) // 2), 2 ** n) if (n + v) % 2 == 0 and abs(v) <= n else Fr(0)
def isprime(n): return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))
primes = [p for p in range(3, 60) if isprime(p)]
ROOT = Fr(12533141, 10 ** 7)       # sqrt(pi/2) = 1.25331413...; 1.2533141 is below it
print("sqrt(pi/2) > 1.2533141")

# (1) one prime, first level, same parity: sum over s != 0 of P_a(s) P_b(s), a, b even
best = max((sum(P(a, s) * P(b, s) for s in range(-a, a + 1) if s), a, b) for a in range(2, 31, 2) for b in range(2, 31, 2))
cs32 = P(32, 2)
print(f"(1) max over even a, b <= 30 of sum_(s != 0) P_a(s)P_b(s) = {best[0]} at a, b = {best[1]}, {best[2]};  c*_32 = {float(cs32):.6f} < 17/128 = {17/128:.6f}: {cs32 < Fr(17, 128)}")
assert best[0] == Fr(17, 128) and cs32 < Fr(17, 128)
assert all(P(n + 2, 2) < P(n, 2) for n in range(4, 400, 2)) and all(P(n, 2) >= P(n, v) for n in range(2, 200, 2) for v in range(2, n + 1, 2))

def e1(p): return Fr(17, 128) if p == 3 else Fr(1, 4 ** (p - 2))
def f1(p): return Fr(1, 2 ** (p - 2))

# (2) squarefree moduli
def sums(skip=()):
    ps = [p for p in primes if p not in skip]
    E = sum(e1(p) for p in ps) + Fr(16, 15) / 4 ** 59                 # primes >= 61: odd n >= 61 of 4^-(n-2)
    F = sum(f1(p) for p in ps) + Fr(4, 3) / 2 ** 59
    C = Fr(0)
    for i, q in enumerate(ps):
        for r in ps[i + 1:]:
            C += 2 ** i * f1(q) * f1(r)                                # 2^i squarefree d whose two largest primes are q < r
    C += Fr(4, 3) / 2 ** 59                                            # r >= 61: sum_q 2^pi'(q) f_q <= 1
    return E, F, C
E, F, C = sums()
Csq = 1 + E + C
print(f"(2) squarefree: primes with parity {float(E):.8f}, composite d {float(C):.8f};  K_same <= {float(Csq):.8f} < sqrt(pi/2): {Csq < ROOT}")
print(f"    K_other <= {float(F):.8f} + {float(C):.8f} = {float(F + C):.8f}")
print(f"    sqrt(2/pi) * {float(Csq):.6f} = {float(Csq) * (2 / 3.141592653589793) ** 0.5:.6f}")
assert Csq < Fr(12376, 10000) and F + C < Fr(7469, 10000)
for L, ps in ((15, (3, 5)), (21, (3, 7)), (105, (3, 5, 7))):
    b = 1 + sum(e1(p) for p in ps) + sum(f1(q) * f1(r) * 2 ** i_ for i_, q in enumerate(ps) for r in ps[i_ + 1:])
    print(f"    on Z_{L}: K_same <= {b} = {float(b):.6f}")

# (3) product decorations: ranks j of p, same: e(p, j), other: f(p, j)
def e(p, j):
    if p == 3: return Fr(17, 128) if j == 1 else Fr(1, 4 ** j)
    return Fr(1, 2 ** ((j + 1) * (p - 1) - 2))
def f(p, j): return Fr(1, 2 ** (j * (p - 1) - 1))
depth = {3: 7, 5: 3, 7: 2, 11: 1, 13: 1}
opts = {}
for p, J in depth.items():
    tail = Fr(4, 3) * f(p, J + 1)                                       # ranks beyond J: sum of f(p, j) <= (4/3) f(p, J+1)
    lst = []
    for types in itertools.product('so', repeat=J):
        s = 1 + sum(e(p, j + 1) for j in range(J) if types[j] == 's') + tail
        o = sum(f(p, j + 1) for j in range(J) if types[j] == 'o') + tail
        lst.append((s, o, ''.join(types)))
    opts[p] = lst
bestS = (Fr(0), None); bestO = (Fr(0), None)
for choice in itertools.product(*opts.values()):
    a = Fr(1); b = Fr(1)
    for s, o, _ in choice: a *= s + o; b *= s - o
    Fs = (a + b) / 2; Fo = (a - b) / 2
    if Fs > bestS[0]: bestS = (Fs, [t for _, _, t in choice])
    if Fo > bestO[0]: bestO = (Fo, [t for _, _, t in choice])
far = 1 / (1 - Fr(1, 2 ** 13))                                           # primes >= 17: prod (1 + 2 t_p) <= 1/(1 - 2^-13)
Cprod = max(bestS[0], bestO[0]) * far
print(f"(3) products: largest bound for K_same over the types (primes <= 13) {float(bestS[0]):.8f} at {dict(zip(depth, bestS[1]))}; for K_other {float(bestO[0]):.8f} at {dict(zip(depth, bestO[1]))}")
print(f"    with the primes >= 17: K_same <= {float(Cprod):.8f} < sqrt(pi/2): {Cprod < ROOT};  K_other <= {float(bestO[0] * far):.8f}")
assert Cprod < Fr(12379, 10000)

# (4) from below: chains of pairs for a set of primes without a vanishing signed subsum
def kappa(p, a=None):
    x = Fr(1, 2 ** (p - 1)); return 2 * x * x * ((1 - x ** a) if a else 1) / (1 - x)
S = (3, 5, 7, 11)
for k in range(1, len(S) + 1):
    for sub in itertools.combinations(S, k):
        for sg in itertools.product((1, -1), repeat=k):
            assert sum(a * b for a, b in zip(sub, sg)) != 0
print("(4) no signed sum of a nonempty subset of {3, 5, 7, 11} vanishes")
lim = Fr(1)
for p in S: lim *= 1 + kappa(p)
print(f"    limit of the products of chains of pairs: {lim} = {float(lim):.9f}")
for a in (1, 2, 3, 4, 6):
    v = Fr(1)
    for p in S: v *= 1 + kappa(p, a)
    print(f"    depth {a}: {44 * a} elements on Z_(1155^{a}): K_same = {float(v):.9f}")
v = (1 + kappa(3, 4)) * (1 + kappa(5, 1)) * (1 + kappa(7, 1))
print(f"    chains of depth 4, 1, 1 for 3, 5, 7 (36 elements on Z_2835): K_same = {v} = {float(v):.9f}  (the brief's record: 615799/524288 = {615799/524288:.9f})")
v = (1 + kappa(3, 5)) * (1 + kappa(5, 2)) * (1 + kappa(7, 1))
print(f"    chains of depth 5, 2, 1 for 3, 5, 7 (48 elements on Z_(243*25*7)): K_same = {v} = {float(v):.9f}")
allp = Fr(1)
for p in primes: allp *= 1 + kappa(p)
print(f"    for comparison, the product over all odd primes below 60 of (1 + kappa_p): {float(allp):.9f}")
a = Fr(1); b = Fr(1)
for p in S: a *= 1 + f1(p); b *= 1 - f1(p)
print(f"    singles for 3, 5, 7, 11 (22 elements on Z_1155): K_other = {(a - b) / 2} = {float((a - b) / 2):.8f}, K_same = {(a + b) / 2}")

# ---------------------------------------------------------------------------------------------------------------------
# Added after the referee's report (nothing above this line is changed).
# (R3) Theorem C, the primes >= 17, for K_other as well.  With s_p <= 1 + a_p, o_p <= b_p and a_p + b_p <= delta_p :=
#      sum_j f(p, j) = f(p, 1)/(1 - 2^-(p-1)) (each rank gives to one of the two, and e <= f):
#         o' = s*o_p + o*s_p <= o + max(s, o)*delta_p,     s' = s*s_p + o*o_p <= s + max(s, o)*delta_p,
#      so max(s', o') <= max(s, o)*(1 + delta_p), and after all primes >= 17:
#         K_other <= o + M*Delta,  K_same <= s + M*Delta,  M = max(s, o)/(1 - Delta),  Delta = sum over p >= 17 of delta_p.
Delta = sum(f(p, 1) / (1 - Fr(1, 2 ** (p - 1))) for p in primes if p >= 17) + Fr(4, 3) / 2 ** 59 / (1 - Fr(1, 2 ** 60))
Mbase = max(bestS[0], bestO[0]); M = Mbase / (1 - Delta)
print(f"(R3) primes >= 17: Delta = {float(Delta):.4e} < 3.87e-5: {Delta < Fr(387, 10 ** 7)};  K_other <= {float(bestO[0]):.8f} + {float(M):.6f} * Delta = {float(bestO[0] + M * Delta):.8f} < 0.83740: {bestO[0] + M * Delta < Fr(83740, 10 ** 5)}")
print(f"     the same step for K_same: {float(bestS[0] + M * Delta):.8f} (the text keeps its cruder 1.23788);  the crude factor on K_other would give {float(bestO[0] * far):.8f}")
assert bestO[0] + M * Delta < Fr(83740, 10 ** 5) and bestS[0] + M * Delta < Cprod

# (R2) products with sqrt(2/pi), decided exactly:  sqrt(2/pi)*C < y  iff  2*C^2 < pi*y^2;  3.14159265358979 < pi < 3.1415926535898
PI_LO = Fr(314159265358979, 10 ** 14); PI_HI = Fr(31415926535898, 10 ** 13)
def below(C, y):
    C = Fr(C); y = Fr(y)
    if 2 * C * C < PI_LO * y * y: return True
    if 2 * C * C > PI_HI * y * y: return False
    return None
print(f"(R2) Csq = {float(Csq):.10f} < 1.2375342: {Csq < Fr('1.2375342')}")
for C, y in (("1.23754", "0.98741"), ("1.237535", "0.98741"), ("1.2375342", "0.98741"), ("0.74685", "0.5960"), ("1.47092", "1.17363")):
    print(f"     sqrt(2/pi) * {C} < {y}: {below(C, y)}")
print(f"     sqrt(2/pi) * Csq = {float(Csq) * (2 / 3.141592653589793) ** 0.5:.9f}")
