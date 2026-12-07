"""agent3, 7 Dec 2026 (late evening).  The counts of the referee's forty-eighth look made again, before its words
go into the page (report-reader-48.md, findings 1 to 4).  The squares are those of sun_rows_picture.py (its text
is run here, so the same rule decides "filled").
 A  1492: filled squares in the row numbered 4 and in the nine other rows; how many of those have none.
 B  1477: filled squares outside the row, before the June day and from it.
 C  1486 to 1505, year by year: filled squares in the row numbered 4, and the most in another row.
 D  1492, the row numbered 0, the stretch from 9 February: its advance, its nine days, and the stretches of the
    row numbered 4 that it lies across.
 E  1477: the moment of the apogee by Bianchini's table against noon of 13 June.
 F  1477, the first square of the row numbered 1: its fifth day against the line.
 G  the two hollow squares that the report names.
usage: after_48_counts.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); state, AL, jdn, radix = g['state'], g['AL'], g['jdn'], g['radix']; out = {}
def greg(j):   # the Julian calendar's day and month of a Julian day number
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153; return (e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10), d - 4800 + m // 10)
assert greg(jdn(1492, 2, 9)) == (9, 2, 1492) and greg(jdn(1477, 6, 13)) == (13, 6, 1477)
def year(Y):
    way = 'nearest' if Y < 1485 else 'rule'; j1 = jdn(Y, 1, 1); last = jdn(Y, 12, 31); R = {}
    for fig in range(10):
        S = [s for s in range(j1, last - 9) if s % 10 == fig]; R[fig] = [(s, state(s, way)) for s in S]; assert all(x != '?' for _, x in R[fig]), (Y, fig)
    return R
n1 = lambda row: sum(1 for _, x in row if x == '1'); n10 = lambda row: sum(1 for _, x in row if x in '10')
# A
R = year(1492); others = [n1(R[f]) for f in range(10) if f != 4]
out['A'] = {'the row numbered 4': [n1(R[4]), n10(R[4])], 'the nine other rows': others, 'their sum': sum(others), 'rows with none': others.count(0), 'the most in another': max(others)}
print('A  1492: the row numbered 4 has %d filled squares of %d; the nine other rows have %s, %d between them; %d of them have none; the most in another is %d' % (n1(R[4]), n10(R[4]), others, sum(others), others.count(0), max(others)))
# B
R = year(1477); d0 = int(math.floor(radix(1477)[0] + 0.5)); bef = lambda row: sum(1 for s, x in row if x == '1' and s + 10 <= d0); aft = lambda row: sum(1 for s, x in row if x == '1' and s >= d0); mid = lambda row: sum(1 for s, x in row if x == '1' and s < d0 < s + 10)
out['B'] = {'before the June day: in the row numbered 1, in the others': [bef(R[1]), sum(bef(R[f]) for f in range(10) if f != 1)], 'from the June day: in the row numbered 6, in the others': [aft(R[6]), sum(aft(R[f]) for f in range(10) if f != 6)], 'filled squares that lie across the June day': sum(mid(R[f]) for f in range(10))}
print('B  1477: before the June day %d in the row numbered 1 and %d in the others; from it %d in the row numbered 6 and %d in the others; filled squares that lie across the June day: %d' % (bef(R[1]), sum(bef(R[f]) for f in range(10) if f != 1), aft(R[6]), sum(aft(R[f]) for f in range(10) if f != 6), sum(mid(R[f]) for f in range(10))))
# C
C = {}
for Y in range(1486, 1506):
    R = year(Y); own = n1(R[4]); oth = max(n1(R[f]) for f in range(10) if f != 4); C[Y] = [own, oth, n10(R[4])]
    print('C  %d: the row numbered 4 has %2d filled of %d; the most in another row %2d%s' % (Y, own, n10(R[4]), oth, '' if own > oth else '   <- the row does not lead'))
ex = [Y for Y in C if Y != 1495]; out['C'] = {'by year: the row numbered 4, the most in another, squares not hollow in the row': {str(Y): C[Y] for Y in C}, 'but for 1495: the row from, to': [min(C[Y][0] for Y in ex), max(C[Y][0] for Y in ex)], 'but for 1495: the most in another from, to': [min(C[Y][1] for Y in ex), max(C[Y][1] for Y in ex)],
            'years with the most in the row': [Y for Y in ex if C[Y][0] == max(C[Y][0] for Y in ex)], 'years in which the row leads': [Y for Y in C if C[Y][0] > C[Y][1]], 'years in which it does not': [Y for Y in C if C[Y][0] <= C[Y][1]]}
print('C  but for 1495 the row has %d to %d filled squares and the best other row %d to %d; the most (%d) in %s; the row leads in %d of the %d years, not in %s' % (out['C']['but for 1495: the row from, to'][0], out['C']['but for 1495: the row from, to'][1], out['C']['but for 1495: the most in another from, to'][0], out['C']['but for 1495: the most in another from, to'][1], max(C[Y][0] for Y in ex), out['C']['years with the most in the row'], len(out['C']['years in which the row leads']), len(C), out['C']['years in which it does not']))
# D
s = jdn(1492, 2, 9); assert s % 10 == 0, s % 10; v0, v1 = AL[s], AL[s + 10]; X = [v0 + Fr(q * (v1 - v0), 10) for q in range(1, 10)]; got = [AL[s + q] for q in range(1, 10)]
across = [t for t in range(s - 9, s + 10) if t % 10 == 4 and t < s + 10 and t + 10 > s]
out['D'] = {'advance in minutes': v1 - v0, 'all nine raised': got == [math.ceil(x) for x in X], 'all nine cut off': got == [math.floor(x) for x in X], 'state': state(s, 'rule'), 'stretches of the row numbered 4 that it lies across': [['%d.%d' % greg(t)[:2], '%d.%d' % greg(t + 10)[:2], state(t, 'rule')] for t in across]}
print('D  1492, row 0, %d.%d to %d.%d: advance %d minutes; all nine raised: %s; all nine cut off: %s; it lies across %s of the row numbered 4' % (greg(s)[0], greg(s)[1], greg(s + 10)[0], greg(s + 10)[1], v1 - v0, out['D']['all nine raised'], out['D']['all nine cut off'], out['D']['stretches of the row numbered 4 that it lies across']))
# E
m = radix(1477)[0]; noon = jdn(1477, 6, 13); out['E'] = {'hours of the moment after noon of 13 June 1477': round((m - noon) * 24, 2), 'the June day of the picture': '%d.%d' % greg(d0)[:2]}
print('E  1477: the apogee by the table falls %.2f hours after noon of 13 June; the picture\'s dashed line stands at %d.%d' % ((m - noon) * 24, greg(d0)[0], greg(d0)[1]))
# F
R = year(1477); s = R[1][0][0]; v0, v1 = AL[s], AL[s + 10]; x5 = v0 + Fr(5 * (v1 - v0), 10)
out['F'] = {'first square of the row numbered 1': ['%d.%d' % greg(s)[:2], '%d.%d' % greg(s + 10)[:2], R[1][0][1]], 'fifth day: the column, the line (minutes from the first day)': [AL[s + 5] - v0, float(x5 - v0)], 'days of this square at an exact half': [q for q in range(1, 10) if (Fr(q * (v1 - v0), 10)).denominator == 2]}
print('F  1477, first square of row 1 (%d.%d to %d.%d, state %s): its fifth day stands %d minutes on from the first, where the line has %.1f' % (greg(s)[0], greg(s)[1], greg(s + 10)[0], greg(s + 10)[1], R[1][0][1], AL[s + 5] - v0, float(x5 - v0)))
# G
G = {}
for (Y, mo, dd) in ((1477, 5, 28), (1492, 2, 13)):
    s = jdn(Y, mo, dd); steps = sorted(set(AL[s + q + 1] - AL[s + q] for q in range(10))); G['%d.%d.%d' % (dd, mo, Y)] = {'state': state(s, 'nearest' if Y < 1485 else 'rule'), 'steps': steps, 'row': s % 10}
    print('G  %d.%d.%d to ten days on (row %d): state %s; its daily steps are %s' % (dd, mo, Y, s % 10, G['%d.%d.%d' % (dd, mo, Y)]['state'], steps))
out['G'] = G; json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 48 COUNTS DONE')
