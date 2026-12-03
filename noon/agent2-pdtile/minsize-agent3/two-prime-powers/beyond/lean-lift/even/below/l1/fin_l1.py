# fin_l1.py : numbers for the last replacements after the referees' second looks (new file; overwrites nothing).
import time
from fractions import Fraction as Fr
from math import isqrt, comb
from pat_l1 import tally_formula
t0 = time.time()
def up(x, d):
    n = -((-x.numerator * 10 ** d) // x.denominator)
    s = str(n).rjust(d + 1, "0")
    return s[:-d] + "." + s[-d:]
def cut(x, d):
    n = x.numerator * 10 ** d // x.denominator
    s = str(n).rjust(d + 1, "0")
    return s[:-d] + "." + s[-d:]
S = 10 ** 40
def sqrt_up(x):
    return Fr(isqrt(x.numerator * x.denominator * S * S) + 1, x.denominator * S)
PI_UP = Fr(31415926536, 10 ** 10)
CB_DN = Fr(12599, 10000)
assert CB_DN ** 3 < 2
print("1. Step 3 with the fractions that it cites (2^(1/3) > 1.2599, pi < 3.1415926536), as w_l1.py forms them")
a101 = Fr(1, 2 ** 32) / CB_DN ** 2 * 200 * sqrt_up(PI_UP * 201)
ratio = (1 / CB_DN) * Fr(101, 100) * sqrt_up(Fr(203, 201))
T = a101 / (1 - ratio)
print("   a_101 bound = %s e-7 (up) = %s e-7 (cut, 9 places)" % (up(a101 * 10 ** 7, 6), cut(a101 * 10 ** 7, 9)))
print("   ratio bound = %s (up, 6 places) = %s (cut, 6 places) = %s (cut, 9 places)" % (up(ratio, 6), cut(ratio, 6), cut(ratio, 9)))
print("   a_101/(1 - ratio) = %s e-6 (up, 6 places) = %s e-6 (cut, 6 places) = %s e-6 (cut, 9 places) ; < 4e-6: %s" % (up(T * 10 ** 6, 6), cut(T * 10 ** 6, 6), cut(T * 10 ** 6, 9), T < Fr(4, 10 ** 6)))
hand = Fr(7371756, 10 ** 13) / (1 - Fr(805630, 10 ** 6))
print("   from the rounded numbers: 7.371756e-7/(1 - 0.805630) = %s e-6 (up, 5 places) ; < 3.79265e-6: %s" % (up(hand * 10 ** 6, 5), hand < Fr(379265, 10 ** 11)))
c = Fr(7937006, 10 ** 7)
assert c ** 3 > Fr(1, 2)
r2 = c * Fr(101, 100) * sqrt_up(Fr(203, 201))
print("   with 2^(-1/3) < 0.7937006 (its cube is above 1/2): ratio < %s (up, 6 places)" % up(r2, 6))

tal, _ = tally_formula(lambda q, s: s + q - 1 <= 400)
w = {}
for (k, need), cc in tal.items():
    if k <= 400:
        w[k] = w.get(k, 0) + cc
W10 = Fr(190110, 10 ** 6)
def u400(r):
    h = (r + 1) // 2
    rho = Fr(1); u = Fr(0)
    for k in range(2, 401):
        i = h - k + 2
        rho *= Fr(2 * i, 2 * i - 1)
        if w.get(k):
            u += Fr(2 * w[k], 2 ** k) * rho
    return u, u + Fr(57, 10 ** 41) * (isqrt(r + 2) + 1)
print("2. Remark V, the referee l1a's three lines")
U = {}
with open("u_l1-10001.tsv") as f:
    next(f)
    for line in f:
        p = line.split("\t")
        U[int(p[0])] = int(p[2])
Mr = {}
m = comb(5, 2)
for r in range(5, 10002, 2):
    Mr[r] = m
    m = m * 4 * (r + 2) // (r + 3)
def le(r, x):
    return U[r] * x.denominator <= x.numerator * Mr[r]
ok = [r for r in range(2397, 10002, 2) if le(r, W10 + Fr(7934, 10 ** 4) / r)]
print("   (d) U/M <= 0.190110 + 0.7934/r at %d of the %d odd r from 2397 to 10001; at 2395: %s; (b) has it from 2743 on" % (len(ok), len(range(2397, 10002, 2)), le(2395, W10 + Fr(7934, 10 ** 4) / 2395)))
below = [(r, u400(r)[1] < W10) for r in range(897533, 897544, 2)]
print("   (e) upper end of the window below 0.190110 at the odd r from 897533 to 897543: %s" % below)
lower = lambda r: Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2)
r = 897401
while lower(r + 2) > W10:
    r += 2
assert lower(r) > W10 and not lower(r + 2) > W10
print("   (f) the lower bound (iv) is above 0.190110 at the odd r up to %d and not at %d (it falls with r)" % (r, r + 2))
r_iv = r
sizes = list(range(r_iv + 2, 897532, 2))
los = [u400(x)[0] for x in sizes]
print("       lower end u_400(r) of the window above 0.190110 at %d of the %d odd r from %d to %d; u_400 falls from each to the next: %s" % (
    sum(1 for v in los if v > W10), len(sizes), sizes[0], sizes[-1], all(los[i + 1] < los[i] for i in range(len(los) - 1))))
print("       u_400(897531) - 0.190110 = %s e-12 (cut) ; 0.190110 - upper end at 897533 = %s e-12 (cut)" % (cut((los[-1] - W10) * 10 ** 12, 3), cut((W10 - u400(897533)[1]) * 10 ** 12, 3)))
ex = [x for x in range(5, 200, 2) if not U[x] * W10.denominator > W10.numerator * Mr[x]]
print("       exact U(r)/M(r) > 0.190110 at the odd r from 5 to 199: fails at %d of %d" % (len(ex), len(range(5, 200, 2))))
print("3. One step, at the plan's sizes")
cs = [None] + [Fr(comb(x, x // 2), 2 ** x) for x in range(1, 606)]
for mm in (601, 602, 603):
    rise = [t for t in range(0, mm) if cs[mm + 1 - t] / cs[mm + 1] > cs[mm - t] / cs[mm]]
    print("   m = %d: R(m+1, t) > R(m, t) for %d of the %d t from 0 to m-1%s" % (mm, len(rise), mm, "" if not rise else "; they are exactly the odd t: %s" % (rise == list(range(1, mm, 2)))))
bad = 0; n = 0
for mm in range(601, 604):
    for nn in range(mm + 1, mm + 40):
        for t in range(0, mm):
            n += 1
            lhs, rhs = cs[nn - t] / cs[nn] if nn <= 604 else None, cs[mm - t] / cs[mm]
            if nn <= 604:
                viol = lhs > rhs
                rule = (mm % 2 == 0 and nn % 2 == 1 and t % 2 == 1)
                if viol and not rule:
                    bad += 1
print("   R(n, t) <= R(m, t) for m in 601..603, m < n <= 604, whenever m is odd, or n is even, or t is even: exceptions %d" % bad)
print("seconds %.1f" % (time.time() - t0))
