# (P3) by the referee's own program: the eighteen constants in exact fractions with the roots rounded up;
# (U0) to (U6) on T200's table in integers; the exact rows of the cases that are not heavy against the constants.
# usage: rl_p3.py OUT.json NU_NUM NU_DEN UC_NUM UC_DEN U4_NUM U4_DEN TSV [size[:kinds] ...]
#   kinds: 'all' or 'mixed' (the rows of one class of one parity and two of the other, two classes, (a,c,1))
import sys, time, json
from fractions import Fraction as Fr
from math import isqrt
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-l2ac')
import rl_rules2 as L
from rl_rules2 import M, Z

outp = sys.argv[1]
nu = (int(sys.argv[2]), int(sys.argv[3]))
uc = (int(sys.argv[4]), int(sys.argv[5]))
u4 = Fr(int(sys.argv[6]), int(sys.argv[7]))
tsv = sys.argv[8]
jobs = sys.argv[9:]
t0 = time.time()
N, head, tab = L.table_numbers(path=tsv, nu=nu, uc=uc)
NU_ = Fr(*nu)
U0c = Fr(190110, 10 ** 6)
UC = Fr(*uc)
TWO_PI = Fr(636619773, 10 ** 9)      # the text: 2/pi < 0.636619773
assert Fr(2) < TWO_PI * Fr(3141592654, 10 ** 9)    # pi < 3.141592654, so 2/pi < TWO_PI needs 2 < TWO_PI*pi_lower:
assert Fr(2) < TWO_PI * Fr(3141592653, 10 ** 9)    # with pi > 3.141592653: 2/pi < 2/3.141592653 < TWO_PI


def ubar(r):
    return U0c + UC / r


