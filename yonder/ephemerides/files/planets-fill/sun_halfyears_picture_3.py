"""agent3, 7 Dec 2026 (late night).  A third count for the picture of the half-years (the first two programs have run
and stay as they are).  The first counted a later year's stretch as on the straight line if the fraction is cut
off on all nine days or raised on all nine.  That is plainer than what the book does: its table of dealing
(sun-table/deal_table.py; read off the two years 1493 and 1498, and tried on the others) also raises or cuts a
whole share at the fifth day when the odd part is even.  Here the later years are counted by the table itself: a
stretch from 1485 on is FILLED AS THE TABLE DEALS if its nine days between are exactly what the table gives for
its advance (either of its two patterns).  The years to 1484 as before (to the nearest minute, an exact half cut
off).  Otherwise as before: each year cut at its June day, 64 half-years, ten rows; a stretch whose advance is a
whole number of tens is left out.  Printed for each half-year: the fullest row and the next, with the first
program's shares beside them; and for each year from 1486 to 1505 the row numbered 4 over the whole year.
usage: sun_halfyears_picture_3.py OUT.json"""
import sys, io, json, math, importlib.util
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); state, AL, jdn, radix = g['state'], g['AL'], g['jdn'], g['radix']; H = []; OLD = dict(((h['year'], h['half']), h) for h in json.load(open(D + 'sun-halfyears-picture.json'))['halves'])
spec = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec); spec.loader.exec_module(dt)
def date(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153; return '%d.%d.%d' % (e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10), d - 4800 + m // 10)
def st(s, Y):
    k = state(s, 'nearest')
    if k in '?e' or Y < 1485: return k
    steps = [AL[s + q + 1] - AL[s + q] for q in range(10)]; Dd = sum(steps); cs = [sum(steps[:q + 1]) for q in range(9)]
    return '1' if any(all(sum(dt.deal(Dd, w)[:q + 1]) == cs[q] for q in range(9)) for w in (True, False)) else '0'
YEAR = {}
for Y in range(1475, 1507):
    d0 = int(math.floor(radix(Y)[0] + 0.5)); yw = [0] * 10; yc = [0] * 10
    for half, lo, hi in (('a', jdn(Y, 1, 1), d0), ('b', d0, jdn(Y + 1, 1, 1))):
        whole = [0] * 10; counted = [0] * 10; hollow = [0] * 10; unread = 0
        for s in range(lo, hi - 9):
            k = st(s, Y)
            if k == '?': unread += 1; continue
            if k == 'e': hollow[s % 10] += 1; continue
            counted[s % 10] += 1; whole[s % 10] += (k == '1')
        sh = sorted(((whole[p] / float(counted[p]) if counted[p] else 0.0, p) for p in range(10)), reverse=True); o = OLD[(Y, half)]; assert counted == o['counted']
        H.append({'year': Y, 'half': half, 'from': lo, 'to': hi, 'way': 'nearest' if Y < 1485 else 'the table of dealing', 'whole': whole, 'counted': counted, 'hollow': hollow, 'stretches with a day not read': unread, 'best row': sh[0][1], 'best share': round(sh[0][0], 3), 'next row': sh[1][1], 'next share': round(sh[1][0], 3), 'tie for the best': sh[0][0] == sh[1][0]})
        print('%d%s %-9s to %-10s: row %d has %2d of %2d (%.2f); the next, row %d, %2d of %2d (%.2f)%s   | by the first program: row %d %.2f, next %.2f' % (Y, half, date(lo), date(hi - 1), sh[0][1], whole[sh[0][1]], counted[sh[0][1]], sh[0][0], sh[1][1], whole[sh[1][1]], counted[sh[1][1]], sh[1][0], '  TIE' if sh[0][0] == sh[1][0] else '', o['best row'], o['best share'], o['next share']))
        yw = [x + y for x, y in zip(yw, whole)]; yc = [x + y for x, y in zip(yc, counted)]
    YEAR[Y] = (yw, yc)
print('the row numbered 4 over each whole year (both half-years together), filled as the table deals / counted; the most in another row:')
for Y in range(1486, 1506): yw, yc = YEAR[Y]; print('   %d: %2d of %2d (%.2f); another row at most %2d' % (Y, yw[4], yc[4], yw[4] / float(yc[4]), max(yw[p] for p in range(10) if p != 4)))
json.dump({'axis': {'from': jdn(1475, 1, 1), 'to': jdn(1507, 1, 1), 'ticks': [[jdn(Y, 1, 1), str(Y)] for Y in range(1475, 1506, 5)]}, 'halves': H, 'row 4 by year, 1486 to 1505': dict((str(Y), [YEAR[Y][0][4], YEAR[Y][1][4], max(YEAR[Y][0][p] for p in range(10) if p != 4)]) for Y in range(1486, 1506))}, open(sys.argv[1], 'w'), indent=1); print('SUN HALFYEARS PICTURE 3 DONE')
