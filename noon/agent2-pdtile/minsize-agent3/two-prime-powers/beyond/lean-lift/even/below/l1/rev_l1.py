# rev_l1.py : numbers for the revision after the two referees' reports (new file; overwrites nothing).
# Every bound is printed with its rounding named: "up" = rounded up, "cut" = cut off (rounded down).
import sys, time
from fractions import Fraction as Fr
from math import isqrt, comb, sqrt, pi
from pat_l1 import tally_formula

t0 = time.time()
def up(x, d):      # decimal string of x >= 0 rounded UP at d places
    n = -((-x.numerator * 10 ** d) // x.denominator)
    s = str(n).rjust(d + 1, "0")
    return s[:-d] + "." + s[-d:]
def cut(x, d):     # cut off at d places
    n = x.numerator * 10 ** d // x.denominator
    s = str(n).rjust(d + 1, "0")
    return s[:-d] + "." + s[-d:]
S = 10 ** 40
def sqrt_up(x):
    return Fr(isqrt(x.numerator * x.denominator * S * S) + 1, x.denominator * S)
PI_UP = Fr(31415926536, 10 ** 10)
CB_DN = Fr(12599, 10000)
# bounds for 2^(1/3) and 2^(2/3)
c1lo, c1hi = Fr(1259921049, 10 ** 9), Fr(1259921050, 10 ** 9)
c2lo, c2hi = Fr(1587401051, 10 ** 9), Fr(1587401052, 10 ** 9)
assert c1lo ** 3 < 2 < c1hi ** 3 and c2lo ** 3 < 4 < c2hi ** 3
def pow_m_third(K, hi=True):      # bound for 2^(-K/3)
    j = (-K) % 3                  # 2^(-K/3) = 2^(-(K+j)/3) * 2^(j/3)
    base = Fr(1, 2 ** ((K + j) // 3))
    if j == 0:
        return base
    if j == 1:
        return base * (c1hi if hi else c1lo)
    return base * (c2hi if hi else c2lo)

tal, _ = tally_formula(lambda q, s: s + q - 1 <= 400)
w = {}
nk = {}
for (k, need), c in tal.items():
    if k <= 400:
        w[k] = w.get(k, 0) + c
    kap = k if k % 2 == 0 else k - 1
    nk[kap] = nk.get(kap, 0) + c
WK = {}
acc = Fr(0)
for k in range(0, 401):
    if w.get(k):
        acc += Fr(2 * w[k], 2 ** k)
    WK[k] = acc
A100 = sum(Fr(2 * c * (k - 1), 2 ** k) for k, c in w.items() if k <= 100)
W10 = Fr(190110, 10 ** 6)

U = {}
with open("u_l1-10001.tsv") as f:
    next(f)
    for line in f:
        p = line.split("\t")
        U[int(p[0])] = int(p[2])
RMAX = max(U)
Mr = {}
m = comb(5, 2)
for r in range(5, RMAX + 1, 2):
    Mr[r] = m
    m = m * 4 * (r + 2) // (r + 3)
assert m == comb(RMAX + 2, (RMAX + 1) // 2)
def le(r, x):
    return U[r] * x.denominator <= x.numerator * Mr[r]

print("1. The least constant in the planner's form 0.190110 + c/r, odd r >= 201")
D201 = 201 * (Fr(U[201], Mr[201]) - W10)
print("   D(201) = 201*(U(201)/M(201) - 0.190110) = %s (cut) ; U(201)/M(201) = %s (cut)" % (cut(D201, 12), cut(Fr(U[201], Mr[201]), 12)))
ge = [r for r in range(203, RMAX + 1, 2) if not le(r, W10 + D201 / r)]
eq = [r for r in range(203, RMAX + 1, 2) if U[r] * (W10 + D201 / r).denominator == (W10 + D201 / r).numerator * Mr[r]]
print("   odd r from 203 to %d with r*(U/M - 0.190110) > D(201): %d %s ; with equality: %d" % (RMAX, len(ge), ge[:5], len(eq)))
ge249 = [r for r in range(203, 250, 2) if not le(r, W10 + D201 / r)]
print("   the same on 203..249 (%d sizes): %d" % (len(range(203, 250, 2)), len(ge249)))
f97 = [r for r in range(201, RMAX + 1, 2) if not le(r, W10 + Fr(8197, 10 ** 4) / r)]
f96 = [r for r in range(201, RMAX + 1, 2) if not le(r, W10 + Fr(8196, 10 ** 4) / r)]
print("   0.190110 + 0.8197/r fails at %d of the %d odd r from 201 to %d ; 0.190110 + 0.8196/r fails at %d: %s" % (len(f97), len(range(201, RMAX + 1, 2)), RMAX, len(f96), f96))
C251 = sum(Fr(2 * c, 2 ** k) * 251 * (sqrt_up(Fr(252, 252 - (2 * k - 2))) - 1) for k, c in w.items() if k <= 100) + Fr(4, 10 ** 6)
print("   C(251) <= %s (up) ; C(251) < D(201): %s ; W < 0.190110: %s" % (up(C251, 7), C251 < D201, WK[400] + Fr(77, 10) * pow_m_third(400) < W10))
mxD = max((r * (Fr(U[r], Mr[r]) - W10), r) for r in range(203, 260, 2))
print("   the next largest value: %s (cut) at r = %d" % (cut(mxD[0], 9), mxD[1]))

print("2. The weights that (iii) takes")
leastK = None
for K in range(100, 200):
    hi = WK[K] + Fr(77, 10) * pow_m_third(K, True)
    lo = WK[K] + Fr(77, 10) * pow_m_third(K, False)
    ok_hi = hi <= Fr(1901091160, 10 ** 10)
    ok_lo = lo <= Fr(1901091160, 10 ** 10)
    assert ok_hi == ok_lo, K
    if ok_hi and leastK is None:
        leastK = K
print("   least K (100 <= K < 200) with W_K + 7.7*2^(-K/3) <= 0.1901091160: %s" % leastK)
b100 = WK[100] + Fr(77, 10) * pow_m_third(100, True)
print("   W_100 + 7.7*2^(-100/3) = %s (up, 13 places) = %s (up, 10 places) ; 7.7*2^(-100/3) <= %s e-10 (up)" % (up(b100, 13), up(b100, 10), up(Fr(77, 10) * pow_m_third(100, True) * 10 ** 10, 4)))
print("   W_124 + 7.7*2^(-124/3) = %s (up, 13 places) ; W_123 + 7.7*2^(-41) = %s (cut, 13 places)" % (up(WK[124] + Fr(77, 10) * pow_m_third(124, True), 13), cut(WK[123] + Fr(77, 10) * pow_m_third(123, False), 13)))
f3 = [r for r in range(201, RMAX + 1, 2) if not le(r, Fr(1901091168, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r))]
print("   (iii) with 0.1901091168 in place of 0.1901091160: fails at %d of the odd r from 201 to %d (it is weaker)" % (len(f3), RMAX))

print("3. The sum beyond 400")
def psi_up(k):
    return 2 * (k - 1) * sqrt_up(PI_UP * (2 * k - 1))
a401 = Fr(2, 2 ** 133) / CB_DN ** 2 * psi_up(401)
rat = (1 / CB_DN) * Fr(401, 400) * sqrt_up(Fr(803, 801))
t400 = a401 / (1 - rat)
print("   formed as T is: a_401/(1 - ratio) = %s e-35 (up) ; < 2.29e-35: %s ; < 2.28e-35: %s" % (up(t400 * 10 ** 35, 6), t400 < Fr(229, 10 ** 37), t400 < Fr(228, 10 ** 37)))
print("   plain summation, k = 401..3999 (floating point): %.6e" % sum(2 ** (1 - k / 3) * 2 * (k - 1) * sqrt(pi * (2 * k - 1)) for k in range(401, 4000)))

print("4. The listing constants with their rounding")
for T in (60, 72):
    main = sum(Fr(2 * c, 2 ** k) * 201 * (sqrt_up(Fr(202, 202 - (2 * k - 2))) - 1) for k, c in w.items() if k <= T)
    a = Fr(1, 2 ** (T // 3 - 1)) / CB_DN * 2 * T * sqrt_up(PI_UP * (2 * T + 1))
    ratio = (1 / CB_DN) * Fr(T + 1, T) * sqrt_up(Fr(2 * T + 3, 2 * T + 1))
    tt = a / (1 - ratio)
    print("   T = %d: main + tail = %s (up, 6 places) = %s (up, 8 places) ; W_T + 7.7*2^(-T/3) = %s (up, 9 places) = %s (up, 12 places)" % (
        T, up(main + tt, 6), up(main + tt, 8), up(WK[T] + Fr(77, 10) / 2 ** (T // 3), 9), up(WK[T] + Fr(77, 10) / 2 ** (T // 3), 12)))

print("5. Table (g) again, each column with its rounding: U/M cut; upper bounds up; lower bound cut")
WUP = WK[400] + Fr(77, 10) * pow_m_third(400)
def C_up(r0):
    return sum(Fr(2 * c, 2 ** k) * r0 * (sqrt_up(Fr(r0 + 1, r0 + 1 - (2 * k - 2))) - 1) for k, c in w.items() if k <= 100) + Fr(4, 10 ** 6)
for r in (201, 401, 601, 1001, 2001, 3601, 3801, 4001, 10001):
    lower = Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2)
    print("   | %d | %s | %s | %s | %s | %s | %s |" % (r, cut(Fr(U[r], Mr[r]), 9), up(WUP + C_up(r) / r, 9),
          up(Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r), 9), up(W10 + Fr(822, 1000) / r, 9), up(W10 + Fr(85, 100) / r, 9), cut(lower, 9)))

print("6. B")
B = Fr(0)
for k in range(4, 101):
    c = w.get(k, 0)
    if c:
        t = 2 * k - 2
        x0 = Fr(t, 202)
        lam = (sqrt_up(1 / (1 - x0)) - 1) / x0
        B += Fr(2 * c, 2 ** k) * (lam - Fr(1, 2)) / x0 * t * t
print("   B <= %s (up, 6 places) = %s (up, 8 places)" % (up(B, 6), up(B, 8)))

print("7. Statement 7 (a) below 25")
b1 = [r for r in range(5, 25, 2) if not le(r, W10 + Fr(12143, 10 ** 4) / r)]
b2 = [r for r in range(5, 25, 2) if not le(r, W10 + Fr(8, 10) / r + Fr(104, 10) / (r * r))]
print("   odd r from 5 to 23: the first bound fails at %s ; the second at %s" % (b1, b2))

print("8. Equality in Statement 5 (c)")
cum = 0
eqs = []
for t in range(0, 401):
    cum += nk.get(t, 0)
    if cum == comb(2 * (t // 3), t // 3) - 1:
        eqs.append(t)
print("   t in 0..400 with #{kappa(e) <= t} = C(2 tau, tau) - 1: %s" % eqs)

print("9. Equality in (B3)")
def Zf(r):
    return comb(r, r // 2) if r % 2 == 0 else 0
for par, name in ((1, "(c): |E| = M(x) Z(y+z), odd sizes 1..39"), (0, "(b), finer form: |E| = C(x,x/2+1)(Z(y+z)-Z(y)Z(z)), even sizes 2..40")):
    sizes = [v for v in range(1, 41) if v % 2 == par]
    n = 0; neq = 0; rule_bad = 0
    for x in sizes:
        for y in sizes:
            for z in sizes:
                lim = min(x, y, z)
                E = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
                        for s in range(-lim, lim + 1) if (x + s) % 2 == 0 and (par == 1 or s != 0))
                bd = comb(x, x // 2) * Zf(y + z) if par else comb(x, x // 2 + 1) * (Zf(y + z) - Zf(y) * Zf(z))
                n += 1
                e = (E == bd)
                neq += e
                if e != (min(y, z) == (1 if par else 2)):
                    rule_bad += 1
    print("   %s: %d ordered triples, equality in %d ; triples where 'equality iff min(y, z) = %d' fails: %d" % (name, n, neq, 1 if par else 2, rule_bad))

print("10. The referees' sizes")
below = [r for r in range(201, RMAX + 1, 2) if le(r, W10 + Fr(7934, 10 ** 4) / r)]
first = None
for r in range(RMAX, 199, -2):
    if not le(r, W10 + Fr(7934, 10 ** 4) / r):
        first = r + 2
        break
print("   r*(U/M - 0.190110) <= 0.7934 at every odd r from %s to %d (%d sizes) and not at %s" % (first, RMAX, len(range(first, RMAX + 1, 2)), first - 2))
def u3(r):
    return Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r)
r = 2001
while not u3(r) <= W10 + Fr(7934, 10 ** 4) / r:
    r += 2
print("   least odd r with ubar2(r) <= 0.190110 + 0.7934/r: %d (the difference rises with r from there: the inequality is a quadratic one in r)" % r)
r = 890001
while not u3(r) <= W10:
    r += 2
print("   least odd r with ubar2(r) <= 0.190110: %d" % r)
def u400(r):
    h = (r + 1) // 2
    rho = Fr(1); u = Fr(0)
    for k in range(2, 401):
        i = h - k + 2
        rho *= Fr(2 * i, 2 * i - 1)
        if w.get(k):
            u += Fr(2 * w[k], 2 ** k) * rho
    return u, u + Fr(57, 10 ** 41) * (isqrt(r + 2) + 1)
for r in (897529, 897531, 897533, 897535):
    lo, hi = u400(r)
    print("   by the weights (Statement 6 (vi)), r = %d: U/M < 0.190110: %s ; U/M > 0.190110: %s" % (r, hi < W10, lo > W10))

print("11. Statement 7 at 103..199 with the weights up to 100 and Statement 5 (c) alone")
tail100 = Fr(77, 10) * pow_m_third(100, True)
gl = [Fr(1)]
for h in range(1, 120):
    gl.append(gl[-1] * (2 * h - 1) / (2 * h))
worst = None; maxallow = None; fails = 0
consts = [(25, W10, Fr(12143, 10 ** 4), 0), (25, W10, Fr(8, 10), Fr(104, 10)), (39, W10, Fr(9928, 10 ** 4), 0), (51, W10, Fr(9246, 10 ** 4), 0),
          (75, W10, Fr(8727, 10 ** 4), 0), (101, W10, Fr(8494, 10 ** 4), 0), (151, W10, Fr(8292, 10 ** 4), 0)]
for r in range(103, 200, 2):
    h = (r + 1) // 2
    ub = sum(Fr(2 * c, 2 ** k) * gl[max(1, h - k + 1)] for k, c in w.items() if k <= 100) / gl[h]
    allow = tail100 * Fr(1, 2) / gl[h]
    if maxallow is None or allow > maxallow:
        maxallow = allow
    ub += allow
    assert ub >= Fr(U[r], Mr[r])
    for r0, a0, a1, a2 in consts:
        if r >= r0:
            room = a0 + a1 / r + a2 / (r * r) - ub
            if room < 0:
                fails += 1
            if worst is None or room < worst[0]:
                worst = (room, r, float(a1))
print("   odd r from 103 to 199: fails %d ; largest allowance %s e-9 (up) ; least room %.3e (to the nearest) at r = %d (constant %.4f)" % (
    fails, up(maxallow * 10 ** 9, 3), float(worst[0]), worst[1], worst[2]))
print("seconds %.1f" % (time.time() - t0))
