# Reads no download. Computes the products of (S)/(K) to 30 digits for use as search strings,
# and tests the parenthetical form of (L1) on one example with d' > 1.
from mpmath import mp, mpf, sqrt, pi
import cmath, itertools

mp.dps = 40


def primes(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i :: i] = bytearray(len(s[i * i :: i]))
    return [i for i in range(n + 1) if s[i]]


ps = [p for p in primes(400) if p >= 3]
plus = mpf(1)
minus = mpf(1)
plus5 = mpf(1)
ssum = mpf(0)
for p in ps:
    w = mpf(2) ** (-(p - 2))
    plus *= 1 + w
    minus *= 1 - w
    ssum += w
    if p >= 5:
        plus5 *= 1 + w
pair = mpf(0)
p5 = [p for p in ps if p >= 5]
for i, p in enumerate(p5):
    for q in p5[i + 1 :]:
        pair += mpf(2) ** (-(p - 2)) * mpf(2) ** (-(q - 2))
print("prod(1+w), p>=3   :", plus)
print("prod(1-w), p>=3   :", minus)
print("half difference   :", (plus - minus) / 2)
print("prod(1+w), p>=5   :", plus5)
print("sum w, p>=3       :", ssum)
print("K bound           :", mpf(1) / 2 + plus5 - 1 - pair / 2)
cstar = mpf("0.6608872609803322459")
print("c* sqrt(2/pi)     :", cstar * sqrt(2 / pi))
print("Kbound sqrt(2/pi) :", (mpf(1) / 2 + plus5 - 1 - pair / 2) * sqrt(2 / pi))
print("337/512           :", mpf(337) / 512, " 86549/131072:", mpf(86549) / 131072)

# Test of the parenthetical in (L1): d = 75 = 5^2 * 3, p = 5, i = 2, D = {1, 26, 51}, all c_b = 1.
d = 75
z = cmath.exp(2j * cmath.pi / d)
D = [1, 26, 51]
val = sum(z ** b for b in D)
print("example d=75, D=", D, " |sum| =", abs(val))
print("  classes mod 5 :", sorted(set(b % 5 for b in D)), " subclasses mod 25:", sorted(set(b % 25 for b in D)))
# lone element form: exhaustive over small D on d = 75 (and L = d): any signing rational with a lone class?
import random
random.seed(1)
bad = 0
tested = 0
for trial in range(4000):
    r = random.randint(1, 7)
    Dm = [random.randrange(d) for _ in range(r)]
    cls = {}
    for b in Dm:
        cls.setdefault(b % 5, []).append(b)
    lone = any(k != 0 and len(v) == 1 for k, v in cls.items())
    if not lone:
        continue
    tested += 1
    for eps in itertools.product([1, -1], repeat=r):
        s = sum(e * z ** b for e, b in zip(eps, Dm))
        if abs(s.imag) < 1e-9 and abs(s.real - round(s.real)) < 1e-9:
            bad += 1
print("lone-element form on d=75: multisets with a lone class tested:", tested, " signings with integer value:", bad)
