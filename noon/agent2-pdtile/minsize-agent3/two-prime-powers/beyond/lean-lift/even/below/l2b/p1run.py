# p1run.py -- part (P1): every first split of every size from LO to HI (200 < LO <= HI <= 602), exact integers.
# The classes and pairs of at most 200 elements take the numbers of T200's file; those of 201 to m - 1
# elements take the integer parts of the hypothesised bounds; the size m itself takes
# NP(m) = [nu*Z(m)] (even m) or NU(m) = [ubar(m)*M(m)] (odd m).
# Checked for every row: even m: NP(m) + row <= Ubar*Z(m); odd m: NU(m) + row <= Wbar*M(m) and
# NU(m) + (O6) number <= Vbar*M(m).
# usage: p1run.py LO HI which [nu=a/b] [uB=a/b] [U=a/b]
import sys, time
from l2lib import *

lo, hi, which = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
kw = {}
for a in sys.argv[4:]:
    if a.startswith('nu='):
        kw['nu'] = Fr(a[3:])
    if a.startswith('uB='):
        kw['uB'] = Fr(a[3:])
    if a.startswith('U='):
        kw['Ubar'] = Fr(a[2:])
T = load(which, maxsize=max(hi, 602), **kw)
print('# P1: sizes %d to %d; table %s; nu = %s, Ubar = %s, Wbar = %s, Vbar = %s, ubar(r) = %s + %s/r'
      % (lo, hi, which, T.nu, T.Ubar, T.Wbar, T.Vbar, T.uA, T.uB))
print('# size\tparity\trows\tlargest share (rounded up)\tits row\tkind\t[odd: largest os share\tits row]\tlargest share by kind')
t0 = time.time()
U, W, V = T.Ubar, T.Wbar, T.Vbar
fails = 0; total = 0
worst = {}
for m in range(lo, hi + 1):
    unit = T.M[m]
    bykind = {}
    n_rows = 0
    if m % 2 == 0:
        own = T.NP[m]
        lim = (U.numerator * unit) // U.denominator      # the largest integer <= Ubar*Z(m)
        for sp in splits(m):
            n_rows += 1
            k, n = even_row(T, sp)
            if own + n > lim:
                fails += 1
                print('FAILS', m, sp, k, dec(Fr(own + n, unit)))
            if n > bykind.get(k, (-1,))[0]:
                bykind[k] = (n, sp)
        k = max(bykind, key=lambda kk: bykind[kk][0])
        n, sp = bykind[k]
        sh = Fr(own + n, unit)
        print('%d\teven\t%d\t%s\t%s\t%s\t\t\t%s' % (m, n_rows, dec(sh), str(sp).replace(' ', ''), k,
              ' '.join('%s:%s%s' % (kk, dec(Fr(own + bykind[kk][0], unit)), str(bykind[kk][1]).replace(' ', '')) for kk in sorted(bykind))))
        for kk in bykind:
            s2 = Fr(own + bykind[kk][0], unit)
            if s2 > worst.get(kk, (0,))[0]:
                worst[kk] = (s2, m, bykind[kk][1])
    else:
        own = T.NU[m]
        limb = (W.numerator * unit) // W.denominator
        limo = (V.numerator * unit) // V.denominator
        byos = {}
        for sp in splits(m):
            n_rows += 1
            k, n, o = odd_row(T, sp)
            if own + n > limb or own + o > limo:
                fails += 1
                print('FAILS', m, sp, k, dec(Fr(own + n, unit)), dec(Fr(own + o, unit)))
            if n > bykind.get(k, (-1,))[0]:
                bykind[k] = (n, sp)
            if o > byos.get(k, (-1,))[0]:
                byos[k] = (o, sp)
        k = max(bykind, key=lambda kk: bykind[kk][0])
        n, sp = bykind[k]
        ko = max(byos, key=lambda kk: byos[kk][0])
        o, spo = byos[ko]
        print('%d\todd\t%d\t%s\t%s\t%s\t%s\t%s\t%s' % (m, n_rows, dec(Fr(own + n, unit)), str(sp).replace(' ', ''), k,
              dec(Fr(own + o, unit)), str(spo).replace(' ', ''),
              ' '.join('%s:%s%s/os:%s%s' % (kk, dec(Fr(own + bykind[kk][0], unit)), str(bykind[kk][1]).replace(' ', ''),
                                           dec(Fr(own + byos[kk][0], unit)), str(byos[kk][1]).replace(' ', '')) for kk in sorted(bykind))))
        for kk in bykind:
            s2 = Fr(own + bykind[kk][0], unit)
            if s2 > worst.get(kk, (0,))[0]:
                worst[kk] = (s2, m, bykind[kk][1])
            s3 = Fr(own + byos[kk][0], unit)
            if s3 > worst.get(kk + '/os', (0,))[0]:
                worst[kk + '/os'] = (s3, m, byos[kk][1])
    total += n_rows
    sys.stdout.flush()
print('# largest share of each kind over the sizes %d to %d (rounded up), with its size and row:' % (lo, hi))
for kk in sorted(worst):
    s2, mm, sp = worst[kk]
    print('# WORST\t%s\t%s\t%d\t%s' % (kk, dec(s2), mm, str(sp).replace(' ', '')))
print('# first splits formed: %d; seconds: %.1f' % (total, time.time() - t0))
print('# RESULT: sizes %d to %d: rows that fail: %d' % (lo, hi, fails))
