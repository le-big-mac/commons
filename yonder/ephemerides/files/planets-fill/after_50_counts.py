"""agent3, 7 Dec 2026 (night).  The counts of the referee's fiftieth look made again, before its words go into the
page (report-reader-50.md, findings 1 to 5).  Two counts: the picture's (sun_halfyears_picture.py's, read from its
file) and the fold's looser one, made here: a stretch is straight if ONE height, any height, at which the line is
cut gives all nine days between (some f from 0 up to 1 with every day equal to the whole part of the line's value
plus f); stretches whose advance is a whole number of tens are left out, as there.
 A  the first half of 1476: the rows that share the largest share, and what the count of June days would be.
 B  1495, both half-years, by both counts: the row numbered 4, the rows numbered 2 and 3, the best other row.
 C  1506, both half-years, by both counts: the rows numbered 4, 5 and 9; the day on which row 5's stretches begin.
 D  the second half of 1485: its two best rows.
 E  the second count (any of the three ways): 1476's first half, 1495's second, 1497's second.
usage: after_50_counts.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); state, AL, jdn, radix = g['state'], g['AL'], g['jdn'], g['radix']; out = {}
H1 = dict(((h['year'], h['half']), h) for h in json.load(open(D + 'sun-halfyears-picture.json'))['halves']); H2 = dict(((h['year'], h['half']), h) for h in json.load(open(D + 'sun-halfyears-picture-2.json'))['halves'])
def loose(s):          # one height, any height
    if not all(s + q in AL for q in range(11)): return None
    v0, v1 = AL[s], AL[s + 10]; Dd = v1 - v0
    if Dd % 10 == 0: return None
    lo, hi = Fr(0), Fr(1)
    for q in range(1, 10):
        x = v0 + Fr(q * Dd, 10); gq = AL[s + q]; lo = max(lo, gq - x); hi = min(hi, gq + 1 - x)
    return lo < hi
def loose_rows(Y, half):
    d0 = int(math.floor(radix(Y)[0] + 0.5)); lo, hi = (jdn(Y, 1, 1), d0) if half == 'a' else (d0, jdn(Y + 1, 1, 1)); w = [0] * 10; c = [0] * 10
    for s in range(lo, hi - 9):
        k = loose(s)
        if k is None: continue
        c[s % 10] += 1; w[s % 10] += bool(k)
    return w, c
# A
h = H1[(1476, 'a')]; sh = [(h['whole'][p], h['counted'][p]) for p in range(10)]; top = max(Fr(w, c) for w, c in sh); tied = [p for p in range(10) if Fr(*sh[p]) == top]; hb = H1[(1476, 'b')]
out['A'] = {'rows with the largest share in the first half of 1476': tied, 'their counts': [list(sh[p]) for p in tied], 'the row the program took': h['best row'], 'the best row of the second half': hb['best row'], 'its count': [hb['whole'][hb['best row']], hb['counted'][hb['best row']]]}
print('A  first half of 1476: the rows %s share the largest share (%s); the program took %d; the second half\'s best row is %d (%d of %d); with another row taken the June day of 1476 would count as a change: %s' % (tied, ', '.join('%d of %d' % sh[p] for p in tied), h['best row'], hb['best row'], hb['whole'][hb['best row']], hb['counted'][hb['best row']], any(p != hb['best row'] for p in tied)))
# B
B = {}
for half in 'ab':
    h = H1[(1495, half)]; w, c = loose_rows(1495, half); oth = max(range(10), key=lambda p: (Fr(h['whole'][p], h['counted'][p]) if p != 4 else Fr(-1))); otl = max(range(10), key=lambda p: (Fr(w[p], c[p]) if p != 4 else Fr(-1)))
    B[half] = {'the picture\'s count: rows 4, 2, 3': [[h['whole'][p], h['counted'][p]] for p in (4, 2, 3)], 'its best other row': [oth, h['whole'][oth], h['counted'][oth]], 'the looser count: rows 4, 2, 3': [[w[p], c[p]] for p in (4, 2, 3)], 'its best other row': [otl, w[otl], c[otl]]}
    print('B  1495%s: the picture\'s count: row 4 %d of %d, row 2 %d of %d, row 3 %d of %d, the best other row %d with %d of %d | the looser count: row 4 %d of %d, row 2 %d of %d, row 3 %d of %d, the best other row %d with %d of %d' % (half, h['whole'][4], h['counted'][4], h['whole'][2], h['counted'][2], h['whole'][3], h['counted'][3], oth, h['whole'][oth], h['counted'][oth], w[4], c[4], w[2], c[2], w[3], c[3], otl, w[otl], c[otl]))
wy = [0] * 10; cy = [0] * 10
for half in 'ab':
    w, c = loose_rows(1495, half); wy = [x + y for x, y in zip(wy, w)]; cy = [x + y for x, y in zip(cy, c)]
B['year, the looser count'] = {'row 4': [wy[4], cy[4]], 'the most in another row': max(wy[p] for p in range(10) if p != 4)}; out['B'] = B
print('B  1495, both half-years together, the looser count: row 4 %d of %d; the most in another row %d (the fold has 27 of 36 and 23, counted over the year without the cut at the June day)' % (wy[4], cy[4], B['year, the looser count']['the most in another row']))
# C
C = {}
for half in 'ab':
    h = H1[(1506, half)]; w, c = loose_rows(1506, half); C[half] = {'the picture\'s count: rows 4, 5, 9': [[h['whole'][p], h['counted'][p]] for p in (4, 5, 9)], 'the looser count: rows 4, 5, 9': [[w[p], c[p]] for p in (4, 5, 9)]}
    print('C  1506%s: the picture\'s count: row 4 %d of %d, row 5 %d of %d, row 9 %d of %d | the looser count: row 4 %d of %d, row 5 %d of %d, row 9 %d of %d' % (half, h['whole'][4], h['counted'][4], h['whole'][5], h['counted'][5], h['whole'][9], h['counted'][9], w[4], c[4], w[5], c[5], w[9], c[9]))
C['the last figure of 1 January 1506'] = jdn(1506, 1, 1) % 10; out['C'] = C; print('C  the Julian day number of 1 January 1506 ends in %d' % (jdn(1506, 1, 1) % 10))
# D
h = H1[(1485, 'b')]; out['D'] = {'best row': [h['best row'], h['whole'][h['best row']], h['counted'][h['best row']]], 'next row': [h['next row'], h['whole'][h['next row']], h['counted'][h['next row']]]}
print('D  second half of 1485: row %d has %d of %d, row %d has %d of %d' % (h['best row'], h['whole'][h['best row']], h['counted'][h['best row']], h['next row'], h['whole'][h['next row']], h['counted'][h['next row']]))
# E
e = {}
for (Y, half) in ((1476, 'a'), (1495, 'b'), (1497, 'b')):
    h = H2[(Y, half)]; e['%d%s' % (Y, half)] = {'best row': [h['best row'], h['whole'][h['best row']], h['counted'][h['best row']]], 'row 4': [h['whole'][4], h['counted'][4]]}
    print('E  the second count, %d%s: its best row %d with %d of %d; the row numbered 4 has %d of %d' % (Y, half, h['best row'], h['whole'][h['best row']], h['counted'][h['best row']], h['whole'][4], h['counted'][4]))
out['E'] = e; json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 50 COUNTS DONE')
