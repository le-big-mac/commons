# chk_l1.py : the closed bounds of the text against the exact U(r) of u_l1-10001.tsv (every odd r from 5 to 10001),
# as inequalities of exact fractions; and the constant B of the two-term bound.
#   (a) U(r)/M(r) <= W + C(r0)/r for every odd r >= r0, each r0 of the table           (Statement 6 (i))
#   (b) ubar(r) = 0.190110 + 0.85/r, and 0.190110 + 0.822/r, r >= 201                     (Statement 6 (ii))
#   (c) W + (A_100 + 4e-6)/r + B/(r(r+1)), r >= 201                                       (Statement 6 (iii))
#   (d) lower bound W_100 + A_100/(r+2), r >= 201                                         (Statement 6 (iv))
#   (e) r >= 25: 0.190110 + 1.2143/r ; 0.190110 + 0.80/r + c2/r^2                         (Statement 7)
#   (f) the bound by all patterns: u_all(r) = sum over ALL patterns with kappa+ <= 400 against U(r)/M(r)
import sys, time
from fractions import Fraction as Fr
from math import isqrt, comb
from pat_l1 import tally_formula

t0 = time.time()
S = 10 ** 40
def sqrt_up(x):
    return Fr(isqrt(x.numerator * x.denominator * S * S) + 1, x.denominator * S)

tal, _ = tally_formula(lambda q, s: s + q - 1 <= 400)
w = {}
for (k, need), c in tal.items():
    if k <= 400:
        w[k] = w.get(k, 0) + c
W100 = sum(Fr(2 * c, 2 ** k) for k, c in w.items() if k <= 100)
W400 = sum(Fr(2 * c, 2 ** k) for k, c in w.items())
A100 = sum(Fr(2 * c * (k - 1), 2 ** k) for k, c in w.items() if k <= 100)
WUP = W400 + Fr(77, 10) / 2 ** 133          # W <= this
T100 = Fr(4, 10 ** 6)

def C_up(r0):
    acc = Fr(0)
    for k in range(4, 101):
        c = w.get(k, 0)
        if c:
            acc += Fr(2 * c, 2 ** k) * r0 * (sqrt_up(Fr(r0 + 1, r0 + 1 - (2 * k - 2))) - 1)
    return acc + T100

# B(201): lambda(x) = ((1-x)^(-1/2) - 1)/x <= 1/2 + mu_t x on [0, x0], x0 = t/202, mu_t = (lambda(x0) - 1/2)/x0
B = Fr(0)
for k in range(4, 101):
    c = w.get(k, 0)
    if c:
        t = 2 * k - 2
        x0 = Fr(t, 202)
        lam = (sqrt_up(1 / (1 - x0)) - 1) / x0
        mu = (lam - Fr(1, 2)) / x0
        B += Fr(2 * c, 2 ** k) * mu * t * t
print("B(201) = sum_{k<=100} w_k 2^(1-k) mu_k (2k-2)^2 <= %.6f ; <= 6.59: %s" % (float(B), B <= Fr(659, 100)))
print("A_100 + 4e-6 <= 0.79342: %s ; W <= 0.1901091160: %s ; W_100 >= 0.1901091159: %s ; A_100 >= 0.79341: %s" % (
    A100 + T100 <= Fr(79342, 10 ** 5), WUP <= Fr(1901091160, 10 ** 10), W100 >= Fr(1901091159, 10 ** 10), A100 >= Fr(79341, 10 ** 5)))
B = Fr(659, 100)

U = {}
with open("u_l1-10001.tsv") as f:
    next(f)
    for line in f:
        p = line.split("\t")
        U[int(p[0])] = int(p[2])
