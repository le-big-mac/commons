"""Referee of the combination, part B.  The table of P3's Theorem 3 and the conditions (C1) to (C3) of its Theorem 6,
written from the texts' formulas (p3/result.final.md statements 3 and 6; kwall/combination-wall.md sections 2, 3),
in exact fractions.  Written before reading p3/table_s.py or anything in referee-p3/.

TAKEN, not rewritten (said in the report):
  from kwall/w3/layer.py (imported): xi(n), X(n,'B'), U2, XI_ALL, WP_INF, U1S (it parses quarter/one/table.out and e1's sums)
  from kwall/mine/combine_all.py (copied by hand): the table XW1 of W1's bounds for 10..30 elements, the formula Phi,
       the rows with a size above 240 (row_inf), h* = c_(n-2)/2 up to 46 and c_n beyond
  from kpairs/p3/parts.out (parsed): the fractions NO3, R1S, R1A, REST
WRITTEN ANEW: c_n, t_1, the product bound, Lemma D's form, U with s, y* with s, the routes R and P, fixed points,
  the least kappa, the checks of (C1) to (C3), all comparisons.
usage: b-table.py s1 s2 ...   (fractions)"""
import sys, re, math
from fractions import Fraction as Fr
from math import comb
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kwall/w3')
import layer as L3

