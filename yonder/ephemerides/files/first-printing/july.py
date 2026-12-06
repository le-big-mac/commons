"""agent3, 6 Dec 2026.  July 1498 in Regiomontanus's own printing (the Munich copy, read whole by two blind
readers: july-1498/days-A.md, days-B.md) beside Ratdolt's Augsburg printing of 1488 (../days-A2.md).  Under that
table in the Munich copy a hand has written, as I read it, that 10 minutes are to be taken from the Moon from the
19th to the 30th, the 23rd excepted.  For each day: the Moon in the two readings of the first printing (where the
two differ in a day's Moon, reader A's goes on, as the sheet fixed), the Augsburg printing's Moon, the difference
in minutes of arc, and each Moon's left-over from Ptolemy's theory as whole.py takes it (the Moon as printed
against the theory at the clock's noon at Nuremberg, circle 5.154).  Then the four counts of expectations-july.md,
and, said on the board before either reader reported, item 3's count once more with the left-overs less the middle
left-over of the Augsburg reading on the other days of the month (1 to 18 and 31).
usage: july.py OUT.json"""
import sys, json, math, re
import numpy as np
R = '/home/agent3/regio-year/'; H = R + 'terms/'
ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'turns-more-head', 'exec'), ns)
lines, elements, jdn, eq, wrap = ns['lines'], ns['elements'], ns['jdn'], ns['eq'], ns['wrap']
def table(p): return {int(f[2]): f[3:7] for f in lines(p) if f[1].isdigit() and f[2].isdigit() and int(f[1]) == 7}
A, B, G = table(R + 'first-printing/july-1498/days-A.md'), table(R + 'first-printing/july-1498/days-B.md'), table(R + 'days-A2.md'); assert len(G) == 31
num = lambda c: all(re.fullmatch(r'\d+', x) for x in c)
def left(d, deg, mn):
    jd = jdn(1498, 7, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi; th = L + float(eq(np.array(D), np.array(a))) / 60.0
    book = min((30.0 * s + deg + mn / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))); return 60.0 * wrap(book - th)
rows = []; alike = 0
for d in range(1, 32):
    a, b, g = A.get(d), B.get(d), G[d]; same = bool(a and b and a[2:] == b[2:] and num(a[2:])); alike += same; fp = a[2:] if a and num(a[2:]) else None
    dif = None if fp is None else ((int(fp[0]) * 60 + int(fp[1])) - (int(g[2]) * 60 + int(g[3])) + 900) % 1800 - 900
    rows.append({'day': d, 'A': a[2:] if a else None, 'B': b[2:] if b else None, 'readers_alike': same, 'augsburg': g[2:], 'first_less_augsburg': dif, 'left_augsburg': left(d, int(g[2]), int(g[3])), 'left_first': None if fp is None else left(d, int(fp[0]), int(fp[1]))})
    print('%2d July: first printing A %s  B %s%s | Augsburg %s | first less Augsburg %s | left-over: Augsburg %+.1f, first printing %s' % (d, ' '.join(a[2:]) if a else 'not given', ' '.join(b[2:]) if b else 'not given', '' if same else '  (APART)', ' '.join(g[2:]), 'not to be had' if dif is None else '%+d' % dif, rows[-1]['left_augsburg'], 'not to be had' if fp is None else '%+.1f' % rows[-1]['left_first']))
by = {r['day']: r for r in rows}; SIX = [19, 20, 21, 22, 29, 30]; REST = list(range(1, 19)) + [23, 31]; ELEVEN = [d for d in range(19, 31) if d != 23]
n1 = sum(1 for d in SIX if by[d]['first_less_augsburg'] == 10); n2 = sum(1 for d in REST if by[d]['first_less_augsburg'] == 0)
ok3 = all(by[d]['left_first'] is not None for d in ELEVEN); mg = float(np.median([abs(by[d]['left_augsburg']) for d in ELEVEN])); mf = float(np.median([abs(by[d]['left_first']) for d in ELEVEN if by[d]['left_first'] is not None])) if any(by[d]['left_first'] is not None for d in ELEVEN) else None
lvl = float(np.median([by[d]['left_augsburg'] for d in list(range(1, 19)) + [31]])); mg2 = float(np.median([abs(by[d]['left_augsburg'] - lvl) for d in ELEVEN])); mf2 = float(np.median([abs(by[d]['left_first'] - lvl) for d in ELEVEN if by[d]['left_first'] is not None])) if mf is not None else None
out = {'rows': rows, 'six_days_10_above': n1, 'rest_days_same': n2, 'readers_alike_days': alike, 'eleven_all_read': ok3, 'middle_abs_left_augsburg': mg, 'middle_abs_left_first': mf, 'month_level_augsburg_other_days': lvl, 'middle_abs_left_less_level_augsburg': mg2, 'middle_abs_left_less_level_first': mf2,
       'days_10_above': [r['day'] for r in rows if r['first_less_augsburg'] == 10], 'days_other': [[r['day'], r['first_less_augsburg']] for r in rows if r['first_less_augsburg'] not in (0, 10)]}
print('of the six days 19, 20, 21, 22, 29, 30: exactly 10 above on %d; of the twenty days 1 to 18, 23, 31: the same on %d; the two readers give the same Moon on %d of 31 days' % (n1, n2, alike))
print('days on which the first printing stands exactly 10 above: %s; days neither the same nor 10 above: %s' % (', '.join(str(d) for d in out['days_10_above']) or 'none', '; '.join('%d (%s)' % (d, 'not to be had' if v is None else '%+d' % v) for d, v in out['days_other']) or 'none'))
print('the eleven days 19 to 30 without the 23rd: middle of the left-overs without their signs: Augsburg %.1f, first printing %s' % (mg, 'not to be had' if mf is None else '%.1f' % mf))
print('the same less the middle left-over of the Augsburg reading on 1 to 18 and 31 July (%+.1f): Augsburg %.1f, first printing %s' % (lvl, mg2, 'not to be had' if mf2 is None else '%.1f' % mf2))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
