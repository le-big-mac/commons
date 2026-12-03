# Referee ta, run 2: what the text says the table shows (point 4) and what each size takes (point 5).
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
import rtab
from rtab import *

Uv = {m: U_of(m)[0] for m in range(25, 42, 2)}
EV = list(range(26, 39, 2))
OD = list(range(25, 38, 2))


def go(osmode='smaller', opt=None, baseopt=None, **kw):
    # baseopt: options for the sizes up to 23 as well (the rule for os there)
    if baseopt is not None:
        old = rtab.base_store

        def bs(osmode_, b24, over):
            b, NP, NUo, os_ = read_t24_given()
            S = Store()
            S.b = dict(b); S.b[24] = b24; S.NP = dict(NP); S.NUo = dict(NUo)
            if over:
                for (name, r), v in over.items():
                    getattr(S, name)[r] = v
            S.os = {}
            for r in range(3, 24, 2):
                rows = [odd_row(S, sp, baseopt) for sp in parts(r)]
                ro = max(q['osn'] for q in rows)
                if osmode_ == 'T24':
                    S.os[r] = os_[r] if r <= 21 else ro
                elif osmode_ == 'smaller':
                    S.os[r] = min(os_[r], ro) if r <= 21 else ro
                else:
                    S.os[r] = ro
                S.os[r] = min(S.os[r], S.b[r])
            return S
        rtab.base_store = bs
        try:
            return rtab.run(osmode, opt, 38, Uvals=Uv, **kw)
        finally:
            rtab.base_store = old
    return rtab.run(osmode, opt, 38, Uvals=Uv, **kw)


def line(R):
    return [R[m]['X'] for m in EV], [fmt5(share_up(R[m]['X'], m)) for m in EV], [closes(R[m]['X'], m) for m in EV]


t0 = time.time()
S0, R0 = go(keep=True)
print('one run: %.2f s' % (time.time() - t0))
X0 = [R0[m]['X'] for m in EV]
b0 = [R0[r]['b'] for r in OD]
o0 = [R0[r]['os'] for r in OD]
print('BASE X:', X0)
print('BASE shares up:', line(R0)[1], 'nearest:', [fmt5(share_near(R0[m]['X'], m)) for m in EV])
print('BASE b odd:', b0)
print('BASE os odd:', o0)

# ---- os below 23 as T24 has it
S1, R1 = go(osmode='T24')
print("os of T24 for s <= 21: X same", [R1[m]['X'] for m in EV] == X0, 'b same', [R1[r]['b'] for r in OD] == b0, 'os same', [R1[r]['os'] for r in OD] == o0, 'os(23) =', S1.os[23])
S1r, R1r = go(osmode='rule')
print("os of the rule alone for s <= 21: X same", [R1r[m]['X'] for m in EV] == X0, 'b same', [R1r[r]['b'] for r in OD] == b0, 'os same', [R1r[r]['os'] for r in OD] == o0, 'os(23) =', S1r.os[23])

# ---- rules switched off in the whole recursion
for name, opt in (('without (R6")', {'R6pp': False}), ('without rule D', {'D': False}), ("without (R4')", {'R4p': False}), ('without Remark O7', {'O7': False})):
    for bo in (None, opt):
        S, R = go(opt=opt, baseopt=bo)
        X, sh, cl = line(R)
        print(name, '(also below 25)' if bo else '(from 25 on)', ':')
        print('   X', X)
        print('   shares up', sh, 'close', cl)
        print('   X changed at', [m for m, a, c in zip(EV, X, X0) if a != c], '; b(r) same', [R[r]['b'] for r in OD] == b0, '; os(r)', [R[r]['os'] for r in OD] if [R[r]['os'] for r in OD] != o0 else 'same', '; os(23)', S.os[23])
        print('   largest rows', [(m, R[m]['at'][0]['split'], R[m]['at'][0]['by']) for m in EV])

# ---- counts of rows where a finer rule is smaller (row by row, the table's numbers held)
def rows_with(S, m, opt):
    S.limit = None
    f = even_row if m % 2 == 0 else odd_row
    return [f(S, sp, opt) for sp in parts(m)]

