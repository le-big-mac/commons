# Referee ta, run 1: tests first (T24's table at twenty-four; R's ten largest odd rows; os; U(m)), then the table 25..38.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
from rtab import *

bad = 0


def res(ok, text):
    global bad
    if not ok:
        bad += 1
    print('RESULT %s: %s' % ('holds' if ok else 'FAILS', text))


# ---- inputs
b, NP, NUo, os_ = read_t24_given()
print('T24 b:', [b[r] for r in range(1, 24)])
print('T24 NP:', [NP[r] for r in range(2, 25, 2)])
print('T24 NU:', [NUo[r] for r in range(1, 24, 2)])
print('T24 os:', sorted(os_.items()))
J = read_j_numbers()
res(all(J[m] == jnp(m) for m in J), "J's seven printed numbers equal 2*floor(46355*2^(m-1)/10^7): %s" % [J[m] for m in sorted(J)])
allnum = list(b.values()) + list(NP.values()) + list(NUo.values()) + list(os_.values()) + list(J.values()) + [3206110]
res(all(v % 2 == 0 for v in allnum), 'all %d numbers read (b 23, NP 12, NU 12, os 10, J 7, b(24)) are even' % len(allnum))

# ---- test 1: T24's printed table at twenty-four
tab = read_t24_table()
res(len(tab) == 61, 'T24 printed table rows read: %d' % len(tab))
S = base_store('T24')
S.limit = 24
S.NP[24] = NP[24]
sp24 = parts(24)
res(sorted(sp24) == sorted(t[0] for t in tab), 'my 61 first splits of 24 are the splits of T24 table (%d)' % len(sp24))
for label, opt in (('(R6) alone, rule D off', {'R6pp': False, 'D': False}), ('(R6) alone, rule D on', {'R6pp': False})):
    nok = 0
    diffs = []
    for sp, vals, two, tot in tab:
        q = even_row(S, sp, opt)
        mine = [q['E'], q['II'], q['III'], q['N'], q['num']]
        if mine == vals:
            nok += 1
        else:
            diffs.append((sp, mine, vals))
    res(nok == 61, 'twenty-four, %s: five columns equal T24 printed (first number of a cell) in %d of 61 rows %s' % (label, nok, diffs[:5]))
ntwo = sum(1 for t in tab if t[2])
print('rows with a cell of two numbers:', ntwo, [t[0] for t in tab if t[2]])
res(all(t[3] == Z(24) + (t[1][4] if not t[2] else t[3] - Z(24)) for t in tab), 'column row + 2704156 consistent in rows of one number')
# (R6'') beside (R6) at 24
sm = []
nk = 0
for sp, vals, two, tot in tab:
    q0 = even_row(S, sp, {'R6pp': False})
    q1 = even_row(S, sp, {})
    if q0['kind'] == 'R6':
        nk += 1
        if q1['II'] < q0['II']:
            sm.append((sp, q1['num']))
print('rows of kind (R6) at 24:', nk, '; (R6") smaller in', len(sm), ':', sm)
res(nk == 25 and len(sm) == 6, '(R6") smaller than (R6) in six of twenty-five rows at 24')
S.limit = None

# ---- test 2: odd sizes 5..23
Rrows = [8, 28, 96, 346, 1262, 4668, 17454, 65832, 249772, 953916]
got = [S.rulerow[r] for r in range(5, 24, 2)]
res(got == Rrows, "largest odd rows 5..23 with T24's numbers: %s" % got)
tot269 = sum(len(parts(r)) for r in range(3, 24, 2))
res(tot269 == 269, 'first splits of the odd m from 3 to 23: %d' % tot269)
# where the largest rows are
for r in range(5, 24, 2):
    Sx = base_store('T24')
    rows = [odd_row(Sx, sp, {}) for sp in parts(r)]
    mx = max(q['num'] for q in rows)
    print('  odd', r, 'largest', mx, 'at', [q['split'] for q in rows if q['num'] == mx], 'exact b', b[r])