RMAX = max(U)
assert sorted(U) == list(range(5, RMAX + 1, 2))
sh = {}
Mr = {}
m = comb(5, 2)
for r in range(5, RMAX + 1, 2):
    # M(r) = C(r, (r-1)/2);  M(r+2) = M(r) * 4 (r+2) / (r+3)
    Mr[r] = m
    sh[r] = Fr(U[r] * 10 ** 30 // m, 10 ** 30)        # U/M cut off after 30 places: only for the printed rooms
    m = m * 4 * (r + 2) // (r + 3)
assert m == comb(RMAX + 2, (RMAX + 1) // 2)
print("exact U(r) read for the %d odd r from 5 to %d; M(r) by the recurrence, checked at the end" % (len(U), RMAX))

def le(r, x):       # U(r)/M(r) <= x, exactly
    return U[r] * x.denominator <= x.numerator * Mr[r]

def ge(r, x):
    return U[r] * x.denominator >= x.numerator * Mr[r]

def report(name, f, lo, hi=RMAX, upper=True):
    fails = []
    least = None
    for r in range(lo, hi + 1, 2):
        x = f(r)
        okr = le(r, x) if upper else ge(r, x)
        if not okr:
            fails.append(r)
        d = x - sh[r] if upper else sh[r] - x
        if least is None or d < least[0]:
            least = (d, r)
    print("%s: odd r from %d to %d: %d sizes, fails at %d %s; least room %.3e at r = %d" % (name, lo, hi, len(range(lo, hi + 1, 2)), len(fails), fails[:8], float(least[0]), least[1]))

print("(a) W + C(r0)/r >= U(r)/M(r) for every odd r from r0 to %d (C(r0) rounded up to 7 places):" % RMAX)
for r0 in (201, 251, 301, 401, 601, 801, 1001, 2001, 3001, 3601, 3801, 4001, 6001, 10001):
    c = C_up(r0)
    cu = Fr(c.numerator * 10 ** 7 // c.denominator + 1, 10 ** 7)
    report("    r0 = %5d, C = %.7f" % (r0, float(cu)), lambda r: WUP + cu / r, r0)
print("(b)")
report("    0.190110 + 0.85/r", lambda r: Fr(190110, 10 ** 6) + Fr(85, 100) / r, 201)
report("    0.190110 + 0.822/r", lambda r: Fr(190110, 10 ** 6) + Fr(822, 1000) / r, 201)
print("(c)")
report("    0.1901091160 + 0.79342/r + 6.59/r^2", lambda r: Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + B / (r * r), 201)
report("    (not proved, my first guess) 0.1901091160 + 0.79342/r + 5.77/(r(r+1))", lambda r: Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(577, 100) / (r * (r + 1)), 201)
print("(d)")
report("    lower: 0.1901091159 + 0.79341/(r+2)", lambda r: Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2), 201, upper=False)
print("(e)")
W10 = Fr(190110, 10 ** 6)
mx = max((r * (sh[r] - W10), r) for r in range(25, 200, 2))
print("    largest r*(U/M - 0.190110) on odd r in 25..199: %.7f at r = %d" % (float(mx[0]), mx[1]))
mx2 = max((r * r * (sh[r] - W10 - Fr(8, 10) / r), r) for r in range(25, 200, 2))
print("    largest r^2*(U/M - 0.190110 - 0.80/r) on odd r in 25..199: %.5f at r = %d" % (float(mx2[0]), mx2[1]))
report("    0.190110 + 1.2143/r", lambda r: W10 + Fr(12143, 10 ** 4) / r, 25)
report("    0.190110 + 0.80/r + 10.4/r^2", lambda r: W10 + Fr(8, 10) / r + Fr(104, 10) / (r * r), 25)
for r0 in (25, 39, 51, 75, 101, 151):
    mxr = max((r * (sh[r] - W10), r) for r in range(r0, 200, 2))
    print("    r0 = %3d: largest r*(U/M - 0.190110) on r0..199: %.6f at %d" % (r0, float(mxr[0]), mxr[1]))
for r0, cc in ((39, 9928), (51, 9246), (75, 8727), (101, 8494), (151, 8292)):
    report("    r0 = %3d: 0.190110 + %.4f/r" % (r0, cc / 10 ** 4), lambda r: W10 + Fr(cc, 10 ** 4) / r, r0)
for r in range(5, 25, 2):
    print("    r = %2d: U/M = %.6f; 0.190110 + 1.2143/r = %.6f; holds: %s" % (r, float(sh[r]), float(W10 + Fr(12143, 10 ** 4) / r), le(r, W10 + Fr(12143, 10 ** 4) / r)))

print("(g) the bounds beside the exact share (9 places; the bounds rounded up, the share cut off):")
def up9(x):
    return "%.9f" % (float(Fr(x.numerator * 10 ** 9 // x.denominator + 1, 10 ** 9)))
for r in (201, 401, 601, 1001, 2001, 3601, 3801, 4001, 10001):
    c = C_up(r)
    print("    r = %5d: U/M = %s | W + C(r)/r <= %s | two-term %s | 0.190110 + 0.822/r = %s | 0.190110 + 0.85/r = %s | lower %s" % (
        r, "%.9f" % float(Fr(U[r] * 10 ** 9 // Mr[r], 10 ** 9)), up9(WUP + c / r),
        up9(Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + B / (r * r)), up9(W10 + Fr(822, 1000) / r), up9(W10 + Fr(85, 100) / r),
        "%.9f" % float(Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2))))
# (f) u_all(r): every pattern with kappa+ <= 400, without the condition need <= r
print("(f) u_all(r) = sum over all patterns with kappa+ <= 400 of 2^(1-k) c*_(r-2k+2)/c_r against U(r)/M(r):")
def g(h):
    return Fr(comb(2 * h, h), 4 ** h)
for r in (25, 51, 101, 151, 201, 301, 399):
    h = (r + 1) // 2
    ua = sum(Fr(2 * c, 2 ** k) * g(max(1, h - k + 1)) for k, c in w.items()) / g(h)
    print("    r = %3d: u_all - U/M = %.3e (>= 0: %s)" % (r, float(ua - Fr(U[r], Mr[r])), ua >= Fr(U[r], Mr[r])))
print("seconds %.1f" % (time.time() - t0))
