# Referee ta, T200, run 3: what the text says the table shows (part 6), the plan's numbers, Remark L, the quotients near 200.
import sys, re, time, pickle
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
import rtab, rtab2
from rtab3 import *

t0 = time.time()
EV = list(range(26, 201, 2))
OD = list(range(19, 200, 2))
star, circ = read_sa()
star_ret, circ_ret = read_sa(SA_RET)
txt = open('/home/agent3/lean/lift-check/even/below/t200/result.as-returned.md', encoding='utf-8').read()
one = ' '.join(txt.split())

# printed X*(m) again (the star stands behind a backslash in the text)
Pst = pickle.load(open('my-star.pkl', 'rb'))
seg = one[one.index('**Theorem T200 (I\\*)'):one.index('**Theorem T200 (I°)')]
xs = re.findall(r'X\\\*\((\d+)\) = (\d+)', seg)
print('theorem (I*) (a): printed X*(m):', len(xs), '; all equal to mine:', all(int(v) == Pst['X'][int(m)] for m, v in xs))


def shares(R):
    return {m: share_up(R[m]['X'], m) for m in EV}


for name, tab in (('star', star), ('circ', circ)):
    print('=========== statement', name)
    f = lambda m, tab=tab: tab[m]
    S0, R0 = run_I(18, 200, npfun=f)
    X0 = {m: R0[m]['X'] for m in EV}
    # os(3..13) by the rule
    S, R = run_I(18, 200, npfun=f, os_given_upto=1)
    print('no os given: os(3..17) =', [S.os[r] for r in range(3, 18, 2)], '; X same', all(R[m]['X'] == R0[m]['X'] for m in range(18, 201, 2)),
          '; b(r), os(r) same for r = 19..199:', all((R[r]['b'], R[r]['os']) == (R0[r]['b'], R0[r]['os']) for r in OD))
    # one rule off, the whole recursion
    for label, opt in (('rule D', {'D': False}), ('(R6")', {'R6pp': False}), ("(R4')", {'R4p': False}), ('Remark O7', {'O7': False})):
        S, R = run_I(18, 200, npfun=f, opt=opt)
        ch = [m for m in range(18, 201, 2) if R[m]['X'] != R0[m]['X']]
        fail = [m for m in EV if not closes(R[m]['X'], m)]
        sh = shares(R)
        big = max(EV, key=lambda m: sh[m])
        line = 'without %s: X changes at %d even sizes (first %s); not closing at %d sizes (%s to %s)' % (label, len(ch), ch[0] if ch else None, len(fail), fail[0] if fail else None, fail[-1] if fail else None)
        if fail:
            line += '; contiguous %s; share at %d: %s; closing sizes: %s' % (fail == list(range(fail[0], 201, 2)), fail[0], fmt5(sh[fail[0]]), [m for m in EV if m not in fail][:5])
            line += '; share at 198 has %d digits before the point' % (len(str(sh[198])) - 5)
        else:
            line += '; largest share %s at %d' % (fmt5(sh[big]), big)
        chb = [r for r in OD if R[r]['b'] != R0[r]['b']]
        cho = [r for r in OD if R[r]['os'] != R0[r]['os']]
        line += '; b(r) changes at %d odd sizes, os(r) at %d of %d; os(15), os(17) = %d, %d' % (len(chb), len(cho), len(OD), S.os[15], S.os[17])
        if label == "(R4')":
            line += '; first even size (from 18) where a number of the table changes: %s' % ([m for m in range(18, 201) if (R[m]['X'] if m % 2 == 0 else R[m]['b']) != (R0[m]['X'] if m % 2 == 0 else R0[m]['b'])][:1])
        print(line)
    # what decides the largest row
    S0.limit = None
    dec = {}
    for m in range(18, 201, 2):
        sp = R0[m]['at'][0]['split']
        base = even_row(S0, sp, {})['num']
        d = []
        if even_row(S0, sp, {'R4p': False})['num'] > base:
            d.append("R4'")
        if even_row(S0, sp, {'D': False})['num'] > base:
            d.append('D')
        dec[m] = (sp, tuple(d))
    runs = []
    for m in range(18, 201, 2):
        sp, d = dec[m]
        shape = 'm-20,10,10' if sp == (m - 20, 10, 10) else 'm-12,6,6' if sp == (m - 12, 6, 6) else 'm-4,2,2' if sp == (m - 4, 2, 2) else str(sp)
        key = (shape, d)
        if runs and runs[-1][0] == key and runs[-1][2] == m - 2:
            runs[-1][2] = m
        else:
            runs.append([key, m, m])
    print('largest row and what decides it, by runs of sizes:')
    for key, a, b in runs:
        print('    %d to %d: %s decided by %s' % (a, b, key[0], list(key[1]) or 'none of the three'))
    # the row (m-4,2,2) at 200 in parts
    q = [x for x in [even_row(S0, (196, 2, 2), {})]][0]
    print('   row (196,2,2) of 200: NP', q['N'], 'E', q['E'], "S'", q['II'], 'III', q['III'], '; 4*O(196) =', 4 * (S0.b[196] - Z(196)), '; III/number %.4f' % (q['III'] / q['num']))
    # the common factors
    def close_fail(lam_np, lam_u, top):
        npf = (lambda m: 2 * ((tab[m] * lam_np) // (2 * 10 ** 6))) if lam_np else f
        old = rtab2.Ucache
        if lam_u:
            rtab2.Ucache = lambda m: 2 * ((Ufast_val(m) * lam_u) // (2 * 10 ** 6))
        try:
            S, R = run_I(18, top, npfun=npf)
        finally:
            rtab2.Ucache = old
        return [m for m in range(26, top + 1, 2) if not closes(R[m]['X'], m)]
    for label, which in (('NP row', 'N'), ('U row', 'U'), ('both rows', 'NU')):
        mk = lambda lam: (lam if 'N' in which else 0, lam if 'U' in which else 0)
        lo, hi = 1000000, 4000000
        assert not close_fail(*mk(lo), 80) and close_fail(*mk(hi), 80)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if close_fail(*mk(mid), 80):
                hi = mid
            else:
                lo = mid
        full_lo = close_fail(*mk(lo), 200)
        full_hi = close_fail(*mk(hi), 200)
        print('factor on the %s: all 88 sizes close at %d millionths: %s; at %d not closing: %s' % (label, lo, not full_lo, hi, full_hi[:4]))
    pickle.dump(dict(dec=dec), open('my-dec-%s.pkl' % name, 'wb'))
    # T26's seven sizes
    XI = {26: 12895052, 38: 44519516880}
    for m in (26, 38):
        print('   m', m, 'NP/J %.4f' % (tab[m] / jnp(m)), '; X_I - X =', XI[m] - R0[m]['X'], '(%.4f per cent of X_I)' % (100.0 * (XI[m] - R0[m]['X']) / XI[m]))
    # quotients near 200
    print('quotients from 150 on:')
    oq = {r: (S0.b[r] - Z(r)) / Z(r) for r in range(150, 201, 2)}
    npq = {r: S0.NP[r] / Z(r) for r in range(150, 201, 2)}
    bq = {r: S0.b[r] / M(r) for r in range(151, 200, 2)}
    osq = {r: S0.os[r] / M(r) for r in range(151, 200, 2)}
    uq = {r: S0.NUo[r] / M(r) for r in range(151, 200, 2)}
    for nm, d in (('O(r)/Z(r), even r', oq), ('NP(r)/Z(r), even r', npq), ('b(r)/M(r), odd r', bq), ('os(r)/M(r), odd r', osq), ('U(r)/M(r), odd r', uq)):
        ks = sorted(d)
        mx = max(ks, key=lambda r: d[r]); mn = min(ks, key=lambda r: d[r])
        falls = all(d[ks[i + 1]] < d[ks[i]] for i in range(len(ks) - 1))
        print('   %s: largest %.6f at %d; smallest %.6f at %d; at %d: %.6f; at %d: %.6f; falls with every step: %s' % (nm, d[mx], mx, d[mn], mn, ks[0], d[ks[0]], ks[-1], d[ks[-1]], falls))
    # the bound for the excess: X < 2^m / sqrt(m) means O/Z < 2^m/(sqrt(m) Z) - 1
    for m in (150, 200):
        lim = largestX(m) / Z(m) - 1
        print('   m %d: O/Z = %.6f; closes while O/Z <= %.6f' % (m, (S0.b[m] - Z(m)) / Z(m), lim))
    if name == 'star':
        Sst = S0
    else:
        Scc = S0

# ---- Remark L
print('=========== Remark L')
for name, tab in (('star', star), ('circ', circ)):
    f = lambda m, tab=tab: tab[m]
    S0, R0 = run_I(18, 200, npfun=f)
    S, R = run_I(18, 200, npfun=f, nu_U_from=5, np_J_from=10)
    sh = shares(R)
    fail = [m for m in EV if not closes(R[m]['X'], m)]
    big = max(EV, key=lambda m: sh[m])
    print(name, ': NP(10..24) =', [S.NP[r] for r in range(10, 25, 2)], '; NU(5..23) =', [S.NUo[r] for r in range(5, 24, 2)])
    print('   not closing:', fail, '; largest share', fmt5(sh[big]), 'at', big, '; b(18), b(20), b(22), b(24) =', [S.b[r] for r in (18, 20, 22, 24)], '; os(15), os(17) =', S.os[15], S.os[17],
          'at', R[('os', 15)][1], R[('os', 17)][1])
    print('   X and share:', [(m, R[m]['X'], fmt5(sh[m])) for m in (26, 28, 30, 32, 34, 36, 38, 40, 100, 200)])
    S, R = run_I(18, 200, npfun=f, nu_U_from=5)
    print('   U(5..23) alone in the place of NU: X same at every even size 18..200:', all(R[m]['X'] == R0[m]['X'] for m in range(18, 201, 2)))
    S, R = run_I(18, 200, npfun=f, np_J_from=10)
    print('   NP of sa for 10..24 alone: not closing', [m for m in EV if not closes(R[m]['X'], m)], '; largest share', fmt5(max(shares(R).values())))

# ---- the plan's table
print('=========== the plan')
PL = {}
for line in open('/home/agent3/lean/lift-check/even/below/plan-tail/table-a.tsv', encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    c = line.rstrip('\n').split('\t')
    m = int(c[0])
    if m > 200:
        continue
    if m % 2 == 0:
        PL[m] = dict(NP=int(c[2]), row=tuple(int(t) for t in re.findall(r'\d+', c[4])), X=int(c[9]), share=c[10])
    else:
        PL[m] = dict(U=int(c[2]), b=int(c[4]), os=int(c[8]), at=tuple(int(t) for t in re.findall(r'\d+', c[6])), osat=tuple(int(t) for t in re.findall(r'\d+', c[10])))
print('plan lines up to 200:', len(PL), '; sizes', min(PL), 'to', max(PL), '; X(40) =', PL[40]['X'], '; X(100) =', PL[100]['X'])
print('plan NP against sa as returned: equal at', sum(1 for m in EV if PL[m]['NP'] == star_ret[m]), 'of', len(EV), '; against sa final: equal at', sum(1 for m in EV if PL[m]['NP'] == star[m]),
      '; different at', [(m, PL[m]['NP'], star[m]) for m in EV if PL[m]['NP'] != star[m]])
print('sa as returned against final: NP* differs at', [(m, star_ret[m], star[m]) for m in star if star_ret[m] != star[m]], '; the table as returned has a column NP°:', bool(circ_ret))
print('plan U against mine: different at', [r for r in range(25, 200, 2) if PL[r]['U'] != Ufast_val(r)])
Uv = {m: Ufast_val(m) for m in range(25, 200, 2)}


def cmp_plan(label, X, b, os_, at):
    dx = [m for m in EV if X[m] != PL[m]['X']]
    larger = [m for m in dx if X[m] > PL[m]['X']]
    smaller = [m for m in dx if X[m] < PL[m]['X']]
    db = [r for r in range(25, 200, 2) if b[r] != PL[r]['b']]
    do = [r for r in range(25, 200, 2) if os_[r] != PL[r]['os']]
    dr = [m for m in EV if at[m] != PL[m]['row']]
    print('%s: X differs from the plan at %d of %d even sizes (mine larger at %d: %s to %s; smaller at %d: %s to %s); X(40) equal: %s (mine - plan = %d); X(100) equal: %s (mine - plan = %d)' % (
        label, len(dx), len(EV), len(larger), larger[0] if larger else None, larger[-1] if larger else None, len(smaller), smaller[0] if smaller else None, smaller[-1] if smaller else None,
        X[40] == PL[40]['X'], X[40] - PL[40]['X'], X[100] == PL[100]['X'], X[100] - PL[100]['X']))
    print('      b(r) differs at %d of 88 odd sizes %s; os(r) at %d; largest row differs at %s' % (len(db), db[:5], len(do), dr))


for label, kind, tab in (('recursion (I*), sa final (this text)', 'I', star), ('(s) alone: the start of T26 (II), sa final', 'II', star),
                         ('(n) alone: recursion (I), sa as returned', 'I', star_ret), ('both: the start of T26 (II), sa as returned', 'II', star_ret)):
    f = lambda m, tab=tab: tab[m]
    if kind == 'I':
        S, R = run_I(18, 200, npfun=f)
    else:
        S, R = rtab.run('smaller', {}, 200, npfun=f, Uvals=Uv)
    cmp_plan(label, {m: R[m]['X'] for m in EV}, {r: R[r]['b'] for r in range(25, 200, 2)}, {r: R[r]['os'] for r in range(25, 200, 2)}, {m: R[m]['at'][0]['split'] for m in EV})
    if kind == 'II':
        print('      b(18..24) taken:', [S.b[r] for r in range(18, 25)], '; os below 25:', [S.os[r] for r in range(15, 24, 2)], '; all 88 close:', all(closes(R[m]['X'], m) for m in EV))
print('time %.1f s' % (time.time() - t0))
