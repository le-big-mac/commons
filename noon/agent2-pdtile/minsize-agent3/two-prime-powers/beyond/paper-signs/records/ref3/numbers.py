# Referee of section 5: every number of sec-two.tex, in exact fractions.
from fractions import Fraction as F
from math import gcd
import itertools
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from common import mu, prime_factors


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def a(u):
    r = 1
    for p in primes_upto(2 * u + 1):
        if p >= 3:
            r *= 1 + (2 * u) // (p - 1)
    return r


def b(u):
    r = 1
    for p in primes_upto(2 * u + 1):
        if p >= 5:
            r *= 1 + (2 * u) // (p - 1)
    return r


print("== table of b(u), u = 0..19")
paper_b = [1, 1, 2, 4, 6, 12, 48, 48, 120, 320, 576, 1152, 2520, 2520, 5760, 18432, 31104, 31104, 161280, 161280]
mine_b = [b(u) for u in range(20)]
print(mine_b)
print("agrees with the paper's table:", mine_b == paper_b)
paper_diff = [0, 1, 2, 2, 6, 36, 0, 72, 200, 256, 576, 1368, 0, 3240, 12672, 12672, 0, 130176, 0]
mine_diff = [b(u) - b(u - 1) for u in range(1, 20)]
print("differences:", mine_diff)
print("agree with the paper's list:", mine_diff == paper_diff)

