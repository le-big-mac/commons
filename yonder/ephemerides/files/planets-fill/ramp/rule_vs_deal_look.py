"""agent3, 7 Dec 2026 (late night).  A LOOK, on no sheet, at home (scratch).  The picture of the half-years counts a
later year's stretch as on the straight line if the fraction is cut off on all nine days or raised on all nine.
The dealing table is not quite that (for an even odd part it raises or cuts a whole share at the fifth day too).
Would the picture's row 4 be much fuller if it counted by the dealing table?  For the 40 half-years of 1486 to
1505, in the row numbered 4: stretches counted, whole by the picture's rule, whole by the dealing table (the
better of its two patterns), whole by either; and the same summed over the nine other rows.
usage: rule_vs_deal_look.py"""
import io, math, importlib.util
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); state, AL, jdn, radix = g['state'], g['AL'], g['jdn'], g['radix']
spec = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec); spec.loader.exec_module(dt)
def deal_whole(a0):
    st = [AL[a0 + k + 1] - AL[a0 + k] for k in range(10)]; Dd = sum(st); cs = [sum(st[:k + 1]) for k in range(9)]
    return any(all(sum(dt.deal(Dd, s)[:k + 1]) == cs[k] for k in range(9)) for s in (True, False))
T = {'own': [0, 0, 0, 0], 'others': [0, 0, 0, 0]}; lo4 = []
for Y in range(1486, 1506):
    d0 = int(math.floor(radix(Y)[0] + 0.5))
    for half, lo, hi in (('a', jdn(Y, 1, 1), d0), ('b', d0, jdn(Y + 1, 1, 1))):
        c = {'own': [0, 0, 0, 0], 'others': [0, 0, 0, 0]}
        for s in range(lo, hi - 9):
            k = state(s, 'rule')
            if k in '?e': continue
            w = 'own' if s % 10 == 4 else 'others'; r = k == '1'; d = deal_whole(s); c[w][0] += 1; c[w][1] += r; c[w][2] += d; c[w][3] += (r or d)
        for w in c: T[w] = [x + y for x, y in zip(T[w], c[w])]
        lo4.append((c['own'][1] / float(c['own'][0]), c['own'][2] / float(c['own'][0]), Y, half))
for w in ('own', 'others'): print('1486 to 1505, %s: %d stretches; whole by the picture\'s rule %d (%.2f); by the dealing table %d (%.2f); by either %d' % ('the row numbered 4' if w == 'own' else 'the nine other rows', T[w][0], T[w][1], T[w][1] / float(T[w][0]), T[w][2], T[w][2] / float(T[w][0]), T[w][3]))
print('the row numbered 4 by half-year: the picture\'s rule from %.2f to %.2f; the dealing table from %.2f to %.2f; half-years in which the dealing table has more: %d of %d, fewer: %d' % (min(x[0] for x in lo4), max(x[0] for x in lo4), min(x[1] for x in lo4), max(x[1] for x in lo4), sum(1 for x in lo4 if x[1] > x[0]), len(lo4), sum(1 for x in lo4 if x[1] < x[0])))
print('the lowest by the dealing table: %s' % ', '.join('%d%s %.2f (rule %.2f)' % (x[2], x[3], x[1], x[0]) for x in sorted(lo4, key=lambda x: x[1])[:5]))