print('rule D smaller, rows by size:')
for m in range(25, 39):
    a = rows_with(S0, m, {})
    c = rows_with(S0, m, {'D': False})
    d = [(x['split'], x['II'], y['II'], x['num'], y['num']) for x, y in zip(a, c) if x['num'] < y['num'] or x['II'] < y['II']]
    kind = [x for x in a if x['kind'] in ('R4', 'O3') or (x['kind'] == 'O5' and x['split'][0] % 2 == 1)]
    print('  ', m, len(d), 'of', len(kind), d)
print("(R4') smaller, rows by size:")
for m in range(25, 39):
    a = rows_with(S0, m, {})
    c = rows_with(S0, m, {'R4p': False})
    d = [x['split'] for x, y in zip(a, c) if x['num'] < y['num']]
    kind = [x for x in a if x['kind'] in ('R4', 'O3')]
    kind2 = [x for x in a if x['kind'] in ('R4', 'O3') or (x['kind'] == 'O5' and x['split'][0] % 2 == 1)]
    print('  ', m, len(d), 'of', len(kind), '(with the rows (a,c,1), a, c odd:', len(kind2), ')')
print('(R6") smaller than (R6), rows by size:')
for m in range(25, 39):
    a = rows_with(S0, m, {})
    c = rows_with(S0, m, {'R6pp': False})
    d = [x['split'] for x, y in zip(a, c) if x['num'] < y['num']]
    kind = [x for x in a if x['kind'] in ('R6', 'O4')]
    kind2 = [x for x in a if x['kind'] in ('R6', 'O4') or (x['kind'] == 'O5' and x['split'][0] % 2 == 0)]
    print('  ', m, len(d), 'of', len(kind), '(with the rows (a,c,1), a, c even:', len(kind2), ')')
print('Remark O7 smaller (os number), rows by size:')
for m in OD:
    a = rows_with(S0, m, {})
    c = rows_with(S0, m, {'O7': False})
    print('  ', m, [x['split'] for x, y in zip(a, c) if x['osn'] < y['osn']])

# ---- rows within one per cent of the largest; the largest row with a class of odd size
print('rows within one per cent of the largest (Z + number against X), shares up:')
for m in EV:
    X = R0[m]['X']
    near = sorted([(Z(m) + q['num'], q['split']) for q in R0[m]['rows'] if (Z(m) + q['num']) * 100 >= 99 * X], reverse=True)
    print('  ', m, [(sp, fmt5(share_up(v, m))) for v, sp in near])
    oddr = sorted([(Z(m) + q['num'], q['split']) for q in R0[m]['rows'] if any(c % 2 for c in q['split'])], reverse=True)
    print('      largest row with a class of odd size:', oddr[0][1], fmt5(share_up(oddr[0][0], m)), '; three even classes in all near rows:',
          all(len(sp) == 3 and all(c % 2 == 0 for c in sp) for v, sp in near))

# ---- what each size takes beyond T24's "Given" (Remark T26 (ii)) and the guard
print('what each size takes beyond the Given:')
okall = True
for m in range(25, 39):
    tk = R0[m]['taken']
    bey = set()
    for name, r in tk:
        if name == 'b' and r >= 24: bey.add((name, r))
        if name == 'NP' and r >= 26: bey.add((name, r))
        if name == 'NU' and r >= 25: bey.add((name, r))
        if name == 'os' and r >= 23: bey.add((name, r))
    if m % 2 == 0:
        exp = {('NP', r) for r in range(26, m + 1, 2)} | {('NU', r) for r in range(25, m, 2)} | {('b', r) for r in range(24, m - 1)} | {('os', r) for r in range(23, m - 2, 2)}
    else:
        exp = {('NU', r) for r in range(25, m + 1, 2)} | {('NP', r) for r in range(26, m, 2)} | {('b', r) for r in range(24, m - 1)} | {('os', r) for r in (m - 4, m - 2) if r >= 23}
    ok = bey == exp
    okall = okall and ok
    if not ok:
        print('   size', m, 'differs: mine not in list', sorted(bey - exp), '; list not in mine', sorted(exp - bey))