# b(u) against a direct enumeration of t prime to 6 with mu(t) <= 2u (u <= 7; t <= 5^3*7^2*11*13)
bound = 5 ** 3 * 7 ** 2 * 11 * 13
cnt = [0] * 8
# sieve of smallest prime factor for speed
spf = list(range(bound + 1))
for i in range(2, int(bound ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, bound + 1, i):
            if spf[j] == j:
                spf[j] = i
for t in range(1, bound + 1):
    if t % 2 == 0 or t % 3 == 0:
        continue
    x, m_ = t, 0
    while x > 1:
        p, v = spf[x], 0
        while x % p == 0:
            x //= p
            v += 1
        m_ = max(m_, (p - 1) * v)
    if m_ <= 14:
        for u in range((m_ + 1) // 2, 8):
            cnt[u] += 1
print("enumeration of t <= %d prime to 6 with mu(t) <= 2u, u = 0..7:" % bound, cnt,
      " equal to b(u):", cnt == mine_b[:8])
# for u <= 7 the largest t with mu(t) <= 14 is 5^3 * 7^2 * 11 * 13 = bound, so nothing is missed
# also a(u) for odd t (used in the tail), u <= 4, t <= 3^4*5^2*7 = 14175
cnt_a = [0] * 5
for t in range(1, 3 ** 4 * 5 ** 2 * 7 + 1, 2):
    m_ = mu(t)
    for u in range(5):
        if m_ <= 2 * u:
            cnt_a[u] += 1
print("odd t with mu <= 2u, u = 0..4:", cnt_a, " a(u):", [a(u) for u in range(5)])


def Wp(U):
    return sum(F(b(u) - b(u - 1), 4 ** u) for u in range(1, U + 1))


W19 = Wp(19)
print("== W'_19 =", W19, " equals 63653689/536870912:", W19 == F(63653689, 536870912), " 2^29 =", 2 ** 29)
tail19 = F(5, 2) * F(5, 7) ** 19
print("W'_19 = %.9f ; (5/2)(5/7)^19 = %.9f ; sum = %.9f" % (float(W19), float(tail19), float(W19 + tail19)))
print("sum < 1/8:", W19 + tail19 < F(1, 8), " 1/8 - sum = %.6f" % float(F(1, 8) - W19 - tail19))
print("1/8 - W'_19 =", F(1, 8) - W19, " equals 3455175/536870912:", F(1, 8) - W19 == F(3455175, 536870912),
      " > 0.0064:", F(1, 8) - W19 > F(64, 10000))
print("(5/2)(5/7)^19 < 0.0042:", tail19 < F(42, 10000))
print("sum_{u>=20}(5/7)^u = (7/2)(5/7)^20 = (5/2)(5/7)^19:", F(5, 7) ** 20 / (1 - F(5, 7)) == tail19,
      F(7, 2) * F(5, 7) ** 20 == tail19)
print("W' <= 0.12275 (Remark on shares):", W19 + tail19 <= F(12275, 100000))
# a(u)^2 <= 8^u (Lemma patterns (b), taken as stated) -- check numerically u <= 400, and a/4^u <= (5/7)^u
ok = all(a(u) ** 2 <= 8 ** u for u in range(0, 401))
ok2 = all(F(a(u), 4 ** u) <= F(5, 7) ** u for u in range(0, 401))
print("a(u)^2 <= 8^u for u <= 400:", ok, "; a(u)/4^u <= (5/7)^u for u <= 400:", ok2)
print("2^(-1/2) <= 5/7  <=>  49 <= 50:", 49 <= 50)

W40 = Wp(40)
tail40 = F(5, 2) * F(5, 7) ** 40
print("== W'_40 = %.12f ; (5/2)(5/7)^40 = %.3e ; W'_40 + tail = %.9f" % (float(W40), float(tail40), float(W40 + tail40)))
print("W'_40 starts 0.1185646982:", F(1185646982, 10 ** 10) <= W40 < F(1185646983, 10 ** 10))
print("(5/2)(5/7)^40 < 3.6e-6:", tail40 < F(36, 10 ** 7), "; W' < 0.118569:", W40 + tail40 < F(118569, 10 ** 6))
print("W' = 0.11856...:", F(11856, 10 ** 5) <= W40 and W40 + tail40 < F(11857, 10 ** 5))
# better enclosure with more layers
W80 = Wp(80)
print("W'_80 = %.15f, tail80 = %.3e" % (float(W80), float(F(5, 2) * F(5, 7) ** 80)))

print("== powers of 3 in W: sum 4^-l = 1/3 ; mu(3^l) = 2l:", all(mu(3 ** l) == 2 * l for l in range(1, 8)))

print("== T_m and p_m")
for m in range(0, 15):
    cntm = sum(1 for e in itertools.product((1, -1), repeat=m) if sum(e) % 3 == 0)
    T = F(2 ** m + 2 * (-1) ** m, 3)
    assert T.denominator == 1 and T == cntm, m
print("T_m = (2^m + 2(-1)^m)/3 equals the count of signings with sum divisible by 3, m = 0..14: True")


def p(m):
    return F(1, 3) + F(2, 3) * F(-1, 2) ** m


assert all(p(m) == F(2 ** m + 2 * (-1) ** m, 3 * 2 ** m) for m in range(0, 60))
print("p_3 =", p(3), " p_4 =", p(4), " p_5 =", p(5), " p_6 =", p(6))
print("1 - 2 p_m = p_(m-1), m = 1..59:", all(1 - 2 * p(m) == p(m - 1) for m in range(1, 60)))
print("p_m <= 11/32 for 5 <= m <= 200:", all(p(m) <= F(11, 32) for m in range(5, 201)),
      " equality at m =", [m for m in range(5, 60) if p(m) == F(11, 32)])
print("p_m >= 5/16 for 4 <= m <= 200:", all(p(m) >= F(5, 16) for m in range(4, 201)),
      " equality at m =", [m for m in range(4, 60) if p(m) == F(5, 16)])
print("p_4 <= 11/32 ?", p(4) <= F(11, 32), " p_3 >= 5/16 ?", p(3) >= F(5, 16))

print("== Proposition (3 does not divide n, m >= 3)")
print("m=3: 2 T_3 =", 2 * F(2 ** 3 - 2, 3), "= 1/2 * 8:", 2 * F(6, 3) == F(1, 2) * 8)
print("m=4: 2 T_4 =", 2 * F(2 ** 4 + 2, 3), "= 3/4 * 16:", 2 * F(18, 3) == F(3, 4) * 16)
print("m>=5: 2 p_m + 1/4 <= 11/16 + 1/4 = 15/16:", F(11, 16) + F(1, 4) == F(15, 16),
      all(2 * p(m) + F(1, 4) <= F(15, 16) for m in range(5, 200)))
print("== Theorem A (c): p_(m-1) - 1/4 >= 1/16 for m >= 5:", all(p(m - 1) - F(1, 4) >= F(1, 16) for m in range(5, 200)),
      " equality at m =", [m for m in range(5, 60) if p(m - 1) - F(1, 4) == F(1, 16)])
print("== Remark on shares: 2*0.118569 =", 2 * F(118569, 10 ** 6), "< 0.2372:", 2 * F(118569, 10 ** 6) < F(2372, 10 ** 4),
      "; 5/16 - 0.2372 =", float(F(5, 16) - F(2372, 10 ** 4)), "> 0.075:", F(5, 16) - F(2372, 10 ** 4) > F(75, 1000))
print("2*(W'_19+tail) = %.6f < 0.2455:" % float(2 * (W19 + tail19)), 2 * (W19 + tail19) < F(2455, 10 ** 4),
      "; 5/16 - 0.2455 =", float(F(5, 16) - F(2455, 10 ** 4)), ">= 0.067:", F(5, 16) - F(2455, 10 ** 4) >= F(67, 1000))
print("the true infimum over m >= 5 of p_(m-1) - 2W' is at m = 6 (p_5 = 5/16); for m = 5: p_4 - 2W' >",
      float(p(4) - 2 * (W40 + tail40)))
print("== Theorem C: 4 * 36 =", 4 * 36)
print("== additive order of g in Z_n even <=> 2^K does not divide g, n <= 96:")
ok = True
for n in range(1, 97):
    K = 0
    while n % 2 ** (K + 1) == 0:
        K += 1
    for g in range(n):
        order = n // gcd(n, g)
        if (order % 2 == 0) != (g % 2 ** K != 0):
            ok = False
print(ok)
