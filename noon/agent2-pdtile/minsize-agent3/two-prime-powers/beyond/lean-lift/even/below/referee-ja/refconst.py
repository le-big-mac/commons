# Referee's own arithmetic for the constants of the text J (exact fractions).
# Every "assert" is asserted; every "print" is printed and read.
from fractions import Fraction as F
from math import comb, isqrt

def c(h):
    return F(comb(h, h // 2), 2 ** h)

def M(h):
    return comb(h, h // 2)

# pi by Machin's formula, as rational lower and upper bounds
def arctan_inv(q, terms):
    # arctan(1/q) partial sums; alternating, decreasing terms: brackets
    s = F(0)
    for k in range(terms):
        s += F((-1) ** k, (2 * k + 1) * q ** (2 * k + 1))
    return s
def pi_bounds():
    # arctan(1/5): even number of terms -> lower bound, odd -> upper bound
    a5_lo, a5_hi = arctan_inv(5, 60), arctan_inv(5, 61)
    a239_lo, a239_hi = arctan_inv(239, 20), arctan_inv(239, 21)
    lo = 4 * (4 * a5_lo - a239_hi)
    hi = 4 * (4 * a5_hi - a239_lo)
    return lo, hi
PI_LO, PI_HI = pi_bounds()
assert PI_LO < PI_HI and PI_HI - PI_LO < F(1, 10 ** 60)
assert F(314159265358979323846, 10 ** 20) < PI_LO and PI_HI < F(314159265358979323847, 10 ** 20)

def dec(x, places=12):
    # decimal string of a fraction, truncated (toward zero) at `places`
    neg = x < 0
    x = abs(x)
    n = x.numerator * 10 ** places // x.denominator
    s = str(n).rjust(places + 1, "0")
    return ("-" if neg else "") + s[:-places] + "." + s[-places:]

print("== 1. c_h, (F2)")
for h in range(1, 9):
    print("  c_%d = %s" % (h, c(h)))
for h in range(1, 3000):
    assert c(h + 1) <= c(h)
for k in range(1, 1500):
    assert c(2 * k - 1) == c(2 * k)
    assert c(2 * k + 2) == c(2 * k) * F(2 * k + 1, 2 * k + 2)
print("  asserted: c non-increasing for h < 3000; c_(2k-1) = c_(2k); c_(2k+2) = c_(2k)(2k+1)/(2k+2), k < 1500")

print("== 2. constants of (J3)")
s = F(9271, 10 ** 6)
for h in (1, 3, 5):
    print("  0.009271*c_%d = %s = %s" % (h, s * c(h), dec(s * c(h), 12)))
assert s * c(1) == F(46355, 10 ** 7)
assert s * c(3) == F(3476625, 10 ** 9)
assert s * c(5) == F(28971875, 10 ** 10)
s2 = F(9270181, 10 ** 9)
assert s2 * c(3) == F(3476317875, 10 ** 12)
assert s2 * c(3) < F(34766, 10 ** 7) < s * c(3)
assert F(9270180645395, 10 ** 15) < s2 < s   # the number before rounding (combination text) is below s2
print("  asserted: 0.0046355, 0.003476625, 0.0028971875; 0.009270181*3/8 = 0.003476317875 < 0.0034766 < 0.003476625")
# least h with 0.009271*c_h <= 0.0034766
hh = next(h for h in range(1, 100) if s * c(h) <= F(34766, 10 ** 7))
print("  least h with 0.009271*c_h <= 0.0034766:", hh)
hh2 = next(h for h in range(1, 100) if s2 * c(h) <= F(34766, 10 ** 7))
print("  least h with 0.009270181*c_h <= 0.0034766:", hh2)

print("== 3. NP(m) = floor(0.0046355*2^m), share of C(m, m/2)")
claimed = {26: 311083, 28: 1244332, 30: 4977330, 32: 19909320, 34: 79637283, 36: 318549134, 38: 1274196537}
claimed_share = {26: "0.02991", 28: "0.03102", 30: "0.03209", 32: "0.03312", 34: "0.03413", 36: "0.03510", 38: "0.03605"}
for m in range(26, 40, 2):
    x = F(46355, 10 ** 7) * 2 ** m
    assert x.denominator != 1
    fl = x.numerator // x.denominator
    sh = F(fl, comb(m, m // 2))
    # rounded to nearest at 5 places
    r5 = F(round(sh * 10 ** 5), 10 ** 5)
    print("  m=%d floor=%d (claimed %d) share=%s (claimed %s)" % (m, fl, claimed[m], dec(sh, 7), claimed_share[m]))
    assert fl == claimed[m]
    assert dec(r5, 5) == claimed_share[m]
# never an integer for any even m <= 400
for m in range(2, 402, 2):
    assert (F(46355, 10 ** 7) * 2 ** m).denominator != 1
print("  asserted: the seven floors and the seven shares (rounded to nearest at 5 places)")

print("== 4. lambda and h0(m) (Corollary J5)")
A = F(1182175, 10 ** 6)
lam_lo = 2 * A * A / PI_HI
lam_hi = 2 * A * A / PI_LO
print("  lambda in [%s, %s]" % (dec(lam_lo, 15), dec(lam_hi, 15)))
assert F(889700151945, 10 ** 12) < lam_lo and lam_hi < F(889700151946, 10 ** 12)
print('  NOTE: the text prints 0.889700152... ; the digits are 0.889700151945... (the text\'s number is rounded to nearest, not cut)')
assert lam_hi < F(8897002, 10 ** 7)

def below(h, m):
    # 1.182175*c_h < 1/sqrt(m)  <=>  A^2 c_h^2 m < 1
    return A * A * c(h) ** 2 * m < 1
def h0(m):
    good = [h for h in range(1, m + 1) if below(h, m)]
    assert good, m
    h = good[0]
    assert good == list(range(h, m + 1))  # upper set
    return h
tab = {26: 23, 28: 25, 30: 27, 32: 27, 34: 29, 36: 31, 38: 33, 40: 35, 100: 89, 1000: 889}
for m, v in tab.items():
    hv = h0(m)
    print("  h0(%d) = %d (claimed %d), m - h0 = %d" % (m, hv, v, m - hv))
    assert hv == v
maxdiff = 0
mindiff = 10
import math
for m in range(2, 2002, 2):
    hv = h0(m)
    # ceil(lambda*m - 1/2): use both bounds, they must agree
    t_lo = lam_lo * m - F(1, 2)
    t_hi = lam_hi * m - F(1, 2)
    ce_lo = -((-t_lo.numerator) // t_lo.denominator)
    ce_hi = -((-t_hi.numerator) // t_hi.denominator)
    assert ce_lo == ce_hi, m
    d = ce_lo - hv
    maxdiff = max(maxdiff, d)
    mindiff = min(mindiff, d)
    # (i): every integer h >= lambda*m - 1/2 is below
    assert below(max(ce_lo, 1), m) if ce_lo <= m else True
print("  even m <= 2000: ceil(lambda*m - 1/2) - h0(m) between %d and %d" % (mindiff, maxdiff))
assert mindiff >= 0 and maxdiff <= 1
# odd h parity: is h0(m) always odd? (c_(2k-1) = c_(2k))
odd_all = all(h0(m) % 2 == 1 for m in range(2, 402, 2))
print("  h0(m) odd for every even m <= 400:", odd_all)

print("== 5. the bound c_h < sqrt(2/(pi(h+1/2))) and its proof")
for k in range(1, 3000):
    lhs = F((4 * k + 5) * (2 * k + 1) ** 2, (4 * k + 1) * (2 * k + 2) ** 2)
    rhs = F(16 * k ** 3 + 36 * k ** 2 + 24 * k + 5, 16 * k ** 3 + 36 * k ** 2 + 24 * k + 4)
    assert lhs == rhs and lhs > 1
g_prev = None
for k in range(1, 3000):
    f = c(2 * k)
    g = (k + F(1, 4)) * f * f
    if g_prev is not None:
        assert g > g_prev
    g_prev = g
    assert g * PI_HI < 1      # g(k) < 1/pi
for h in range(1, 6000):
    assert c(h) ** 2 * PI_HI * (h + F(1, 2)) < 2
print("  asserted: the quotient identity (k < 3000), g increasing and < 1/pi (k < 3000), c_h^2*pi*(h+1/2) < 2 (h < 6000)")
print("  g(2999)*pi in", dec(g_prev * PI_LO, 12))

print("== 6. the planner's condition 0.009271*c_h <= 0.035*c_m (Remark J6 (b))")
def least_h(sv, m):
    return next(h for h in range(1, m + 1) if sv * c(h) <= F(35, 1000) * c(m))
row = {}
for m in range(26, 72, 2):
    row[m] = (least_h(s, m), least_h(s2, m))
print("  m: least h (s=0.009271, s=0.009270181):", {m: row[m] for m in row})
for m in (100, 200, 400, 1000):
    print("  m=%d: least h = %d and %d" % (m, least_h(s, m), least_h(s2, m)))
assert all(row[m] == (1, 1) for m in range(26, 36, 2))
assert all(row[m] == (3, 3) for m in range(36, 66, 2))
assert all(row[m] == (5, 5) for m in (66, 68, 70))
assert [least_h(s, m) for m in (100, 200, 400, 1000)] == [7, 13, 27, 69]
assert [least_h(s2, m) for m in (100, 200, 400, 1000)] == [7, 13, 27, 69]
print("  asserted: h = 1 for 26..34, 3 for 36..64, 5 for 66, 68, 70; 7, 13, 27, 69 at 100, 200, 400, 1000; both s")

print("== 7. test 4: against T24's NP(r) (the numbers typed by me from T24's Given line as I read it)")
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178, 22: 8206, 24: 30928}
claimed_q = {10: "2.3734", 12: "2.3734", 14: "2.2338", 16: "2.2338", 18: "2.2338", 20: "2.2317", 22: "2.3693", 24: "2.5146"}
claimed_h = {10: 10, 12: 12, 14: 12, 16: 12, 18: 12, 20: 12, 22: 12, 24: 14}
for r in range(2, 26, 2):
    b = F(46355, 10 ** 7) * 2 ** r
    assert NP[r] < b
    if r >= 10:
        q = b / NP[r]
        hs = [h for h in range(1, r + 1) if NP[r] < s * c(h) * 2 ** r]
        hl = max(hs)
        assert hs == list(range(1, hl + 1))
        q4 = F(round(q * 10 ** 4), 10 ** 4)
        print("  r=%d NP=%d bound=%s quotient=%s (claimed %s) largest h=%d (claimed %d)" % (r, NP[r], dec(b, 3), dec(q, 5), claimed_q[r], hl, claimed_h[r]))
        assert dec(q4, 4) == claimed_q[r]
        assert hl == claimed_h[r]
    else:
        print("  r=%d NP=%d bound=%s floor=%d" % (r, NP[r], dec(b, 3), b.numerator // b.denominator))
print("  asserted: NP(r) < 0.0046355*2^r for r = 2..24; the eight quotients; the eight largest h")

print("== 8. 1.182175*c_h and sqrt(m): the head's claims")
for m in (26, 28, 30, 32, 34, 36, 38):
    hv = h0(m)
    print("  m=%d: (1.182175*c_h)^2*m at h0=%d: %s ; at h0-1: %s ; at h0-2: %s" % (
        m, hv, dec(A * A * c(hv) ** 2 * m, 6), dec(A * A * c(hv - 1) ** 2 * m, 6), dec(A * A * c(hv - 2) ** 2 * m, 6)))
print("== 9. odd m example: 0.0046355*2^5 =", dec(F(46355, 10 ** 7) * 32, 6))
assert F(46355, 10 ** 7) * 32 < F(15, 100)
print("  1.182174603146 < 1.182175:", F(1182174603146, 10 ** 12) < A)
print("DONE")
