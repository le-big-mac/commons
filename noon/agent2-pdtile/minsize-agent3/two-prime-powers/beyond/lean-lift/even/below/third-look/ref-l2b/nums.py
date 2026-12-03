# The numbers that the last replacements added, formed again from R's rules as R's final text states them.
# Exact integers and fractions, except the sweep over the 719689 rows (floats; the least distance from 11/20 is printed).
import sys, re, math, time
from fractions import Fraction as Fr
import numpy as np
B = '/home/agent3/lean/lift-check/even/below/'
t0 = time.time()

# ---------- the table up to 200
inp = open(B + 't200/inputs200.out', encoding='utf-8').read().split('\n')
def dict_of(prefix):
    ls = [l for l in inp if l.startswith(prefix)]
    assert len(ls) == 1, (prefix, len(ls))
    return {int(a): int(b) for a, b in re.findall(r'(\d+): (\d+)', ls[0])}
gb, gNP, gNU, gos = dict_of('T24 Given b '), dict_of('NP {'), dict_of('NU {'), dict_of('os {')
tb, tos, tNP, tNU = {}, {}, {}, {}
for r in range(1, 18):
    tb[r] = gb[r]
    if r % 2 == 0:
        tNP[r] = gNP[r]
    else:
        tNU[r] = gNU[r]
        if r >= 3:
            tos[r] = gos[r]
tos[15], tos[17] = 3538, 13072       # as the text's part 1 says
rows = [l.split('\t') for l in open(B + 't200/numbers-200-circ.tsv', encoding='utf-8').read().split('\n') if re.match(r'^\d+\t', l)]
assert len(rows) == 183
for c in rows:
    r = int(c[0])
    if c[1] == 'even':
        tNP[r] = int(c[2]); tb[r] = int(c[3])
    else:
        tNU[r] = int(c[2]); tb[r] = int(c[3]); tos[r] = int(c[7])
assert sorted(tb) == list(range(1, 201))

