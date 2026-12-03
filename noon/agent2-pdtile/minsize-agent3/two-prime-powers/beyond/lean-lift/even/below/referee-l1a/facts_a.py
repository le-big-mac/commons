# facts_a.py (referee): Statements 1 to 4 and Steps 1, 2 on ranges, by fractions; and three side questions.
from fractions import Fraction as Fr
from math import comb, isqrt

PI_UP = Fr(31415926536, 10 ** 10)
PI_DN = Fr(31415926535, 10 ** 10)
N = 320

def Mx(r): return comb(r, r // 2)
c = {r: Fr(Mx(r), 2 ** r) for r in range(1, 2 * N + 3)}
def g(h): return Fr(comb(2 * h, h), 4 ** h)
def ceil2(n): return (n + 1) // 2
def R(m, t): return c[m - t] / c[m]

# ---- Statement 1
bad = {k: 0 for k in 'a b plan_even plan_odd c d1 d2 deq e'.split()}
for k in range(1, N + 1):
    if not (c[2 * k - 1] == c[2 * k] == g(k)): bad['a'] += 1
planodd = planeven = 0
for r in range(1, 2 * N + 1):
    q = c[r + 2] / c[r]
    if q != 1 - Fr(1, 2 * ceil2(r) + 2): bad['b'] += 1
    ok = (q == 1 - Fr(1, 2 * (r // 2) + 2))
    if r % 2 == 0: planeven += ok
    else: planodd += ok
    if not (c[r + 1] <= c[r] and ((c[r + 1] == c[r]) == (r % 2 == 1))): bad['c'] += 1
    if r > 1 and (c[r + 2] / c[r]) < (c[r + 1] / c[r - 1]): bad['b'] += 1      # the quotient does not fall
npairs = 0; neq = 0; nup = 0
for m in range(1, N + 1):
    for t in range(0, m):
        npairs += 1
        if R(m, t) < 1: bad['d1'] += 1
        a, b = R(m + 2, t), R(m, t)
        if a > b: bad['d2'] += 1
        eq = (a == b)
        neq += eq
        if eq != (t == 0 or (t == 1 and m % 2 == 0)): bad['deq'] += 1
        up = R(m + 1, t) > R(m, t)
        nup += up
        if up != (m % 2 == 0 and t % 2 == 1): bad['e'] += 1
print('Statement 1: (a) k <= %d, (b), (c) r <= %d, (d), (e) on %d pairs (m <= %d): exceptions %s' % (N, 2 * N, npairs, N, bad))
print('   the plan\'s formula with the floor: true for %d of %d even r and %d of %d odd r; equalities in (d): %d; rises in (e): %d' % (planeven, N, planodd, N, neq, nup))
print('   c_3/c_1 = %s, c_5/c_3 = %s' % (c[3] / c[1], c[5] / c[3]))

# ---- Statement 2
b2 = {k: 0 for k in 'a mono b room c_up c_lo c_last par'.split()}
prev = None
for h in range(1, 2001):
    gh = g(h); g2 = gh * gh
    if not (g2 * PI_UP * (2 * h + 1) > 2 and g2 * PI_DN * h < 1): b2['a'] += 1      # harder sides
    cur = (h * g2, (2 * h + 1) * g2)
    if prev and not (cur[0] > prev[0] and cur[1] < prev[1]): b2['mono'] += 1
    prev = cur
for m in range(1, 2 * N + 1):
    c2 = c[m] ** 2
    if m % 2 == 0: ok = c2 * PI_UP * (m + 1) > 2 and c2 * PI_DN * m < 2
    else: ok = c2 * PI_UP * (m + 2) > 2 and c2 * PI_DN * (m + 1) < 2
    if not ok: b2['b'] += 1
    # room: 1/(c_m sqrt m) > 1.253314  <=>  1 > 1.253314^2 c_m^2 m
    if not (Fr(1253314, 10 ** 6) ** 2 * c2 * m < 1): b2['room'] += 1
wallis_only_fails = 0
for m in range(1, N + 1):
    for t in range(0, m):
        r2 = R(m, t) ** 2
        a, b = ceil2(m - t), ceil2(m)
        if r2 > Fr(b, a): b2['c_up'] += 1
        if r2 < Fr(2 * b + 1, 2 * a + 1): b2['c_lo'] += 1
        if Fr(b, a) > Fr(m + 1, m - t): b2['c_last'] += 1
        mid = {(0, 0): Fr(m, m - t), (0, 1): Fr(m, m - t + 1), (1, 0): Fr(m + 1, m + 1 - t), (1, 1): Fr(m + 1, m - t)}[(m % 2, t % 2)]
        if mid != Fr(b, a): b2['par'] += 1
        # what Wallis' two-sided inequality alone gives: (b + 1/2)/a ; is that <= (m+1)/(m-t)?
        if Fr(2 * b + 1, 2 * a) > Fr(m + 1, m - t): wallis_only_fails += (1 if (m % 2 == 1 and t % 2 == 1) else 10 ** 9)
print('Statement 2: (a) h <= 2000 with its two monotonies, (b) and the room for m <= %d, (c) on the %d pairs: exceptions %s' % (2 * N, npairs, b2))
print('   pairs where the bound from the two-sided inequality alone, (b + 1/2)/a, is above (m+1)/(m-t): %d, all with m and t odd (a count of 10^9 or more would mean another parity)' % wallis_only_fails)
print('   1.253314^2 < pi/2:', Fr(1253314, 10 ** 6) ** 2 < PI_DN / 2)

# ---- Statement 3
def C(n, k):
    return comb(n, k) if 0 <= k <= n else 0
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
b3 = {k: 0 for k in 'a b b2 c c3'.split()}
for y in range(0, 61):
    for z in range(0, 61):
        if (y - z) % 2 == 0:
            s = sum(C(y, (y + s_) // 2) * C(z, (z + s_) // 2) for s_ in range(-min(y, z), min(y, z) + 1) if (s_ - y) % 2 == 0)
            if s != Z(y + z): b3['a'] += 1
ntr = 0; eqb = 0
for x in range(2, 31, 2):
    for y in range(2, 31, 2):
        for z in range(2, 31, 2):
            ntr += 1
            E = sum(C(x, (x + s_) // 2) * C(y, (y + s_) // 2) * C(z, (z + s_) // 2) for s_ in range(-30, 31, 2) if s_ != 0)
            bnd = C(x, x // 2 + 1) * (Z(y + z) - Z(y) * Z(z))
            if E > bnd: b3['b'] += 1
            if bnd * (x + 2) != x * Z(x) * (Z(y + z) - Z(y) * Z(z)): b3['b2'] += 1
            eqb += (E == bnd)
ntro = 0
for x in range(1, 30, 2):
    for y in range(1, 30, 2):
        for z in range(1, 30, 2):
            ntro += 1
            E = sum(C(x, (x + s_) // 2) * C(y, (y + s_) // 2) * C(z, (z + s_) // 2) for s_ in range(-29, 30, 2))
            if E > Mx(x) * Z(y + z): b3['c'] += 1
            E3 = sum(C(x, (x + s_) // 2) * C(y, (y + s_) // 2) * C(z, (z + s_) // 2) for s_ in range(-29, 30, 2) if abs(s_) >= 3)
            if E3 > C(x, (x + 3) // 2) * (Z(y + z) - 2 * Mx(y) * Mx(z)): b3['c3'] += 1
print('Statement 3: (a) the pairs y, z <= 60 of one parity; (b) %d ordered triples of even sizes <= 30 (equality in %d); (c) %d ordered triples of odd sizes <= 29: exceptions %s' % (ntr, eqb, ntro, b3))

# ---- Statement 4
b4 = 0; npr = 0; closest = 0
for a in range(1, N + 1):
    for b in range(1, N + 1):
        npr += 1
        lhs = (c[a] * c[b] / c[a + b]) ** 2
        rhs = Fr(2 * (a + b + 1), a * b) / PI_UP
        if not lhs < rhs: b4 += 1
        q = lhs / rhs
        if q > closest: closest = q; where = (a, b)
print('Statement 4: %d ordered pairs a, b <= %d: exceptions %d; the largest square of the quotient %.6f at %s' % (npr, N, b4, float(closest), where))
print('   at (1, 1): c_1 c_1/c_2 = %s, bound^2 = 6/pi > %.4f' % (c[1] * c[1] / c[2], float(6 / PI_UP)))

# ---- Step 1 and Step 2
def sqrt_up(fr, places=30):
    sc = 10 ** places
    return Fr(isqrt(fr.numerator * sc * sc // fr.denominator) + 1, sc)
def sqrt_dn(fr, places=30):
    sc = 10 ** places
    return Fr(isqrt(fr.numerator * sc * sc // fr.denominator), sc)
s1 = 0; s1m = 0; n1 = 0
for r in range(201, 642, 2):
    for t in range(6, 199, 2):
        n1 += 1
        if R(r, t) ** 2 > Fr(r + 1, r + 1 - t): s1 += 1
for r in range(7, 400, 2):
    for t in range(2, r, 2):
        # phi(r+2; t) <= phi(r; t): upper bound of the left, lower bound of the right
        if (r + 2) * (sqrt_up(Fr(r + 3, r + 3 - t)) - 1) > r * (sqrt_dn(Fr(r + 1, r + 1 - t)) - 1): s1m += 1
print('Step 1: R(r,t)^2 <= (r+1)/(r+1-t) on %d pairs (odd r 201..641, even t 6..198): exceptions %d; phi(r+2;t) <= phi(r;t) for odd r 7..399, even t 2..r-1: exceptions %d' % (n1, s1, s1m))
s2 = 0; n2 = 0; worst = 0
gg = [g(h) for h in range(0, 400)]
for r in range(1, 640, 2):
    h = (r + 1) // 2
    for k in range(2, 420):
        n2 += 1
        rho = gg[max(1, h - k + 1)] / gg[h]
        psi_dn = 2 * (k - 1) * sqrt_dn(PI_DN * (2 * k - 1))
        v = r * (rho - 1)
        if not v < psi_dn: s2 += 1
        q = v / psi_dn
        if q > worst: worst = q; ww = (r, k)
print('Step 2: r (rho_k(r) - 1) < psi(k) for odd r = 1..639 and k = 2..419 (%d pairs, both cases and the border): exceptions %d; the largest quotient %.4f at (r, k) = %s' % (n2, s2, float(worst), ww))

# ---- side questions
w = {}
for line in open('w_a.txt'):
    k, cc = line.split(); w[int(k)] = int(cc)
def WK(K): return sum(Fr(w[k], 2 ** (k - 1)) for k in range(4, K + 1))
# (1) the least K for which W_K + 2^(1-K/3)/(2^(1/3)-1) <= 0.1901091160 (what (iii) takes of the weights, with the count bound)
#     tail_K < 7.7 * 2^(-K/3); test with cubes: (target - W_K)^3 * 2^K >= 7.7^3
target = Fr(1901091160, 10 ** 10)
for K in range(100, 140):
    d = target - WK(K)
    if d > 0 and d ** 3 * 2 ** K >= Fr(77, 10) ** 3:
        print('side 1: W_K + 7.7*2^(-K/3) <= 0.1901091160 first at K = %d (at K = 100 the sum is %.12f)' % (K, float(WK(100)) + 7.7 * 2 ** (-100 / 3)))
        break
# (2) the planner's form 0.190110 + c/r for large r: U/M by the weights (Statement 6 (vi): u_400 <= U/M <= u_400 + 5.7e-40 sqrt(r+2))
c0 = Fr(190110, 10 ** 6)
def u400(r):
    h = (r + 1) // 2
    tot = Fr(0); Rk = Fr(1)
    for k in range(2, 401):
        i = h - k + 2
        Rk *= Fr(2 * i, 2 * i - 1)          # g(h-k+1)/g(h)
        if w[k]:
            tot += Fr(w[k], 2 ** (k - 1)) * Rk
    return tot
for r in (20001, 100001, 500001, 900001, 1000001):
    lo = u400(r)
    up = lo + Fr(57, 10 ** 41) * sqrt_up(Fr(r + 2))
    print('side 2: r = %d: r (U/M - 0.190110) lies between %.6f and %.6f ; r (U/M - W) about %.6f' % (r, float(r * (lo - c0)), float(r * (up - c0)), float(r * (lo - WK(400)))))
print('   0.190110 - W = %.6e ; A/(0.190110 - W) = %.0f' % (float(c0 - WK(400)), 0.793415325728884 / float(c0 - WK(400))))