# os by (O6) alone, with O7, in the three readings of os below
for mode in ('rule', 'T24', 'smaller'):
    for o7 in (False, True):
        bb, NPx, NUx, osx = read_t24_given()
        St = Store()
        St.b = dict(bb); St.b[24] = 3206110; St.NP = dict(NPx); St.NUo = dict(NUx)
        St.os = {}
        out = {}
        at = {}
        for r in range(3, 24, 2):
            rows = [odd_row(St, sp, {'O7': o7}) for sp in parts(r)]
            ro = max(q['osn'] for q in rows)
            out[r] = ro
            at[r] = [q['split'] for q in rows if q['osn'] == ro]
            if mode == 'rule':
                St.os[r] = ro
            elif mode == 'T24':
                St.os[r] = osx[r] if r <= 21 else ro
            else:
                St.os[r] = min(osx[r], ro) if r <= 21 else ro
            St.os[r] = min(St.os[r], St.b[r])
        print('os rule numbers, os below =', mode, ', O7', o7, ':', [out[r] for r in range(5, 24, 2)])
        if o7:
            print('     at:', [(r, at[r]) for r in (15, 17, 19, 21, 23)])
            print('     os stored:', [St.os[r] for r in range(3, 24, 2)])

# ---- test: U(m)
RU, RC = read_r_U()
okU = True
for m in range(5, 40, 2):
    u, c = U_of(m)
    if u != RU[m] or c != RC[m]:
        okU = False
        print('  U differs at', m, u, RU[m], c, RC[m])
res(okU, "U(5..39) and the eighteen counts of patterns from R's formula equal R's printed numbers")
Uv = {m: U_of(m)[0] for m in range(5, 42, 2)}
print('U(41) =', Uv[41], 'patterns', U_of(41)[1])
res(all(Uv[m] % 2 == 0 for m in Uv), 'U(5..41) all even')

# ---- the table 25..38
import pickle
S, R = run('smaller', {}, 42, Uvals=Uv, keep=True)
pickle.dump((R, dict(b=S.b, NP=S.NP, NUo=S.NUo, os=S.os)), open('/home/agent3/lean/lift-check/even/below/referee-ta/mytable.pkl', 'wb'))
print()
print('os stored below 25:', [(r, S.os[r]) for r in range(3, 24, 2)])
print('EVEN SIZES')
for m in range(26, 43, 2):
    q = R[m]
    for t in q['at']:
        X = q['X']
        lx = largestX(m)
        print(' m', m, 'splits', q['n'], 'NP', q['NP'], 'largest', t['split'], 'E', t['E'], "S'", t['II'], t['by'], 'III', t['III'],
              'X', X, 'largestX', lx, 'room', lx - X, 'closes', closes(X, m), 'share up', fmt5(share_up(X, m)), 'nearest', fmt5(share_near(X, m)),
              'room pct %.3f' % (100.0 * (lx - X) / lx))
print('ODD SIZES')
for r in range(25, 42, 2):
    q = R[r]
    print(' r', r, 'splits', q['n'], 'NU', q['NU'], 'b', q['b'], 'at', q['at'], 'share up', fmt5(share_up(q['b'], r)), 'os', q['os'], 'at', q['osat'],
          'b = U + Z(r-1) + NP(r-1):', q['b'] == q['NU'] + Z(r - 1) + S.NP[r - 1])
nrows = sum(R[m]['n'] for m in range(25, 39))
print('rows of the sizes 25..38:', nrows, [R[m]['n'] for m in range(25, 39)])
# evenness of all numbers of the table
ev = all(S.b[r] % 2 == 0 for r in S.b) and all(S.NP[r] % 2 == 0 for r in S.NP) and all(S.NUo[r] % 2 == 0 for r in S.NUo) and all(S.os[r] % 2 == 0 for r in S.os)
res(ev, 'all numbers b, NP, NU, os of my table up to 42 are even')
res(all(S.os[r] <= S.b[r] for r in S.os), 'os(r) <= b(r) for every odd r up to 41')
# rows above the bound at 40, 42
for m in (40, 42):
    lx = largestX(m)
    ab = [(q['split'], q['by'], Z(m) + q['num'], Z(m) + q['num'] - lx) for q in R[m]['rows'] if not closes(Z(m) + q['num'], m)]
    print(' m', m, 'rows', R[m]['n'], 'NP', R[m]['NP'], 'largestX', lx, 'rows above:', len(ab))
    for a in sorted(ab, key=lambda t: -t[3]):
        print('    ', a, 'pct %.4f' % (100.0 * a[3] / lx), 'share up', fmt5(share_up(a[2], m)))
print('RESULT lines FAILS:', bad)