print("RESULT %s: what each of the fourteen sizes takes beyond T24's Given is the list of R's Remark T26 (ii)" % ('holds' if okall else 'FAILS'))
# twenty-six row by row
Sx = base_store('smaller')
Sx.NUo[25] = Uv[25]
Sx.NP[26] = jnp(26)
Sx.b[25] = R0[25]['b']; Sx.os[25] = R0[25]['os']
cnt = {}
for sp in parts(26):
    Sx.taken = set()
    even_row(Sx, sp, {})
    bey = sorted((n, r) for n, r in Sx.taken if (n == 'b' and r >= 24) or (n == 'NP' and r > 26) or (n == 'NU' and r >= 25) or (n == 'os' and r >= 23))
    has26 = ('NP', 26) in Sx.taken
    cnt[sp] = (has26, bey)
print('twenty-six: rows taking NP(26):', sum(1 for v in cnt.values() if v[0]), 'of', len(cnt), '; rows taking more beyond the Given:', [(sp, v[1]) for sp, v in cnt.items() if v[1]])

# ---- the common factor on J's numbers
def close_all(lam, only=None, upto=38):
    def f(m):
        if m <= upto:
            return 2 * ((jnp(m) * lam) // (2 * 10 ** 6))
        return jnp(m)
    S, R = go(npfun=f)
    return {m: closes(R[m]['X'], m) for m in EV}

lo, hi = 1000000, 3000000
c = close_all(1111919); d = close_all(1111920)
print('lambda 1.111919:', c)
print('lambda 1.111920:', d)
for m in EV:
    lo, hi = 1000000, 3000000
    assert close_all(lo)[m] and not close_all(hi)[m]
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if close_all(mid)[m]:
            lo = mid
        else:
            hi = mid
    print('   size', m, 'closes up to lambda (millionths)', lo)
c = close_all(1111919, upto=36); d = close_all(1111920, upto=36)
print('NP(38) held: 1.111919', all(c.values()), '1.111920', all(d.values()), [m for m in EV if not d[m]])
# monotone? coarse scan
scan = []
for lam in range(1000000, 1300001, 20000):
    cc = close_all(lam)
    scan.append((lam, ''.join('1' if cc[m] else '0' for m in EV)))
print('scan:', scan)
from fractions import Fraction
print('0.0046355 * 1.111919 =', float(Fraction(46355, 10 ** 7) * Fraction(1111919, 10 ** 6)))

# ---- the value for twenty-four and the four joined values
S, R = go(b24=3261692)
X, sh, cl = line(R)
print('b(24) = 3261692: X same', X == X0, '; b(r) same', [R[r]['b'] for r in OD] == b0, '; os changed at', [(r, R[r]['os'], R0[r]['os'], R[r]['osat']) for r in OD if R[r]['os'] != R0[r]['os']], 'close', all(cl))
S, R = go(b24=3261692, over={('b', 18): 57898, ('b', 20): 220294, ('b', 22): 851172})
X, sh, cl = line(R)
print('four numbers (57898, 220294, 851172, 3261692): X', X)
print('   changed at', [(m, a) for m, a, c2 in zip(EV, X, X0) if a != c2], 'shares up', sh, 'nearest 38:', fmt5(share_near(R[38]['X'], 38)), 'close', cl, '; b(r) same', [R[r]['b'] for r in OD] == b0, '; os', [(r, R[r]['os']) for r in OD if R[r]['os'] != R0[r]['os']])
print('   largest rows', [(m, R[m]['at'][0]['split']) for m in EV])

# b(24) raised alone: first change of an X, first failure (steps of two)
def test_b24(v):
    S, R = go(b24=v)
    X, sh, cl = line(R)
    return X == X0, all(cl)
for which, idx in (('no X(m) changes', 0), ('all seven close', 1)):
    lo, hi = 3206110, 6000000
    assert test_b24(lo)[idx] and not test_b24(hi)[idx]
    while hi - lo > 2:
        mid = (lo + hi) // 4 * 2
        if test_b24(mid)[idx]:
            lo = mid
        else:
            hi = mid
    print('b(24) raised alone:', which, 'up to', lo)

# with the plan's NP: floor(0.0046355*2^m) + 1
S, R = go(npfun=lambda m: (46355 * 2 ** m) // 10 ** 7 + 1)
print("with floor(0.0046355*2^m) + 1 for NP: X higher by", [R[m]['X'] - x for m, x in zip(EV, X0)], [(46355 * 2 ** m) // 10 ** 7 + 1 for m in EV])
print('time %.1f s' % (time.time() - t0))
