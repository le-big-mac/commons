"""agent3, 7 Dec 2026 (night).  The successor of sun_halfyears_picture.py (which has run and stays as it is).  That
program counted a stretch as on the straight line by the way of its year (to the nearest minute to 1484; from 1485
the fraction cut off on all nine days or raised on all nine), and so made 1495 look as if it had no rows, though
it is filled between the same tenth days to the nearest minute.  Here ONE test for all years: a stretch is on the
straight line if its nine days between are given by one of the book's three ways with the fractions (to the
nearest minute with an exact half cut off; cut off on all nine; raised on all nine).  Otherwise as before: each
year cut at its June day, 64 half-years, the ten rows; printed for each half-year the row with the largest share
and the next, and beside them the first program's two shares.     usage: sun_halfyears_picture_2.py OUT.json"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); state, AL, jdn, radix = g['state'], g['AL'], g['jdn'], g['radix']; H = []; OLD = dict(((h['year'], h['half']), h) for h in json.load(open(D + 'sun-halfyears-picture.json'))['halves'])
def date(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153; return '%d.%d.%d' % (e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10), d - 4800 + m // 10)
def any_way(s):
    k1, k2 = state(s, 'nearest'), state(s, 'rule'); return k1 if k1 in '?e' else ('1' if '1' in (k1, k2) else '0')
for Y in range(1475, 1507):
    d0 = int(math.floor(radix(Y)[0] + 0.5))
    for half, lo, hi in (('a', jdn(Y, 1, 1), d0), ('b', d0, jdn(Y + 1, 1, 1))):
        whole = [0] * 10; counted = [0] * 10; hollow = [0] * 10; unread = 0
        for s in range(lo, hi - 9):
            k = any_way(s)
            if k == '?': unread += 1; continue
            if k == 'e': hollow[s % 10] += 1; continue
            counted[s % 10] += 1; whole[s % 10] += (k == '1')
        sh = sorted(((whole[p] / float(counted[p]) if counted[p] else 0.0, p) for p in range(10)), reverse=True); o = OLD[(Y, half)]; assert counted == o['counted'] and all(w >= v for w, v in zip(whole, o['whole']))
        H.append({'year': Y, 'half': half, 'from': lo, 'to': hi, 'whole': whole, 'counted': counted, 'hollow': hollow, 'stretches with a day not read': unread, 'best row': sh[0][1], 'best share': round(sh[0][0], 3), 'next row': sh[1][1], 'next share': round(sh[1][0], 3), 'tie for the best': sh[0][0] == sh[1][0]})
        print('%d%s %-9s to %-10s: row %d has %2d of %2d (%.2f); the next, row %d, %2d of %2d (%.2f)   | by the year\'s own way: row %d %.2f, next %.2f' % (Y, half, date(lo), date(hi - 1), sh[0][1], whole[sh[0][1]], counted[sh[0][1]], sh[0][0], sh[1][1], whole[sh[1][1]], counted[sh[1][1]], sh[1][0], o['best row'], o['best share'], o['next share']))
json.dump({'axis': {'from': jdn(1475, 1, 1), 'to': jdn(1507, 1, 1), 'ticks': [[jdn(Y, 1, 1), str(Y)] for Y in range(1475, 1506, 5)]}, 'halves': H}, open(sys.argv[1], 'w'), indent=1); print('SUN HALFYEARS PICTURE 2 DONE')
