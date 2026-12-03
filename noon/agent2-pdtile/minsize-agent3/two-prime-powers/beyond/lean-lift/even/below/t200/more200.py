# more200.py NAME -- (D) of the brief for one statement (star or circ): the table with one rule switched off,
# and the common factor by which a row of numbers could grow with every size from 26 to 200 still closing.
# Function A only (function B agreed with it in every row of the full runs, with all rules on).
import sys, time
import inputs200, core200
from core200 import fmt5, share5

name = sys.argv[1]
given = inputs200.t24_given()
star, circ = inputs200.sa_rows()
NP = dict(star if name == 'star' else circ)
U = {}
for line in open('u-odd.tsv').read().split('\n')[1:]:
    if line:
        f = line.split('\t')
        U[int(f[0])] = int(f[1])
EV = list(range(26, 201, 2))
OD = list(range(19, 200, 2))


def run(np_, u_, opt=core200.ALL_ON, both=False):
    return core200.recursion(given, np_, u_, 200, opt=opt, both=both, near=False)


t0 = time.time()
base = run(NP, U)
print('statement %s; one run with function A alone: %.1f s' % (name, time.time() - t0))
assert all(base[m]['closes'] for m in EV)

print()
print('ONE RULE SWITCHED OFF (all else as in the theorem); both functions, asserted equal in every row:')
for key, word in (('D', 'rule D'), ('R4p', "(R4')"), ('R6pp', "(R6'')"), ('O7', 'Remark O7')):
    opt = dict(core200.ALL_ON)
    opt[key] = False
    r = run(NP, U, opt, both=True)
    chx = [m for m in range(18, 201, 2) if r[m]['X'] != base[m]['X']]
    chb = [s for s in OD if r[s]['b'] != base[s]['b']]
    cho = [s for s in OD if r[s]['os'] != base[s]['os']]
    fail = [m for m in EV if not r[m]['closes']]
    worst = max(EV, key=lambda m: share5(r[m]['X'], m))
    o15 = (r[('os', 15)][0], r[('os', 17)][0])
    print('  without %s: X(m) changes at %d even sizes of 18 to 200 (first %s, last %s); b(r) at %d odd sizes, os(r) at %d (first %s); '
          'os(15), os(17) = %d, %d; sizes 26 to 200 that do not close: %s; largest share %s at %d' % (
              word, len(chx), chx[0] if chx else '-', chx[-1] if chx else '-', len(chb), len(cho), cho[0] if cho else '-',
              o15[0], o15[1], (fail if len(fail) <= 12 else '%d sizes, %d to %d' % (len(fail), fail[0], fail[-1])) if fail else 'none',
              fmt5(share5(r[worst]['X'], worst)), worst))
    if fail:
        print('     shares at the first failing sizes: ' + ', '.join('%d: %s' % (m, fmt5(share5(r[m]['X'], m))) for m in fail[:6]))
opt = {'D': False, 'R4p': False, 'R6pp': False, 'O7': False}
r = run(NP, U, opt, both=True)
fail = [m for m in EV if not r[m]['closes']]
print('  without all four: sizes 26 to 200 that do not close: %s' % ((fail if len(fail) <= 12 else '%d sizes, %d to %d' % (len(fail), fail[0], fail[-1])) if fail else 'none'))
opt = {'D': False, 'R4p': True, 'R6pp': True, 'O7': True}
print('  seconds so far: %.1f' % (time.time() - t0))


def scaled(d, lam, keys):
    """lam in millionths; each number times lam / 10^6, rounded down to an even number."""
    out = dict(d)
    for k in keys:
        out[k] = 2 * ((d[k] * lam) // (2 * 10 ** 6))
    return out


def closes_all(np_, u_):
    r = run(np_, u_)
    fail = [m for m in EV if not r[m]['closes']]
    return (not fail), fail, r


def bisect(make):
    lo, hi = 10 ** 6, 2 * 10 ** 6
    ok, fail, r = closes_all(*make(hi))
    assert not ok
    while hi - lo > 1:
        mid = (lo + hi) // 2
        ok, fail, r = closes_all(*make(mid))
        if ok:
            lo = mid
        else:
            hi = mid
    ok, fail, r = closes_all(*make(hi))
    assert not ok
    ok2, f2, r2 = closes_all(*make(lo))
    assert ok2
    worst = max(EV, key=lambda m: share5(r2[m]['X'], m))
    return lo, hi, fail, worst, fmt5(share5(r2[worst]['X'], worst))


print()
print('THE COMMON FACTOR (bisection in millionths; each number times the factor, rounded down to an even number):')
lo, hi, fail, worst, sh = bisect(lambda lam: (scaled(NP, lam, EV), U))
print('  NP(26), ..., NP(200) times one factor, all else held: every size 26 to 200 closes at %d.%06d; at %d.%06d these do not: %s '
      '(at the last closing factor the largest share is %s at %d)' % (lo // 10 ** 6, lo % 10 ** 6, hi // 10 ** 6, hi % 10 ** 6, fail[:8], sh, worst))
lo, hi, fail, worst, sh = bisect(lambda lam: (NP, scaled(U, lam, range(25, 200, 2))))
print('  U(25), ..., U(199) times one factor, all else held: every size closes at %d.%06d; at %d.%06d these do not: %s '
      '(largest share %s at %d)' % (lo // 10 ** 6, lo % 10 ** 6, hi // 10 ** 6, hi % 10 ** 6, fail[:8], sh, worst))
lo, hi, fail, worst, sh = bisect(lambda lam: (scaled(NP, lam, EV), scaled(U, lam, range(25, 200, 2))))
print('  both rows times one factor: every size closes at %d.%06d; at %d.%06d these do not: %s (largest share %s at %d)' % (
    lo // 10 ** 6, lo % 10 ** 6, hi // 10 ** 6, hi % 10 ** 6, fail[:8], sh, worst))
print('  seconds: %.1f' % (time.time() - t0))

print()
J, XI, bIe, oddI, o15, o17 = inputs200.t26_numbers()
print('T26\'S SEVEN SIZES with sa\'s numbers (statement %s) against T26 (I) with J\'s numbers:' % name)
for m in range(26, 39, 2):
    print('  %d: NP %d against J\'s %d (%.4f of it); X %d against X_I %d: smaller by %d (%.4f per cent); share %s against %s' % (
        m, NP[m], J[m], NP[m] / J[m], base[m]['X'], XI[m], XI[m] - base[m]['X'], 100 * (XI[m] - base[m]['X']) / XI[m],
        fmt5(share5(base[m]['X'], m)), fmt5(share5(XI[m], m))))
    assert base[m]['X'] < XI[m] and NP[m] < J[m]
for r in range(25, 38, 2):
    print('  %d: b %d against b_I %d (smaller by %d); os %d against os_I %d (smaller by %d); NU equal: %s' % (
        r, base[r]['b'], oddI[r][0], oddI[r][0] - base[r]['b'], base[r]['os'], oddI[r][1], oddI[r][1] - base[r]['os'], base[r]['NU'] == oddI[r][2]))
for r in (19, 21, 23):
    assert (base[r]['b'], base[r]['os'], base[r]['NU']) == oddI[r]
for m in (18, 20, 22, 24):
    assert base[m]['X'] == bIe[m]
print('  the sizes 18 to 25 are T26 (I)\'s numbers (b(18), ..., b(24), the triples at 19, 21, 23, and b(25), os(25), NU(25)): asserted for 18 to 24; 25: %s' % (
    (base[25]['b'], base[25]['os'], base[25]['NU']) == oddI[25]))
