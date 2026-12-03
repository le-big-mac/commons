# p2run.py -- part (P2): the family functions of the heavy rows (the classes but the largest have together
# at most 200 elements) at given sizes, in exact fractions.  At 601 (odd kinds) and 602 (even kinds) this is
# the part of the proof that is by program; at other sizes it is a test.
# For a size m <= 602 every family function is also held against the row's number that the integer program
# of (P1) forms for the same first split (it must not be below it).
# usage: p2run.py which MODE m1 m2 ... [nu=a/b] [uB=a/b] [U=a/b] [withB]
#   MODE = exact (fractions throughout) or up (the numbers R(m,s) rounded up at 96 binary places: tests only)
import sys, time
from l2lib import *

which, mode = sys.argv[1], sys.argv[2]
sizes = [int(a) for a in sys.argv[3:] if a.isdigit()]
kw = {}
withB = 'withB' in sys.argv
for a in sys.argv[3:]:
    if a.startswith('nu='):
        kw['nu'] = Fr(a[3:])
    if a.startswith('uB='):
        kw['uB'] = Fr(a[3:])
    if a.startswith('U='):
        kw['Ubar'] = Fr(a[2:])
T = load(which, maxsize=602, **kw)
print('# P2: table %s; nu = %s, Ubar = %s, Wbar = %s, Vbar = %s, ubar(r) = %s + %s/r; mode %s%s'
      % (which, T.nu, T.Ubar, T.Wbar, T.Vbar, T.uA, T.uB, mode, '; (Ef) with the term B of (R6\'\') beside A' if withB else ''))
allok = True
for m in sizes:
    t0 = time.time()
    F = Fam(T, m, approx_bits=0 if mode == 'exact' else 96)
    unit = comb(m, m // 2)
    best = {}; cnt = {}; gap = {}
    nfail = 0; ncross = 0
    if m % 2 == 0:
        for kind, par in families_even():
            if kind == 'Ef':
                v = F.Ef(*par, withB=withB)
            else:
                v = getattr(F, kind)(*par)
            cnt[kind] = cnt.get(kind, 0) + 1
            if v > best.get(kind, (0,))[0]:
                best[kind] = (v, par)
            if v > T.Ubar:
                nfail += 1
                print('FAILS', m, kind, par, dec(v))
            if m <= 602:
                sp = fam_split(m, kind, par)
                k, n = even_row(T, sp)
                ncross += 1
                d = v - Fr(T.NP[m] + n, unit)
                assert d >= 0, ('family function below the integer row', m, kind, par)
                if d > gap.get(kind, (-1,))[0]:
                    gap[kind] = (d, par)
        bound = 'Ubar = %s' % T.Ubar
    else:
        for kind, par in families_odd():
            v, vo = getattr(F, kind)(*par)
            cnt[kind] = cnt.get(kind, 0) + 1
            if v > best.get(kind, (0,))[0]:
                best[kind] = (v, par)
            if vo > best.get(kind + '/os', (0,))[0]:
                best[kind + '/os'] = (vo, par)
            if v > T.Wbar or vo > T.Vbar:
                nfail += 1
                print('FAILS', m, kind, par, dec(v), dec(vo))
            if m <= 602:
                sp = fam_split(m, kind, par)
                k, n, o = odd_row(T, sp)
                ncross += 1
                d = v - Fr(T.NU[m] + n, unit); d2 = vo - Fr(T.NU[m] + o, unit)
                assert d >= 0 and d2 >= 0, ('family function below the integer row', m, kind, par)
                if d > gap.get(kind, (-1,))[0]:
                    gap[kind] = (d, par)
        bound = 'Wbar = %s, os: Vbar = %s' % (T.Wbar, T.Vbar)
    for kind in sorted(best):
        v, par = best[kind]
        extra = ''
        if kind in gap:
            extra = '\tlargest (family function - integer row)/unit: %s at %s' % (dec(gap[kind][0]), gap[kind][1])
        print('m = %d\t%s\tfamilies: %d\tlargest: %s\tat %s\trow %s%s'
              % (m, kind, cnt[kind.split('/')[0]], dec(v), par, str(fam_split(m, kind.split('/')[0], par)).replace(' ', ''), extra))
    print('# m = %d: families %d; above the bound (%s): %d; held against the integer rows: %d; seconds %.1f'
          % (m, sum(cnt.values()), bound, nfail, ncross, time.time() - t0))
    if nfail:
        allok = False
    sys.stdout.flush()
print('# RESULT:', 'no family function above its bound at the sizes ' + ' '.join(map(str, sizes)) if allok else 'SOME FAMILY FAILS')
