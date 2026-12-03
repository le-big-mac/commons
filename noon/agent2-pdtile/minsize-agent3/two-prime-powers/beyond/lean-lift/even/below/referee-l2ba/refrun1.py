# refrun1.py SIZES... : at each size m > 600: (1) the cover of the heavy rows by the families;
# (2) every family function against the integer row of its first split (F*unit >= own + row);
# (3) every family function against its bound; the largest of each kind.
import sys, time
from fractions import Fraction as Fr
from reflib import Num, Fam, families, fam_split, splits, up6, ubar

sizes = [int(a) for a in sys.argv[1:]]
T = Num(max(sizes))
RULE = {'Eb': 'R2', 'Ec': 'R3', 'Ed': 'R4', 'Ee': 'R5', 'Ef': 'R6', 'Eg': 'R6',
        'Ob': 'O2', 'Oc': 'O3', 'Od1': 'O4', 'Od2': 'O4', 'Oe': 'O5'}
for m in sizes:
    t0 = time.time()
    T._rows.clear()
    par = m % 2
    fams = list(families(par))
    sp_of = {}
    for kind, p in fams:
        sp = fam_split(m, kind, p)
        assert sp not in sp_of, ('two families for one split', sp)
        sp_of[sp] = (kind, p)
    heavy = set()
    nall = 0
    for sp in splits(m):
        nall += 1
        if len(sp) == 1 or sp == (m - 1, 1):
            continue
        if sum(sp[1:]) <= 200:
            heavy.add(sp)
    assert heavy == set(sp_of), (len(heavy), len(sp_of))
    F = Fam(T, m)
    unit = T.M[m]
    best = {}
    below = 0; above = 0; maxdiff = {}
    for sp in sorted(heavy):
        kind, p = sp_of[sp]
        f, fos = F.F(kind, p)
        if par == 0:
            rk, row = T.even_row(sp)
            assert rk == RULE[kind], (sp, rk, kind)
            own = T.NP[m]
            if f * unit < own + row:
                below += 1
            if f > T.U:
                above += 1
            d = f - Fr(own + row, unit)
            if d > maxdiff.get(kind, (Fr(-1), None))[0]:
                maxdiff[kind] = (d, sp)
            if f > best.get(kind, (Fr(-1), None))[0]:
                best[kind] = (f, sp)
        else:
            res = T.odd_row(sp)
            rk, row, osn = res[0], res[1], res[2]
            assert rk == RULE[kind], (sp, rk, kind)
            own = T.NU[m]
            if f * unit < own + row or fos * unit < own + osn:
                below += 1
            if f > T.W or fos > T.V:
                above += 1
            d = f - Fr(own + row, unit)
            if d > maxdiff.get(kind, (Fr(-1), None))[0]:
                maxdiff[kind] = (d, sp)
            if f > best.get(kind, (Fr(-1), None))[0]:
                best[kind] = (f, sp)
            if fos > best.get(kind + '/os', (Fr(-1), None))[0]:
                best[kind + '/os'] = (fos, sp)
    print('m = %d: first splits %d; heavy other than (m), (m-1,1): %d; families %d; one family each: yes; '
          'families below the integer row: %d; families above the bound: %d; seconds %.1f'
          % (m, nall, len(heavy), len(fams), below, above, time.time() - t0))
    for k in sorted(best):
        extra = ''
        if k in maxdiff:
            extra = '; largest (F - integer row)/unit %s at %s' % (up6(maxdiff[k][0]), maxdiff[k][1])
        print('   %-7s largest F %s at %s%s' % (k, up6(best[k][0]), best[k][1], extra))
    sys.stdout.flush()
print('RESULT: done')