# ---- my own c_n and t_1 (from the definitions) ----
def c(n): return Fr(comb(n, n // 2), 2 ** n)
def pw(n, w): return Fr(comb(n, (n + w) // 2), 2 ** n) if (n + w) % 2 == 0 and abs(w) <= n else Fr(0)
def t1(n1, n2):  # P(sigma_1 = sigma_2 != 0)
    return sum(pw(n1, w) * pw(n2, w) for w in range(-min(n1, n2), min(n1, n2) + 1) if w != 0)
for a in (2, 4, 6, 10, 28, 100):
    assert c(a) == L3.c(a)
    for b in (2, 6, 10, 30): assert t1(a, b) == L3.t1(a, b)

# ---- constants of P3 from parts.out ----
PO = open('/home/agent3/lean/lift-check/even/kpairs/p3/parts.out').read()
def frac(name):
    m = re.search(r'^%s = (\d+)/(\d+) = ' % name, PO, re.M); return Fr(int(m.group(1)), int(m.group(2)))
NO3, R1S, R1A, REST = frac('NO3'), frac('R1S'), frac('R1A'), frac('REST')
T3S, T3A = R1S + REST, R1A + REST
print('T3S = %.15f  T3A = %.15f  NO3 = %.15f  REST = %.15f' % (float(T3S), float(T3A), float(NO3), float(REST)))
print('NO3 + R1S + REST == U_1* of e1 (layer.U1S, from keven/e1/sums_small.out):', NO3 + R1S + REST == L3.U1S, ' U_1* = %.15f' % float(L3.U1S))
print('NO3 + R1A + REST == 218474/10^7 exactly:', NO3 + R1A + REST == Fr(218474, 10 ** 7), ' value %.15f' % float(NO3 + R1A + REST))
KE2 = Fr(176773, 10 ** 6)
U2 = L3.U2
N = 240
XW1 = {10: Fr(17,256), 12: Fr(63,1024), 14: Fr(289,4096), 16: Fr(631,8192), 18: Fr(10659,131072), 20: Fr(24421,262144),
       22: Fr(96611,1048576), 24: Fr(812941,8388608), 26: Fr(3232973,33554432), 28: Fr(12892379,134217728), 30: Fr(53795249,536870912)}
def xs(n):
    if n <= 4: return Fr(0)
    if n in (6, 8): return Fr(1, 32)
    return min(XW1[n], L3.X(n, 'B')) if n in XW1 else L3.X(n, 'B')
def hs(n):
    if n == 2: return Fr(0)
    return c(n - 2) / 2 if n <= 46 else c(n)
assert xs(6) == Fr(1,32) and xs(10) == Fr(17,256) and hs(6) == Fr(3,16) and hs(10) == Fr(35,256)
A6 = Fr(1, 6)
def Phi(tt, c1, c2, y1, y2):
    h1, h2 = min(Fr(1,4), c1), min(Fr(1,4), c2)
    return tt + A6 * (c1 * c2 + y1 * y2) + (1 + A6) * (max(h1 * y2 + y1 * c2, c1 * y2 + y1 * h2) + y1 * y2)

def build(s):
    def ys(n): return Fr(0) if n <= 8 else min(s, xs(n))
    def lemD(a, b):   # a is "s", b is "e"
        return xs(a) * c(b) + xs(a) * xs(b) + hs(a) * xs(b) + (c(a) - hs(a)) * ys(b)
    rows = {}
    info = dict(ymin_is_x=[], gD=0, gprod=0, geq=0)
    for n in range(10, N + 1, 2):
        if not (s < xs(n)): info['ymin_is_x'].append(n)
    for a in range(2, N + 1, 2):
        for b in range(a, N + 1, 2):
            gp = xs(a) * c(b) + c(a) * xs(b) + xs(a) * xs(b)
            gd = max(lemD(a, b), lemD(b, a))
            g = min(gp, gd)
            if gd < gp: info['gD'] += 1
            elif gd > gp: info['gprod'] += 1
            else: info['geq'] += 1
            U = s + (T3S if a + b <= 8 else T3A)
            tt = t1(a, b)
            rows[(a, b)] = dict(t=tt, U=U, z=c(a) * c(b), g=g, P=Phi(tt, c(a), c(b), L3.xi(a), L3.xi(b)) + U + U2, gsrc=('D' if gd < gp else 'prod'))
    cN = c(N); XINF = L3.XI_ALL + L3.WP_INF
    for a in list(range(2, N + 1, 2)) + [None]:
        if a is None: c1, x1, y1, tt = cN, XINF, L3.XI_ALL, cN
        else: c1, x1, y1, tt = c(a), xs(a), L3.xi(a), cN * (1 - c(a))
        c2, x2, y2 = cN, XINF, L3.XI_ALL
        U = s + T3A
        rows[(a if a is not None else '>240', '>240')] = dict(t=tt, U=U, z=c1 * c2, g=x1 * c2 + c1 * x2 + x1 * x2, P=Phi(tt, c1, c2, y1, y2) + U + U2, gsrc='prod')
    return rows, info
def Rv(p, k): return p['t'] + p['U'] + p['z'] * k + p['g'] * (1 + k)
def kR(p): return (p['t'] + p['U'] + p['g']) / (1 - p['z'] - p['g'])
def up12(x): return Fr(-((-x.numerator * 10 ** 12) // x.denominator), 10 ** 12)   # ceiling at the twelfth place
def up6(x): return Fr(-((-x.numerator * 10 ** 6) // x.denominator), 10 ** 6)
def dec(x, k=15):  # truncated decimal (toward zero) of a nonnegative fraction
    q = x.numerator * 10 ** k // x.denominator
    return '%d.%0*d' % (q // 10 ** k, k, q % 10 ** k)
def nearest(x, k=9):
    q = (2 * x.numerator * 10 ** k + x.denominator) // (2 * x.denominator)
    return '%d.%0*d' % (q // 10 ** k, k, q % 10 ** k)

ROUTES = {}
for sarg in sys.argv[1:]:
    s = Fr(sarg)
    rows, info = build(s)
    print('\n==== s = %s = %s ; rows: %d' % (sarg, dec(s, 9), len(rows)))
    slope = max(p['z'] + p['g'] for p in rows.values())
    print('largest slope zeta + g: %s (below 1: %s)' % (dec(slope, 9), slope < 1))
    print('n >= 10 (to 240) with s >= x*(n) (y* = x* there): %s ; g: Lemma D smaller in %d rows, product smaller in %d, equal in %d (of the %d rows with both sizes <= 240)' % (info['ymin_is_x'], info['gD'], info['gprod'], info['geq'], info['gD'] + info['gprod'] + info['geq']))
    k3 = KE2
    others = {k: p for k, p in rows.items() if k != (2, 2)}
    # least kappa at which each other row passes
    thr = {k: min(kR(p), p['P']) for k, p in others.items()}
    theta = max(thr.values()); kth = [k for k, v in thr.items() if v == theta]
    top = sorted(thr.items(), key=lambda kv: -kv[1])[:6]
    print('theta(s) = least kappa at which all rows other than (2,2) pass = %s at %s ; next: %s' % (dec(theta), kth, ['%s %s' % (k, nearest(v, 9)) for k, v in top]))
    A22 = s + Fr(1, 8) + T3S + k3 / 4
    kR22 = kR(rows[(2, 2)])
    assert kR22 == Fr(4, 3) * (Fr(1, 8) + s + T3S)
    thr22 = min(A22, kR22)
    print('row (2,2): s + 1/8 + T3S + kappa_3/4 = %s (nearest 9: %s); fixed point of R_(2,2) = %s' % (dec(A22), nearest(A22), dec(kR22)))
    kleast = max(KE2, theta, thr22)
    binding = 'floor 0.176773' if kleast == KE2 else ('(2,2) via ' + ('kappa_3 floor' if A22 <= kR22 else 'route R') if kleast == thr22 else str(kth) + (' route R' if kR(rows[kth[0]]) <= rows[kth[0]]['P'] else ' route P'))
    print('LEAST kappa (kappa_3 = 0.176773) = %s ; binding: %s' % (dec(kleast), binding))
    kp = up12(kleast)
    print('kappa rounded UP at the twelfth place: %s ; K_even < %s (1 + kappa rounded up at the sixth)' % (dec(kp, 12), dec(up6(1 + kleast), 6)))
    # exact checks at the printed kappa
    def check(k, k3):
        C1 = k >= KE2 and k3 >= KE2
        rho = {key: min(Rv(p, k), p['P']) for key, p in others.items()}
        mx = max(rho.values()); kmx = [key for key, v in rho.items() if v == mx]
        C2a = mx <= k; C2b = mx - s <= k3
        C3a = Fr(1, 8) + T3S + k3 / 4 <= k3
        C3b = min(s + Fr(1, 8) + T3S + k3 / 4, Rv(rows[(2, 2)], k)) <= k
        return C1, C2a, C2b, C3a, C3b, mx, kmx, rho
    C1, C2a, C2b, C3a, C3b, mx, kmx, rho = check(kp, k3)
    print('at kappa = %s, kappa_3 = 0.176773: C1 %s; C2 (rho <= kappa) %s; C2 (rho - s <= kappa_3) %s [max rho - s = %s]; C3 first %s; C3 second %s' % (dec(kp, 12), C1, C2a, C2b, dec(mx - s), C3a, C3b))
    print('   largest other row min(R(kappa), P) at this kappa: %s = %s (nearest 9: %s); margin kappa - it = %.3e ; margin kappa - (2,2) value = %.3e' % (kmx, dec(mx), nearest(mx), float(kp - mx), float(kp - A22)))
    # one unit below at the twelfth place must fail
    kq = kp - Fr(1, 10 ** 12)
    q = check(kq, k3)
    print('   one unit lower (kappa = %s): C1 %s C2a %s C2b %s C3a %s C3b %s' % (dec(kq, 12), q[0], q[1], q[2], q[3], q[4]))
    # routes at the printed kappa
    rt = {}
    for key, p in rows.items():
        r, pp = Rv(p, kp), p['P']
        rt[key] = ('R' if r <= kp else '-') + ('P' if pp <= kp else '-') + ('|minR' if r <= pp else '|minP')
    ROUTES[sarg] = rt
    cnt = {}
    for v in rt.values(): cnt[v] = cnt.get(v, 0) + 1
    print('   routes at this kappa (R passes / P passes | which is the smaller):', sorted(cnt.items()))
    # the four rows by the formulas
    for key in [(2, 2), (6, 10), (6, 6), (2, 10)]:
        p = rows[key]
        print('   row %s: t1 = %s, U = %s, zeta = %s, g = %s (%s) = %s, fixed point of R = %s, R(kappa) = %s, P = %s' % (key, p['t'], dec(p['U'], 12), p['z'], dec(p['g'], 12), p['gsrc'], p['g'] if p['g'].denominator < 10**9 else '(long)', dec(kR(p)), dec(Rv(p, kp)), dec(p['P'])))
    # what a free kappa_3 would give: least kappa over kappa_3 >= (4/3)(1/8+T3S), with rho - s <= kappa_3
    k3min = Fr(4, 3) * (Fr(1, 8) + T3S)
    # kappa(k3) = max(theta, min(s+1/8+T3S+k3/4, kR22)); need max rho(kappa) - s <= k3
    best = None
    kfree = max(theta, min(s + Fr(1, 8) + T3S + k3min / 4, kR22))
    print('   if kappa_3 were free: (4/3)(1/8 + T3S) = %s ; then (2,2) gives %s ; least kappa = max(theta, that) = %s ; gain against the least kappa = %s' % (dec(k3min), dec(s + Fr(1, 8) + T3S + k3min / 4), dec(kfree), dec(kleast - kfree)))
    k3need = 4 * (theta - s - Fr(1, 8) - T3S)
    print('   kappa_3 at which the (2,2) value equals theta: %s ; max rho - s at kappa = theta: %s' % (dec(k3need) if k3need > 0 else 'negative', dec(theta - s)))
# compare the routes between the lines
keys = list(ROUTES)
if len(keys) > 1:
    print('\n==== routes compared between the lines (which of R, P pass at the line\'s kappa; which is the smaller)')
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            a, b = ROUTES[keys[i]], ROUTES[keys[j]]
            diff = [k for k in a if a[k] != b[k]]
            print('  %s against %s: rows whose pattern differs: %d %s' % (keys[i], keys[j], len(diff), [(k, a[k], b[k]) for k in diff[:12]]))
# the limit
from decimal import Decimal, getcontext
getcontext().prec = 40
PI = Decimal('3.14159265358979323846264338327950288419716939937510')
r = (Decimal(2) / PI).sqrt()
for x, bnd in (('1.182175', '0.94324'), ('1.186869', '0.94699'), ('1.188039', '0.94792')):
    v = r * Decimal(x)
    print('sqrt(2/pi) * %s = %s  <  %s : %s' % (x, str(v)[:22], bnd, v < Decimal(bnd)))