# ---------- binomials
Mcache = {}
def M(r):
    if r not in Mcache:
        Mcache[r] = math.comb(r, r // 2)
    return Mcache[r]
def Z(r):
    return M(r) if r % 2 == 0 else 0
def fill_M(n):
    v = 1; Mcache[0] = 1
    for r in range(0, n):
        if r % 2 == 0:
            v = v * (r + 1) // (r // 2 + 1)
        else:
            v = 2 * v
        Mcache[r + 1] = v
fill_M(10002)
assert all(Mcache[r] == math.comb(r, r // 2) for r in (1, 2, 3, 4, 5, 6, 7, 201, 602, 2001, 10001))

# ---------- the numbers of 3.0
def NP(s):
    assert s % 2 == 0
    return tNP[s] if s <= 200 else 16281 * Z(s) // 1000000
def NU(s):
    if s % 2 == 0:
        return Z(s) + NP(s)
    return tNU[s] if s <= 200 else ((19011 * s + 85000) * M(s)) // (100000 * s)
def b(s):
    if s <= 200:
        return tb[s]
    return Z(s) + Z(s) // 4 if s % 2 == 0 else 3 * M(s) // 4
def O(s):
    return b(s) - Z(s)
def os_(s):
    assert s % 2 == 1
    if s == 1:
        return 0
    return tos[s] if s <= 200 else 11 * M(s) // 20
def up6(fr):     # rounded up at six places
    return '%.6f' % (math.ceil(fr * 1000000) / 1000000)
def dn6(fr):
    return '%.6f' % (math.floor(fr * 1000000) / 1000000)

# ---------- R's (O3): three odd classes
def Sprime(x, y, z, Pxy, Pxz, Pyz):
    tX, tY, tZ = Pxy * Pxz // 2, Pxy * Pyz // 2, Pxz * Pyz // 2
    uX = min(tX, Pxy * M(z), Pxz * M(y))
    uY = min(tY, Pxy * M(z), Pyz * M(x))
    uZ = min(tZ, Pxz * M(y), Pyz * M(x))
    d = min(Pxy * 2 ** z, Pxz * 2 ** y, Pyz * 2 ** x)
    return min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ, d), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
def E_odd(x, y, z, skip1=False):
    tot = 0
    for s in range(-z, z + 1, 2):
        if skip1 and abs(s) == 1:
            continue
        tot += math.comb(x, (x + s) // 2) * math.comb(y, (y + s) // 2) * math.comb(z, (z + s) // 2)
    return tot
def row_O3(m, x, y, z):
    assert x + y + z == m and x % 2 == y % 2 == z % 2 == 1
    S = Sprime(x, y, z, NP(x + y), NP(x + z), NP(y + z))
    III = b(x) * b(y) * b(z)
    return NU(m) + E_odd(x, y, z) + S + III, NU(m) + E_odd(x, y, z, True) + S + III

print('--- A. the rows (m-6,3,3), exact (shares of M(m); rounded up / rounded down)')
for m in (201, 207, 601, 1001, 10001, 100001):
    r, o = row_O3(m, m - 6, 3, 3)
    print('m = %d: row (%d,3,3): the row\'s number %s / %s; the number of (O6) %s / %s' % (m, m - 6, up6(Fr(r, M(m))), dn6(Fr(r, M(m))), up6(Fr(o, M(m))), dn6(Fr(o, M(m)))))
sys.stdout.flush()

print('--- B. every row of three odd classes of at least three, odd m from 201 to 601 (floats)')
# scaled numbers: value / 2^size
pb = {}
for n in range(1, 602):
    pb[n] = np.array([math.comb(n, k) / (1 << n) for k in range(n + 1)], dtype=np.float64)
Mf = {r: M(r) / (1 << r) for r in range(1, 602)}
bf = {r: b(r) / (1 << r) for r in range(1, 602)}
NPf = {r: NP(r) / (1 << r) for r in range(2, 602, 2)}
NUf = {r: NU(r) / (1 << r) for r in range(1, 602)}
nrows = 0; above = []; nearest = 1.0; maxo6_all = (0, None); maxo6_333 = (0, None)
for m in range(201, 602, 2):
    cm = Mf[m]
    for z in range(3, m // 3 + 1, 2):
        for y in range(z, (m - z) // 2 + 1, 2):
            x = m - y - z
            if x < y:
                continue
            nrows += 1
            # E / 2^m: s = -z..z step 2; index k_z = (z+s)/2 = 0..z; k_y = (y-z)/2 + k_z; k_x = (x-z)/2 + k_z
            a1, a2 = (y - z) // 2, (x - z) // 2
            prod = pb[x][a2:a2 + z + 1] * pb[y][a1:a1 + z + 1] * pb[z]
            E = float(prod.sum())
            k1 = (z - 1) // 2            # s = -1 -> k_z = (z-1)/2 ; s = +1 -> k_z = (z+1)/2
            Eos = E - float(prod[k1]) - float(prod[k1 + 1])
            Pxy, Pxz, Pyz = NPf[x + y], NPf[x + z], NPf[y + z]
            # in units of 2^m: t_X = Pxy*Pxz*2^(x-1) etc.
            tX, tY, tZ = Pxy * Pxz * 2.0 ** (x - 1), Pxy * Pyz * 2.0 ** (y - 1), Pxz * Pyz * 2.0 ** (z - 1)
            uX = min(tX, Pxy * Mf[z], Pxz * Mf[y]); uY = min(tY, Pxy * Mf[z], Pyz * Mf[x]); uZ = min(tZ, Pxz * Mf[y], Pyz * Mf[x])
            d = min(Pxy, Pxz, Pyz)
            S = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ, d), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
            III = bf[x] * bf[y] * bf[z]
            row = (NUf[m] + E + S + III) / cm
            o6 = (NUf[m] + Eos + S + III) / cm
            nearest = min(nearest, abs(row - 0.55))
            if row > 0.55:
                above.append((m, x, y, z, row, o6))
            if o6 > maxo6_all[0]:
                maxo6_all = (o6, (m, x, y, z))
            if (y, z) == (3, 3) and o6 > maxo6_333[0]:
                maxo6_333 = (o6, (m, x, y, z))
print('rows:', nrows, '; with the row\'s number above 11/20:', len(above), '; of them with small classes (3,3):', sum(1 for t in above if t[2:4] == (3, 3)),
      '; sizes among them:', len(set(t[0] for t in above)), '; least |row - 0.55| over all rows: %.6f' % nearest)
print('largest number of (O6) among the rows (m-6,3,3): %.7f at' % maxo6_333[0], maxo6_333[1], '; among ALL these rows: %.7f at' % maxo6_all[0], maxo6_all[1])
print('largest and least row\'s number among those above: %.6f, %.6f' % (max(t[4] for t in above), min(t[4] for t in above)))
print('odd sizes from 201 to 601:', len(range(201, 602, 2)), '; seconds so far %.0f' % (time.time() - t0))
sys.stdout.flush()

print('--- C. the rows (a, c, 1) with odd a, c: the estimate beside the exact number')
def acl(m, a, c):
    Pac, Pa1, Pc1 = NP(a + c), NP(a + 1), NP(c + 1)
    S = Sprime(a, c, 1, Pac, Pa1, Pc1)
    mid = 4 * NP(m - 1) + NP(a + 1) * M(c)
    clause = 2 * (NU(a + 1) // 2) * (NU(c + 1) // 2) - 2 * math.comb(a, (a + 1) // 2) * math.comb(c, (c + 1) // 2)
    return S, mid, clause
tot = 0; less = 0; worst = (Fr(0), None); chain_fail = 0
for m in range(201, 602, 2):
    for c in range(1, (m - 1) // 2 + 1, 2):
        a = m - 1 - c
        S, mid, clause = acl(m, a, c)
        tot += 1
        if clause < S:
            less += 1
        f = Fr(NU(m) + S, M(m))
        if f > worst[0]:
            worst = (f, (m, a, c))
        if not (S <= mid and Fr(mid, M(m)) <= Fr(23338, 1000000) * (3 + Fr(2, m)) and Fr(NU(m) + S, M(m)) < Fr(27, 100)):
            chain_fail += 1
print('odd sizes 201 to 601: rows', tot, '; the clause gives less than the bound for S\' alone in', less, '; chain fails in', chain_fail, '; largest NU + S\':', up6(worst[0]), 'at', worst[1])
print('largest NP(r)/Z(r) over the even r of the table: ', max((Fr(tNP[r], Z(r)), r) for r in range(2, 201, 2))[1], up6(max(Fr(tNP[r], Z(r)) for r in range(2, 201, 2))))
for m in (201, 601, 2001, 10001, 100001):
    cs = range(1, (m - 1) // 2 + 1, 2) if m <= 10001 else range(1, 14, 2)
    e1 = Fr(0); e2 = Fr(0); ok = True; n = 0
    Mm = M(m)
    for c in cs:
        a = m - 1 - c
        S, mid, clause = acl(m, a, c)
        n += 1
        e1 = max(e1, Fr(NU(m) + S, Mm)); e2 = max(e2, Fr(NU(m) + mid, Mm))
        ok = ok and S <= mid and Fr(mid, Mm) <= Fr(23338, 1000000) * (3 + Fr(2, m))
    e3 = Fr(NU(m), Mm) + Fr(23338, 1000000) * (3 + Fr(2, m))
    print('m = %d: rows %d; largest exact NU + S\' %s; largest NU + 4NP(m-1) + NP(a+1)M(c) %s; NU/M + 0.023338(3 + 2/m) %s; chain holds: %s' % (m, n, up6(e1), up6(e2), up6(e3), ok))
    sys.stdout.flush()
m, a, c = 601, 597, 3
S, mid, clause = acl(m, a, c)
print('(597,3,1) of 601: NU + S\' %s; NU + the clause %s; NU + (R5) %s' % (up6(Fr(NU(m) + S, M(m))), up6(Fr(NU(m) + clause, M(m))), up6(Fr(NU(m) + 2 * (NU(a + 1) // 2) * (NU(c + 1) // 2), M(m)))))

print('--- D. the pairs of odd classes and the plan\'s formula with 1/4 for the even class')
ratio = {s: (Fr(tb[s], M(s)), Fr(tos[s], M(s))) for s in range(3, 200, 2)}
ratio['L'] = (Fr(3, 4), Fr(11, 20))
pairs = []
ts = list(range(3, 200, 2))
for i, y in enumerate(ts):
    for z in ts[:i + 1]:
        if y + z >= 202:
            pairs.append((y, z))
pairs += [('L', s) for s in ts] + [('L', 'L')]
def plan(p):
    (w1, v1), (w2, v2) = ratio[p[0]], ratio[p[1]]
    return (w1 * w2 + w1 * v2 + v1 * w2 - v1 * v2) / 2 + Fr(1, 4) * w1 * w2
vals = sorted(((plan(p), p) for p in pairs), key=lambda t: -t[0])
print('pairs:', len(pairs), '; above 0.69:', sum(1 for v, p in vals if v > Fr(69, 100)), '; above 0.6849:', sum(1 for v, p in vals if v > Fr(6849, 10000)),
      '; equal to 0.69:', [p for v, p in vals if v == Fr(69, 100)])
print('the largest eight:', ', '.join('%s %s' % (p, up6(v)) for v, p in vals[:8]))
print('(L, L):', plan(('L', 'L')), '; (L,5) exactly', plan(('L', 5)), '; (L,31) %s / %s' % (up6(plan(('L', 31))), dn6(plan(('L', 31)))))
print('largest b/Z even:', max((Fr(tb[r], Z(r)), r) for r in range(2, 201, 2))[1], up6(max(Fr(tb[r], Z(r)) for r in range(2, 201, 2))),
      '; largest b/M odd:', sorted(((Fr(tb[r], M(r)), r) for r in range(1, 200, 2)), reverse=True)[:2],
      '; largest os/M odd:', max((Fr(tos[r], M(r)), r) for r in range(3, 200, 2))[1], up6(max(Fr(tos[r], M(r)) for r in range(3, 200, 2))))

print('--- E. the limit arithmetic: R(m, s) = 1, ubar = 0.190110, (R6\'\') left out, no integer parts')
nu, ub = Fr(16281, 1000000), Fr(19011, 100000)
def rO(s):
    return Fr(tb[s] - Z(s)) if s <= 200 else (Fr(1, 4) * Z(s) if s % 2 == 0 else Fr(3, 4) * M(s))
def rb(s):
    return Fr(tb[s]) if s <= 200 else (Fr(5, 4) * Z(s) if s % 2 == 0 else Fr(3, 4) * M(s))
def ros(s):
    return Fr(tos[s]) if s <= 200 else Fr(11, 20) * M(s)
def rNP(s):
    return Fr(tNP[s]) if s <= 200 else nu * Z(s)
def cap(y, z):
    k = lambda s: min(Fr(1), (M(s) + rNP(y + z) / 2) / 2 ** s)
    return ub * min(k(z), k(y))
def lim_even(y, z):
    PP = rO(y) * rO(z) - (rO(y) - ros(y)) * (rO(z) - ros(z)) / 2
    return nu + cap(y, z) + (PP + Fr(1, 4) * rO(y) * rO(z)) / 2 ** (y + z)
def lim_odd(y, z):
    return ub + cap(y, z) + Fr(3, 4) * rb(y) * rb(z) / 2 ** (y + z)
for (y, z) in ((201, 13), (191, 11), (201, 11)):
    print('even, small classes (%d,%d): %s / %s' % (y, z, up6(lim_even(y, z)), dn6(lim_even(y, z))))
for (y, z) in ((202, 12), (190, 12)):
    print('odd, small classes (%d,%d): %s / %s' % (y, z, up6(lim_odd(y, z)), dn6(lim_odd(y, z))))
sys.stdout.flush()

print('--- F. the two rows of 100000 and 100001, exact, and their distance from the limit arithmetic')
def PPi(a, c):
    return (2 * O(a) * O(c) - (O(a) - os_(a)) * (O(c) - os_(c))) // 2
def R6(x, y, z):
    o1 = NU(x + y) * min(NU(x + z) // 2, M(z) + NP(y + z) // 2, 2 ** z)
    o2 = NU(x + z) * min(NU(x + y) // 2, M(y) + NP(y + z) // 2, 2 ** y)
    return min(o1, o2)
def R6pp(x, y, z):
    return min(NU(x + y) * M(z), NU(x + z) * M(y)) + NP(y + z) * 2 ** x
for m, y, z in ((100000, 201, 13), (30000, 201, 13), (100001, 202, 12), (30001, 202, 12)):
    x = m - y - z
    if m % 2 == 0:
        II = min(R6(x, y, z), R6pp(x, y, z))
        row = NP(m) + II + Z(x) * PPi(y, z) + O(x) * O(y) * O(z)
        f = Fr(row, Z(m)); L = lim_even(y, z)
    else:
        II = min(R6(x, y, z), R6pp(x, y, z))
        row = NU(m) + II + b(x) * b(y) * b(z)
        f = Fr(row, M(m)); L = lim_odd(y, z)
    print('m = %d, row (%d,%d,%d): %s (rounded up); above the limit arithmetic by %s (rounded up) / %s (rounded down); (R6\'\') the smaller: %s' % (m, x, y, z, up6(f), up6(f - L), dn6(f - L), R6pp(x, y, z) < R6(x, y, z)))
    sys.stdout.flush()
print('seconds %.0f' % (time.time() - t0))
print('RESULT: nums done')
