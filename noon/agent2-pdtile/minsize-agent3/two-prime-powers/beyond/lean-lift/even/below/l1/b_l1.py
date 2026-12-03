# b_l1.py : the facts (B1) to (B4) on ranges, in exact fractions (pi enters through rational bounds), and the
# pieces of the proof of Lemma Uo on ranges.
#   c_r = M(r)/2^r, M(r) = C(r, floor(r/2)); g(h) = C(2h, h)/4^h; R(m, t) = c_(m-t)/c_m (0 <= t <= m-1).
import sys, time
from fractions import Fraction as Fr
from math import comb, isqrt

t0 = time.time()
PI_UP = Fr(31415926536, 10 ** 10)
PI_DN = Fr(31415926535, 10 ** 10)
NMAX = 1200
c = [None] + [Fr(comb(r, r // 2), 2 ** r) for r in range(1, NMAX + 3)]
def g(h):
    return Fr(comb(2 * h, h), 4 ** h)
ceil2 = lambda r: (r + 1) // 2

# ---------- (B1)
bad_eq = sum(1 for k in range(1, NMAX // 2 + 1) if c[2 * k - 1] != c[2 * k] or c[2 * k] != g(k))
ceil_ok = sum(1 for r in range(1, NMAX + 1) if c[r + 2] / c[r] == 1 - Fr(1, 2 * ceil2(r) + 2))
floor_ok_even = sum(1 for r in range(2, NMAX + 1, 2) if c[r + 2] / c[r] == 1 - Fr(1, 2 * (r // 2) + 2))
floor_ok_odd = sum(1 for r in range(1, NMAX + 1, 2) if c[r + 2] / c[r] == 1 - Fr(1, 2 * (r // 2) + 2))
print("(B1) c_(2k-1) = c_(2k) = g(k) for k = 1..%d: %d exceptions" % (NMAX // 2, bad_eq))
print("     c_(r+2)/c_r = 1 - 1/(2 ceil(r/2) + 2): true for %d of the %d r from 1 to %d" % (ceil_ok, NMAX, NMAX))
print("     the plan's 1 - 1/(2 floor(r/2) + 2): true for %d of the %d even r and for %d of the %d odd r" % (
    floor_ok_even, NMAX // 2, floor_ok_odd, NMAX // 2))
print("     r = 1: c_3/c_1 = %s, plan's formula %s; r = 3: c_5/c_3 = %s, plan's formula %s" % (c[3] / c[1], 1 - Fr(1, 2), c[5] / c[3], 1 - Fr(1, 4)))
MM = 420
def R(m, t):
    return c[m - t] / c[m]
viol2 = 0; eq2 = 0; eq2_other = 0; n2 = 0
rise1 = 0; rise1_other = 0; fall1_missing = 0; n1 = 0
below1 = 0
for m in range(1, MM + 1):
    for t in range(0, m):
        n2 += 1
        a, b = R(m + 2, t), R(m, t)
        if b < 1:
            below1 += 1
        if a > b:
            viol2 += 1
        if a == b:
            eq2 += 1
            if not (t == 0 or (t == 1 and m % 2 == 0)):
                eq2_other += 1
        elif t == 0 or (t == 1 and m % 2 == 0):
            eq2_other += 1
        n1 += 1
        a1 = R(m + 1, t)
        if a1 > b:
            rise1 += 1
            if not (m % 2 == 0 and t % 2 == 1):
                rise1_other += 1
        elif m % 2 == 0 and t % 2 == 1:
            fall1_missing += 1
print("     R(m+2,t) <= R(m,t) for 1 <= m <= %d, 0 <= t <= m-1: %d pairs, %d violations; R < 1 in %d;" % (MM, n2, viol2, below1))
print("     equality in %d pairs; pairs where 'equality iff t = 0 or (t = 1 and m even)' fails: %d" % (eq2, eq2_other))
print("     one step: R(m+1,t) > R(m,t) in %d pairs; pairs where 'iff m even and t odd' fails: %d" % (rise1, rise1_other + fall1_missing))

# ---------- (B2)
HM = 3000
gg = Fr(1)
badw = 0; badmono = 0
prev_lo = None; prev_hi = None
for h in range(1, HM + 1):
    gg = gg * (2 * h - 1) / (2 * h)
    sq = gg * gg
    # 1/(pi (h + 1/2)) < g(h)^2 < 1/(pi h)
    if not (sq * PI_UP * h < 1 and sq * PI_DN * (h + Fr(1, 2)) > 1):
        badw += 1
    lo = h * sq; hi = (h + Fr(1, 2)) * sq
    if prev_lo is not None and not (lo > prev_lo and hi < prev_hi):
        badmono += 1
    prev_lo, prev_hi = lo, hi
print("(B2) 1/(pi(h+1/2)) < g(h)^2 < 1/(pi h) for h = 1..%d (pi between 3.1415926535 and 3.1415926536): %d exceptions;" % (HM, badw))
print("     h g(h)^2 rises and (h+1/2) g(h)^2 falls at every step: %d exceptions; at h = %d: pi*h*g^2 = %.9f, pi*(h+1/2)*g^2 = %.9f" % (
    badmono, HM, float(PI_DN * prev_lo), float(PI_DN * prev_hi)))
badc = 0; badroom = 0; least_room = None
for m in range(1, NMAX + 1):
    sq = c[m] * c[m]
    if m % 2 == 0:
        okm = sq * PI_UP * m < 2 and sq * PI_DN * (m + 1) > 2
    else:
        okm = sq * PI_UP * (m + 1) < 2 and sq * PI_DN * (m + 2) > 2
    if not okm or not sq * PI_UP * m < 2:
        badc += 1
    # room = 1/(c_m sqrt m) - 1 > 0.253314  <=>  1/(c_m^2 m) > 1.253314^2
    room_ok = 1 / (sq * m) > Fr(1253314, 10 ** 6) ** 2
    if not room_ok:
        badroom += 1
    rm = float(1 / (sq * m)) ** 0.5 - 1
    if least_room is None or rm < least_room[0]:
        least_room = (rm, m)
print("     sqrt(2/(pi(m+1))) < c_m < sqrt(2/(pi m)) (m even), sqrt(2/(pi(m+2))) < c_m < sqrt(2/(pi(m+1))) (m odd), m = 1..%d: %d exceptions;" % (NMAX, badc))
print("     room 1/(c_m sqrt m) - 1 > 0.253314: %d exceptions; least (floating) %.7f at m = %d; (pi/2) > 1.253314^2: %s" % (
    badroom, least_room[0], least_room[1], PI_DN / 2 > Fr(1253314, 10 ** 6) ** 2))
v1 = v2 = v3 = 0; eqA = 0; n = 0; closest = None
for m in range(1, MM + 1):
    for t in range(0, m):
        n += 1
        r2 = R(m, t) ** 2
        A = Fr(ceil2(m), ceil2(m - t))
        if r2 > A:
            v1 += 1
        if r2 == A:
            eqA += 1
        if A > Fr(m + 1, m - t):
            v2 += 1
        if r2 < Fr(2 * ceil2(m) + 1, 2 * ceil2(m - t) + 1):
            v3 += 1
        if t >= 1:
            q = r2 / Fr(m + 1, m - t)
            if closest is None or q > closest[0]:
                closest = (q, m, t)
print("     R(m,t)^2 <= ceil(m/2)/ceil((m-t)/2) <= (m+1)/(m-t) for 1 <= m <= %d, 0 <= t <= m-1 (%d pairs): %d and %d violations;" % (MM, n, v1, v2))
print("     equality in the first in %d pairs (those with ceil((m-t)/2) = ceil(m/2): %d); lower bound R^2 >= (2ceil(m/2)+1)/(2ceil((m-t)/2)+1): %d violations;" % (
    eqA, sum(1 for m in range(1, MM + 1) for t in range(0, m) if ceil2(m - t) == ceil2(m)), v3))
print("     closest to (m+1)/(m-t) with t >= 1: R^2/((m+1)/(m-t)) = %.6f at m = %d, t = %d" % (float(closest[0]), closest[1], closest[2]))

# ---------- (B3)
def Zf(r):
    return comb(r, r // 2) if r % 2 == 0 else 0
YM = 70
badv = 0; nv = 0
for y in range(0, YM + 1):
    for z in range(0, YM + 1):
        tot = 0
        for s in range(-min(y, z), min(y, z) + 1):
            if (y + s) % 2 == 0 and (z + s) % 2 == 0:
                tot += comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
        nv += 1
        if tot != Zf(y + z):
            badv += 1
print("(B3) sum_s C(y,(y+s)/2) C(z,(z+s)/2) = Z(y+z) for 0 <= y, z <= %d (%d pairs, both parities; Z = 0 for an odd sum): %d exceptions" % (YM, nv, badv))
XM = 40
be = bo = 0; ne = no = 0; tight_e = None; tight_o = None; be2 = 0
for x in range(1, XM + 1):
    for y in range(1, XM + 1):
        if (x - y) % 2:
            continue
        for z in range(1, y + 1):
            if (x - z) % 2:
                continue
            lim = min(x, y, z)
            E = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
                    for s in range(-lim, lim + 1) if (x + s) % 2 == 0 and s != 0)
            if x % 2 == 0:
                ne += 1
                bd = Zf(x) * (Zf(y + z) - Zf(y) * Zf(z))
                bd2 = comb(x, x // 2 + 1) * (Zf(y + z) - Zf(y) * Zf(z))
                if E > bd2:
                    be2 += 1
                if E > bd:
                    be += 1
                q = Fr(E, bd)
                if tight_e is None or q > tight_e[0]:
                    tight_e = (q, x, y, z)
            else:
                no += 1
                bd = comb(x, x // 2) * Zf(y + z)
                if E > bd:
                    bo += 1
                q = Fr(E, bd)
                if tight_o is None or q > tight_o[0]:
                    tight_o = (q, x, y, z)
# (O6): the sum over the odd s with |s| >= 3, three odd sizes
bo3 = 0; no3 = 0
for x in range(1, XM + 1, 2):
    for y in range(1, XM + 1, 2):
        for z in range(1, y + 1, 2):
            lim = min(x, y, z)
            E3 = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
                     for s in range(-lim, lim + 1) if s % 2 and abs(s) >= 3)
            no3 += 1
            bd3 = (comb(x, (x + 3) // 2) if x >= 3 else 0) * (Zf(y + z) - 2 * comb(y, y // 2) * comb(z, z // 2))
            if E3 > bd3:
                bo3 += 1
print("     three odd sizes, the sum over |s| >= 3 (%d triples): <= C(x,(x+3)/2) (Z(y+z) - 2 M(y) M(z)): %d violations" % (no3, bo3))
print("     three even sizes x, y >= z up to %d (%d triples, every class as x): |E| <= C(x,x/2+1)(Z(y+z)-Z(y)Z(z)) <= Z(x)(Z(y+z)-Z(y)Z(z)): %d and %d violations; largest |E|/bound %.5f at %s"
      % (XM, ne, be2, be, float(tight_e[0]), tight_e[1:]))
print("     three odd sizes (%d triples): |E| <= M(x) Z(y+z): %d violations; largest |E|/bound %.5f at %s" % (no, bo, float(tight_o[0]), tight_o[1:]))

# ---------- (B4)
AM = 400
b4 = 0; n4 = 0; cl = None
for a in range(1, AM + 1):
    for b in range(a, AM + 1):
        n4 += 1
        lhs2 = (c[a] * c[b] / c[a + b]) ** 2
        rhs2 = Fr(2 * (a + b + 1), a * b) / PI_UP          # a lower bound for the square of the right side
        if not lhs2 < rhs2:
            b4 += 1
        q = lhs2 / rhs2
        if cl is None or q > cl[0]:
            cl = (q, a, b)
print("(B4) c_a c_b/c_(a+b) < sqrt(2(a+b+1)/(pi a b)) for 1 <= a <= b <= %d (%d pairs; squares, pi <= 3.1415926536): %d violations; closest: square of the quotient %.6f at (a, b) = %s"
      % (AM, n4, b4, float(cl[0]), cl[1:]))

# ---------- pieces of the proof of Lemma Uo
S = 10 ** 30
def sqrt_up(x):
    return Fr(isqrt(x.numerator * x.denominator * S * S) + 1, x.denominator * S)
def sqrt_dn(x):
    return Fr(isqrt(x.numerator * x.denominator * S * S), x.denominator * S)
# (P1) for odd r and even t, 2 <= t <= r-1: R(r,t)^2 <= (r+1)/(r+1-t)   [so r(R-1) <= phi(r;t)]
# (P2) phi(r; t) = r (sqrt((r+1)/(r+1-t)) - 1) falls from r to r+2 (t >= 2)
# (P3) for k > 100 and odd r >= 201: r (rho_k(r) - 1) <= psi(k) = 2(k-1) sqrt(pi(2k-1)), rho_k(r) = g(max(1,h-k+1))/g(h), h = (r+1)/2
p1 = p2 = 0; n12 = 0
for r in range(201, 1200, 2):
    for t in range(2, 199, 2):
        n12 += 1
        if R(r, t) ** 2 > Fr(r + 1, r + 1 - t):
            p1 += 1
        # phi(r+2;t) <= phi(r;t): compare an upper bound of the first with a lower bound of the second
        if (r + 2) * (sqrt_up(Fr(r + 3, r + 3 - t)) - 1) > r * (sqrt_dn(Fr(r + 1, r + 1 - t)) - 1):
            p2 += 1
print("(P1) R(r,t)^2 <= (r+1)/(r+1-t) for odd r = 201..1199, even t = 2..198 (%d pairs): %d violations" % (n12, p1))
print("(P2) phi(r+2; t) <= phi(r; t) on the same pairs: %d violations" % p2)
p2s = 0; ns = 0
for r in range(5, 200, 2):
    for t in range(2, r, 2):
        ns += 1
        if (r + 2) * (sqrt_up(Fr(r + 3, r + 3 - t)) - 1) > r * (sqrt_dn(Fr(r + 1, r + 1 - t)) - 1):
            p2s += 1
print("     and for odd r = 5..199, even t = 2..r-1 (%d pairs): %d violations" % (ns, p2s))
p3 = 0; n3 = 0; cl3 = None
gl = [Fr(1)]
for h in range(1, 1300):
    gl.append(gl[-1] * (2 * h - 1) / (2 * h))
for r in list(range(5, 1001, 2)) + [1201, 1601, 2001, 2401]:
    h = (r + 1) // 2
    for k in range(2 if r < 1001 else 101, 401 if r < 1001 else 1300):
        n3 += 1
        rho = gl[max(1, h - k + 1)] / gl[h]
        lhs = r * (rho - 1)
        # lhs <= psi(k)  <=>  lhs^2 <= 4 (k-1)^2 pi (2k-1); pi from below
        rhs2 = 4 * (k - 1) ** 2 * PI_DN * (2 * k - 1)
        if lhs * lhs > rhs2:
            p3 += 1
        q = lhs * lhs / rhs2
        if cl3 is None or q > cl3[0]:
            cl3 = (q, r, k)
print("(P3) r (rho_k(r) - 1) <= psi(k) for odd r = 5..999 with k = 2..400, and r = 1201, 1601, 2001, 2401 with k = 101..1299 (%d pairs): %d violations; closest: quotient %.4f at r = %d, k = %d"
      % (n3, p3, float(cl3[0]) ** 0.5, cl3[1], cl3[2]))
# (P4) lambda(x) = ((1-x)^(-1/2) - 1)/x rises (a grid), lambda(1/2) < 0.83
lam_prev = None; p4 = 0
for i in range(1, 1000):
    x = Fr(i, 1000)
    lam_lo = (sqrt_dn(1 / (1 - x)) - 1) / x
    lam_hi = (sqrt_up(1 / (1 - x)) - 1) / x
    if lam_prev is not None and lam_lo < lam_prev:
        p4 += 1
    lam_prev = lam_hi
print("(P4) lambda(x) rises along x = 0.001, ..., 0.999: %d violations (bounds 1e-30 apart); lambda(1/2) < 0.83: %s" % (
    p4, (sqrt_up(Fr(2)) - 1) * 2 < Fr(83, 100)))
print("seconds %.1f" % (time.time() - t0))
