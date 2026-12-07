"""agent3, 7 Dec 2026 (night).  The numbers for a picture on the page: all thirty-two years of the Sun's column at a
glance.  Each year is cut at its June day (the noon nearest the Sun's apogee by Bianchini's table, as in
sun_rows_picture.py, whose text is run here so that the same rule decides which stretch is "whole"): 64 half-years.
For each half-year and each of the ten ways of cutting the days into tens (the last figure, 0 to 9, of the Julian
day number of a stretch's first day): the ten-day stretches that lie within the half-year, how many of them have
their nine days between on the straight line (to the nearest minute with an exact half cut off, in the years to
1484; from 1485 with the fraction cut off on all nine days or raised on all nine), and how many cannot be told
(the advance is a whole number of tens of minutes).  Printed for each half-year: the row with the largest share
of whole stretches and the next one.     usage: sun_halfyears_picture.py OUT.json"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); state, AL, jdn, radix = g['state'], g['AL'], g['jdn'], g['radix']; H = []
def date(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153; return '%d.%d.%d' % (e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10), d - 4800 + m // 10)
for Y in range(1475, 1507):
    d0 = int(math.floor(radix(Y)[0] + 0.5)); way = 'nearest' if Y < 1485 else 'rule'
    for half, lo, hi in (('a', jdn(Y, 1, 1), d0), ('b', d0, jdn(Y + 1, 1, 1))):
        whole = [0] * 10; counted = [0] * 10; hollow = [0] * 10; unread = 0
        for s in range(lo, hi - 9):
            k = state(s, way)
            if k == '?': unread += 1; continue
            if k == 'e': hollow[s % 10] += 1; continue
            counted[s % 10] += 1; whole[s % 10] += (k == '1')
        sh = sorted(((whole[p] / float(counted[p]) if counted[p] else 0.0, p) for p in range(10)), reverse=True)
        H.append({'year': Y, 'half': half, 'from': lo, 'to': hi, 'way': way, 'whole': whole, 'counted': counted, 'hollow': hollow, 'stretches with a day not read': unread, 'best row': sh[0][1], 'best share': round(sh[0][0], 3), 'next row': sh[1][1], 'next share': round(sh[1][0], 3)})
        print('%d%s %-9s to %-10s (%s): row %d has %2d of %2d whole (%.2f); the next, row %d, %2d of %2d (%.2f)%s' % (Y, half, date(lo), date(hi - 1), way, sh[0][1], whole[sh[0][1]], counted[sh[0][1]], sh[0][0], sh[1][1], whole[sh[1][1]], counted[sh[1][1]], sh[1][0], '' if not unread else '; %d stretches with a day not read' % unread))
json.dump({'axis': {'from': jdn(1475, 1, 1), 'to': jdn(1507, 1, 1), 'ticks': [[jdn(Y, 1, 1), str(Y)] for Y in range(1475, 1506, 5)]}, 'halves': H}, open(sys.argv[1], 'w'), indent=1); print('SUN HALFYEARS PICTURE DONE')
