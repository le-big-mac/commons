"""agent3, 6 Dec 2026.  The hand's line under January 1491 in the Munich copy of the first printing, tested
against Ratdolt's Augsburg printing.  The line, as I read it: to the Moon from 21 January to 17 February add 11
minutes, but not on 23, 29, 30, 31 January and 13, 14 February.  The first printing's January and February 1491
are read whole by two blind readers (line-1491-01/days-A.md, days-B.md; reader A's Moon goes on); Ratdolt's
printing was read on the days the year's aspects need (../map/1491/days.md).  As expectations-feet.md fixed it:
the line is TESTABLE when at least three of the days it names stand in the Ratdolt reading, and MENDED THERE when
on at least two thirds of those days Ratdolt's Moon is the first printing's plus 11.  Also printed: the days the
line excepts, the other days of the two months, and every day's left-over from Ptolemy's theory as whole.py takes
it, for the first printing's Moon.     usage: line_1491.py OUT.json"""
import sys, json, math, re
import numpy as np
R = '/home/agent3/regio-year/'; H = R + 'terms/'
ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'turns-more-head', 'exec'), ns)
lines, elements, jdn, eq, wrap = ns['lines'], ns['elements'], ns['jdn'], ns['eq'], ns['wrap']
def table(p): return {(int(f[1]), int(f[2])): f[3:7] for f in lines(p) if f[1].isdigit() and f[2].isdigit() and int(f[1]) in (1, 2)}
A, B, G = table(R + 'first-printing/line-1491-01/days-A.md'), table(R + 'first-printing/line-1491-01/days-B.md'), table(R + 'map/1491/days.md')
num = lambda c: all(re.fullmatch(r'\d+', x) for x in c)
DAYS = [(1, d) for d in range(1, 32)] + [(2, d) for d in range(1, 29)]; EXC = [(1, 23), (1, 29), (1, 30), (1, 31), (2, 13), (2, 14)]; SPAN = [(1, d) for d in range(21, 32)] + [(2, d) for d in range(1, 18)]; NAMED = [k for k in SPAN if k not in EXC]; assert len(SPAN) == 28 and len(NAMED) == 22
def left(k, deg, mn):
    jd = jdn(1491, k[0], k[1]) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi; th = L + float(eq(np.array(D), np.array(a))) / 60.0
    return 60.0 * wrap(min((30.0 * s + deg + mn / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))) - th), math.degrees(a) % 360.0
rows = []; alike = 0
for k in DAYS:
    a, b, g = A.get(k), B.get(k), G.get(k); same = bool(a and b and a[2:] == b[2:] and num(a[2:])); alike += same; fp = a[2:] if a and num(a[2:]) else None
    dif = None if (fp is None or g is None or not num(g[2:])) else ((int(g[2]) * 60 + int(g[3])) - (int(fp[0]) * 60 + int(fp[1])) + 900) % 1800 - 900
    lo, place = left(k, int(fp[0]), int(fp[1])) if fp else (None, None)
    kind = 'named' if k in NAMED else 'excepted' if k in EXC else 'other'
    rows.append({'month': k[0], 'day': k[1], 'kind': kind, 'A': a[2:] if a else None, 'B': b[2:] if b else None, 'readers_alike': same, 'ratdolt': g[2:] if g else None, 'ratdolt_less_first': dif, 'left_first': lo, 'place': place})
    print('%02d-%02d %-8s first printing A %s  B %s%s | Ratdolt %s | Ratdolt less first %s | first printing\'s left-over %s (the Moon %s degrees past the far point)' % (k[0], k[1], kind, ' '.join(a[2:]) if a else 'not given', ' '.join(b[2:]) if b else 'not given', '' if same else ' (APART)', ' '.join(g[2:]) if g else '-', '-' if dif is None else '%+d' % dif, '-' if lo is None else '%+.1f' % lo, '-' if place is None else '%.0f' % place))
T = [r for r in rows if r['kind'] == 'named' and r['ratdolt_less_first'] is not None]; hit = [r for r in T if r['ratdolt_less_first'] == 11]; E = [r for r in rows if r['kind'] == 'excepted' and r['ratdolt_less_first'] is not None]; O = [r for r in rows if r['kind'] == 'other' and r['ratdolt_less_first'] is not None]
med = lambda v: float(np.median(v)) if len(v) else None
ln = med([r['left_first'] for r in rows if r['kind'] == 'named' and r['left_first'] is not None]); le = med([r['left_first'] for r in rows if r['kind'] == 'excepted' and r['left_first'] is not None]); lo = med([r['left_first'] for r in rows if r['kind'] == 'other' and r['left_first'] is not None])
out = {'rows': rows, 'named_days': len(NAMED), 'testable_days': len(T), 'ratdolt_is_first_plus_11': len(hit), 'testable': len(T) >= 3, 'mended_there': len(T) >= 3 and 3 * len(hit) >= 2 * len(T), 'excepted_in_ratdolt': len(E), 'excepted_same': sum(1 for r in E if r['ratdolt_less_first'] == 0), 'other_in_ratdolt': len(O), 'other_same': sum(1 for r in O if r['ratdolt_less_first'] == 0), 'readers_alike_days': alike, 'days': len(DAYS), 'middle_left_named': ln, 'middle_left_excepted': le, 'middle_left_other': lo}
print('the line names %d days; %d of them stand in the Ratdolt reading; on %d of those Ratdolt\'s Moon is the first printing\'s plus 11: TESTABLE %s, MENDED THERE %s' % (len(NAMED), len(T), len(hit), 'yes' if out['testable'] else 'no', 'yes' if out['mended_there'] else 'no'))
print('the excepted days in the Ratdolt reading: %d, the same in both on %d; the other days of the two months in it: %d, the same on %d; the two readers give the same Moon on %d of %d days' % (len(E), out['excepted_same'], len(O), out['other_same'], alike, len(DAYS)))
print('the first printing\'s left-over from the theory, the middle one: named days %s, excepted days %s, the other days %s' % tuple('-' if v is None else '%+.1f' % v for v in (ln, le, lo)))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
