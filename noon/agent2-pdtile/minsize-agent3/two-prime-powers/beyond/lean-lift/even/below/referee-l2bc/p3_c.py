# (P3) by the referee: (A) the final numbers of the cases that are not heavy, exact fractions, every root rounded up
# (30 places), pi taken from below; (B) the exact rows of those cases by my rule functions against the estimates.
# usage: p3_c.py numberfile out.json [sizes ...] [--consts nu_n nu_d U_n U_d ub_n ub_d]
import sys, json, time
from math import isqrt
from fractions import Fraction as F
from lazy_c import *

args = sys.argv[1:]
path, out = args[0], args[1]
rest = args[2:]
K = Consts()
if '--consts' in rest:
    i = rest.index('--consts'); c = [int(v) for v in rest[i + 1:i + 7]]
    K = Consts(nu=F(c[0], c[1]), U=F(c[2], c[3]), ub=F(c[4], c[5]))
    rest = rest[:i] + rest[i + 7:]
sizes = [int(a) for a in rest]
T = TabLazy(path, K)
nu, U, W, V = K.nu, K.U, K.W, K.V
PI_LO = F(314159265358979, 10 ** 14)       # below pi
PREC = 10 ** 30
def rt(fr):                                 # square root rounded up at 30 places
    n = fr.numerator * PREC * PREC; d = fr.denominator
    q = -((-n) // d)                        # ceil
    s = isqrt(q)
    if s * s < q: s += 1
    return F(s, PREC)
def six(fr):
    n = fr.numerator * 10 ** 6
    d = -((-n) // fr.denominator)
    return '%d.%06d' % (d // 10 ** 6, d % 10 ** 6)

# constants for all sizes, from the table (integers)
th_tab = max(F(T.b[r], T.Z[r]) for r in range(2, 201, 2))
w_tab = max(F(T.b[r], T.M[r]) for r in range(1, 201, 2))
v_tab = max(F(T.os[r], T.M[r]) for r in range(3, 201, 2))
assert th_tab <= 1 + U or True
theta = max(th_tab, 1 + U); w = max(w_tab, W); v = max(F(-((-v_tab.numerator * 10 ** 6) // v_tab.denominator), 10 ** 6), V)
print('theta* = %s (table %s), w* = %s (table %s), v* = %s (table %s)' % (six(theta), six(th_tab), six(w), six(w_tab), six(v), six(v_tab)))
assert all(T.b[r] <= theta * T.Z[r] for r in range(2, 201, 2))
assert all(T.O[r] <= (theta - 1) * T.Z[r] for r in range(2, 201, 2))
assert all(T.b[r] <= w * T.M[r] and T.os[r] <= v * T.M[r] for r in range(3, 201, 2)) and T.b[1] == 0
K3 = (w * w + 2 * w * v - v * v) / 2 + (theta - 1) * w * w
print('K3 =', six(K3), 'exact', K3)
def Kf(n0, c0):
    assert n0 >= 2 * c0
    return rt(F(2 * (n0 + 1), 1) / (PI_LO * c0 * (n0 - c0)))
def G(m0, s0):
    assert 3 * s0 <= 2 * m0
    return min(F(s0 * (m0 - s0)), F(2 * m0 * m0, 9)) / (m0 + 1)
def rG(m0, s0):
    return rt(F(2) / (PI_LO * G(m0, s0)))
ub = K.ubar
est = {}
est["(b')"] = nu + ((1 + U) ** 2 - 1) * Kf(602, 202)
est["(c')"] = nu + (W * W + 2 * W * V - V * V) / 2 * Kf(602, 201)
est["(d')"] = nu + rG(602, 202) + nu * (3 + rt(F(3, 2)))
est["(e')"] = nu + (1 + nu) * ub(201) * Kf(603, 201)
est["(f')1"] = nu + ub(201) * rt(F(800 * 603) / (19 * PI_LO * 602 ** 2)) + nu * rt(F(10)) + K3 * rG(602, 201)
est["(f')2a"] = nu + ub(571) * rt(F(20, 19)) + K3 * F(3, 8) * rt(F(2 * 573) / (PI_LO * 101 * 471)) * rt(F(20, 19))
est["(f')2b"] = nu + ub(201) * rt(F(2 * 2021) / (PI_LO * 201 * 1819)) + nu * rt(F(20, 19)) + K3 * F(1, 2) * rt(F(2) / (102 * PI_LO)) * rt(F(10, 9) * F(2021, 2020))
est["(f')2b-first"] = nu + ub(1919) * rt(F(20, 19)) + K3 * F(1, 2) * rt(F(2) / (102 * PI_LO)) * rt(F(10, 9) * F(2021, 2020))
est["(O2')"] = ub(601) + (1 + U) * W * Kf(601, 201)
est["(O3')"] = ub(601) + rG(601, 202) * (1 + W * w * w) + nu * (3 + rt(F(3, 2) * F(602, 601)))
o4a = ub(451) * rt(F(4, 3) * F(602, 601))
o4b = ub(201) * rt(F(32 * 602) / (3 * PI_LO * 601 ** 2)) + nu * rt(F(2 * 602, 601))
est["(O4')a"] = ub(601) + w * theta * theta * rG(601, 201) + o4a
est["(O4')b"] = ub(601) + w * theta * theta * rG(601, 201) + o4b
est["(O5')"] = ub(601) + (1 + nu) ** 2 * Kf(602, 201)
print("(O4') II parts: z <= m/4: %s; z > m/4: %s" % (six(o4a), six(o4b)))
for k, e in est.items():
    bd = U if k[1] in "bcdef" else V
    print('%-14s %s  bound %s  %s  room %s' % (k, six(e), six(bd), 'holds' if e <= bd else 'FAILS', six(bd - e) if e <= bd else '-'))
print('(1+U)*sqrt(2/pi) rounded up:', six((1 + U) * rt(F(2) / PI_LO)), ' nu <= U:', nu <= U, ' ubar(201) =', six(ub(201)), '<= V:', ub(201) <= V)

def case_of(m, sp):
    if len(sp) == 2:
        a, c = sp
        if m % 2 == 0:
            return "(b')" if c % 2 == 0 else "(c')"
        return "(O2')"
    p, q, r = sp
    if r == 1:
        return "(e')" if m % 2 == 0 else "(O5')"
    par = [t % 2 for t in sp]
    if m % 2 == 0:
        if sum(par) == 0:
            return "(d')"
        x = [t for t in sp if t % 2 == 0][0]
        y, z = [t for t in sp if t % 2 == 1]      # y >= z
        if 20 * z > m: return "(f')1"
        if z <= x: return "(f')2a"
        return "(f')2b"
    if sum(par) == 3:
        return "(O3')"
    y, z = [t for t in sp if t % 2 == 0]
    return "(O4')a" if 4 * z <= m else "(O4')b"

res = {}
for m in sizes:
    t0 = time.time()
    even = m % 2 == 0
    unit = T.M[m]; base = T.NP[m] if even else T.NU[m]
    best = {}; cnt = {}; nheavy = 0; n = 0; fails = []
    for sp in splits(m):
        n += 1
        if len(sp) == 1 or sp[1] == 1 and len(sp) == 2:
            continue
        small = sum(sp[1:])
        if small <= 200:
            nheavy += 1; continue
        k = case_of(m, sp)
        cnt[k] = cnt.get(k, 0) + 1
        if even:
            kind, num = T.even_row(m, sp)
        else:
            kind, num, osn = T.odd_row(m, sp)
            assert osn <= num
        tot = base + num
        e = est[k]
        if tot * e.denominator > e.numerator * unit:
            fails.append((sp, k))
        if k not in best or tot > best[k][0]:
            best[k] = (tot, sp)
    print('m = %d: first splits %d; heavy %d; not heavy %d; rows above the estimate of their case: %d; seconds %.1f'
          % (m, n, nheavy, sum(cnt.values()), len(fails), time.time() - t0))
    for k in sorted(best):
        tot, sp = best[k]
        print('   %-8s rows %7d  largest row %s at %s   estimate %s' % (k, cnt[k], six(F(tot, unit)), sp, six(est[k])))
    if fails: print('   FAILS', fails[:10])
    res[m] = dict(n=n, heavy=nheavy, cnt=cnt, fails=len(fails), best={k: [six(F(v[0], unit)), list(v[1])] for k, v in best.items()})
    sys.stdout.flush()
json.dump(dict(est={k: six(e) for k, e in est.items()}, rows=res), open(out, 'w'))
print('RESULT p3_c done')