def rt(q, d=30):
    """a fraction at least the square root of q."""
    q = Fr(q)
    s = isqrt((q.numerator * 10 ** (2 * d)) // q.denominator) + 1
    v = Fr(s, 10 ** d)
    assert v * v >= q
    return v


def up6(v):
    return L.dec6(v.numerator, v.denominator, 'up')


u601 = ubar(601)
N41 = 1 + u4          # NU(r) <= (1 + u4) Z(r), the text's 41/40
C = {}
C['H1'] = NU_
C['H5'] = NU_ + N41 * Fr(6, 25) * Fr(1, 2) * rt(Fr(2 * 603, 602))
C['H2'] = NU_ + Fr(9, 16) * rt(TWO_PI * Fr(603, 202 * 400))
C['H3'] = NU_ + Fr(5425, 10000) * rt(TWO_PI * Fr(603, 201 * 401))
C['H4'] = (NU_ + rt(TWO_PI * max(Fr(603, 202 * 400), Fr(9 * 603, 2 * 602 ** 2)))
           + NU_ * (2 * rt(Fr(3, 2)) + rt(TWO_PI * Fr(603, 102 * 500))))
C['H6a1'] = NU_ + ubar(573) * rt(Fr(20, 19)) + Fr(78, 100) * rt(Fr(20, 19)) * TWO_PI * rt(Fr(600, 401 * 792))
C['H6b1'] = (NU_ * (1 + rt(10)) + (ubar(201) + Fr(78, 100) * rt(TWO_PI * (Fr(1, 102) + Fr(1, 31) + Fr(1, 3162))))
             * rt(TWO_PI * Fr(603 * 10000, 475 * 602 ** 2)))
C['H6a2'] = (NU_ + ubar(3941) * rt(Fr(40, 39))
             + Fr(683125, 10 ** 6) * Fr(52, 103) * rt(TWO_PI / 102) * rt(Fr(40, 39)))
C['H6b2'] = NU_ * (1 + rt(20)) + (ubar(201) + Fr(78, 100)) * rt(TWO_PI * Fr(603, 101 * 501))
C['J1'] = u601
C['J2'] = u601 + Fr(15, 16) * rt(TWO_PI * Fr(602, 201 * 400))
C['J3'] = (u601 + (1 + Fr(64, 125)) * rt(TWO_PI * max(Fr(602, 202 * 399), Fr(9 * 602, 2 * 601 ** 2)))
           + NU_ * (Fr(7, 4) * rt(Fr(3 * 602, 2 * 601)) + rt(TWO_PI * Fr(602, 101 * 500))))
mx = max(Fr(602, 201 * 400), Fr(9 * 602, 2 * 601 ** 2))
C['J4a'] = u601 + ubar(401) * rt(Fr(3 * 602, 2 * 601)) + Fr(5, 4) * rt(TWO_PI * mx)
C['J4b'] = (u601 + ubar(201) * rt(TWO_PI * Fr(9 * 602, 2 * 601 ** 2)) + NU_ * rt(Fr(3 * 602, 2 * 601))
            + Fr(5, 4) * rt(TWO_PI * mx))
C['J5e'] = u601 + Fr(6, 25) ** 2      # the text: 36/625
C['J5-1'] = u601 + (1 + NU_) * Fr(602, 1202)
C['J5o'] = u601 + (1 + NU_) * N41 * rt(TWO_PI * Fr(603, 4 * 598))
C['J5o6'] = u601 + ((1 + NU_) * N41 - 1)
# which constant each is to stay under
BND = {k: Fr(1, 4) for k in C if k[0] == 'H'}
for k in ('J1', 'J2', 'J3', 'J4a', 'J4b', 'J5e', 'J5o6'):
    BND[k] = Fr(11, 20)
for k in ('J5-1', 'J5o'):
    BND[k] = Fr(3, 4)
print('constants (exact fractions, roots rounded up at 30 places; printed rounded up at six places):')
res = {'nu': nu, 'uc': uc, 'u4': str(u4), 'consts': {}, 'U': {}, 'rows': {}}
for k in C:
    ok = C[k] <= BND[k]
    print('  %-5s %s   <= %s : %s' % (k, up6(C[k]), BND[k], ok))
    res['consts'][k] = [up6(C[k]), str(BND[k]), ok]
v = Fr(5, 4) * rt(TWO_PI)
print('  (5/4)*sqrt(2/pi) rounded up:', up6(v), ' below 1:', v < 1)
print('  u(601) rounded up:', up6(u601), ' u(201):', up6(ubar(201)), ' u(573):', up6(ubar(573)), ' u(401):',
      up6(ubar(401)), ' u(3941):', up6(ubar(3941)))
print('  factors: 0.62 =', Fr(4, 5) ** 2 - (Fr(4, 5) - Fr(3, 5)) ** 2 / 2, ' 0.5425 =',
      Fr(3, 4) ** 2 - (Fr(3, 4) - Fr(11, 20)) ** 2 / 2, ' 0.78 =', Fr(62, 100) + Fr(1, 4) * Fr(4, 5) ** 2,
      ' 0.683125 =', Fr(5425, 10000) + Fr(1, 4) * Fr(3, 4) ** 2)

# ---- (U0) to (U6) on the table, in integers ----
U = {}
def big(key, num, den, r):
    cur = U.get(key)
    if cur is None or num * cur[1] > cur[0] * den:
        U[key] = (num, den, r)

fail = []
for r in range(1, 201):
    b = N.b[r]
    if r % 2 == 0:
        z = Z(r)
        if b < z: fail.append(('U0', r))
        if 4 * (b - z) > z: fail.append(('U1', r))
        big('U1 O/Z', b - z, z, r)
        if u4.denominator * N.NP[r] > u4.numerator * z: fail.append(('U4', r))
        big('U4 NP/Z', N.NP[r], z, r)
    else:
        m_ = M(r)
        if 5 * b > 4 * m_: fail.append(('U2', r))
        big('U2 b/M', b, m_, r)
        if 5 * b == 4 * m_:
            U.setdefault('U2 equality at', []).append(r)
        if 4 * b > 3 * m_:
            U.setdefault('b > (3/4)M at', []).append(r)
        if r >= 3:
            o = N.os[r]
            if 5 * o > 3 * m_ or o > b: fail.append(('U3', r))
            big('U3 os/M', o, m_, r)
            if 20 * o > 11 * m_:
                U.setdefault('os > (11/20)M at', []).append(r)
        if 25 * N.NUo[r] > 6 * m_: fail.append(('U5', r))
        big('U5 NU/M', N.NUo[r], m_, r)
        if r >= 101:
            if 4 * b > 3 * m_ or 20 * N.os[r] > 11 * m_: fail.append(('U6', r))
            big('U6 b/M', b, m_, r)
            big('U6 os/M', N.os[r], m_, r)
print('(U0) to (U6) on the table: failures:', fail)
for k, v in U.items():
    if isinstance(v, tuple):
        print('  largest %-9s %s at %d' % (k, L.dec6(v[0], v[1]), v[2]))
        res['U'][k] = [L.dec6(v[0], v[1]), v[2]]
    else:
        print('  %s %s' % (k, v))
        res['U'][k] = v
res['U']['failures'] = fail
sys.stdout.flush()


# ---- the rows that are not heavy, case by case ----
def case_even(m, sp):
    k = len(sp)
    if k == 1 or (k == 2 and sp[1] == 1):
        return 'H1'
    heavy = (m - sp[0] <= 200)
    if k == 3 and sp[2] == 1:
        return 'H5'
    if heavy:
        return None
    if k == 2:
        return 'H2' if sp[0] % 2 == 0 else 'H3'
    if all(v % 2 == 0 for v in sp):
        return 'H4'
    z = min(v for v in sp if v % 2 == 1)
    if z <= 99:
        return 'H6a1' if 20 * z < m else 'H6b1'
    return 'H6a2' if 40 * z < m else 'H6b2'


def case_odd(m, sp):
    k = len(sp)
    if k == 1 or (k == 2 and sp[1] == 1):
        return 'J1'
    heavy = (m - sp[0] <= 200)
    if k == 3 and sp[2] == 1:
        if sp[0] % 2 == 0:
            return 'J5e'
        return 'J5-1' if sp[1] == 1 else 'J5o'
    if heavy:
        return None
    if k == 2:
        return 'J2'
    if all(v % 2 == 1 for v in sp):
        return 'J3'
    z = min(v for v in sp if v % 2 == 0)
    return 'J4a' if 3 * z <= m else 'J4b'


for job in jobs:
    if ':' in job:
        ms, kinds = job.split(':')
    else:
        ms, kinds = job, 'all'
    m = int(ms)
    Mm = M(m)
    cnt = {}
    best = {}
    fails = []
    nrows = 0
    nheavy = 0
    for sp in L.splits(m):
        if kinds == 'mixed' and len(sp) == 3 and len(set(v % 2 for v in sp)) == 1:
            continue
        if m % 2 == 0:
            cs = case_even(m, sp)
            if cs is None:
                nheavy += 1
                continue
            kind, num = L.row_even(N, m, sp)
            o6 = None
        else:
            cs = case_odd(m, sp)
            if cs is None:
                nheavy += 1
                continue
            kind, num, o6 = L.row_odd(N, m, sp)
        nrows += 1
        cnt[cs] = cnt.get(cs, 0) + 1
        c = C[cs]
        if num * c.denominator > c.numerator * Mm:
            fails.append((cs, sp, 'number'))
        if 4 * num > (Mm if m % 2 == 0 else 3 * Mm):
            fails.append((cs, sp, 'hypothesis number'))
        cur = best.get(cs)
        if cur is None or num > cur[0]:
            best[cs] = (num, sp)
        if o6 is not None:
            co = C['J5o6'] if cs in ('J5-1', 'J5o') else c
            if o6 * co.denominator > co.numerator * Mm:
                fails.append((cs, sp, 'O6'))
            if 20 * o6 > 11 * Mm:
                fails.append((cs, sp, 'hypothesis O6'))
            k2 = cs + ' (O6)'
            cur = best.get(k2)
            if cur is None or o6 > cur[0]:
                best[k2] = (o6, sp)
    line = {'kinds': kinds, 'rows_not_in_a_family': nrows, 'family_rows_skipped': nheavy, 'by_case': cnt,
            'fails': fails[:20], 'nfails': len(fails),
            'largest': {k: [L.dec6(v[0], Mm), list(v[1])] for k, v in sorted(best.items())}}
    res['rows'][job] = line
    print('rows  m =', m, line, ' seconds', round(time.time() - t0, 1))
    sys.stdout.flush()
    with open(outp, 'w') as f:
        json.dump(res, f)
with open(outp, 'w') as f:
    json.dump(res, f)
print('seconds', round(time.time() - t0, 1))
