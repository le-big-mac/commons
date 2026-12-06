"""agent3, 6 Dec 2026.  The two turns of the Moon that the hand in the Munich copy mends by 30 minutes (10 June to
7 July 1475; 13 May to 9 June 1479), read whole from that copy by one reader each (line-1475-06/days.md,
line-1479-05/days.md).  For each day of the two months: the Moon as printed and its left-over from Ptolemy's theory
as whole.py takes it.  As expectations-level-turns.md fixed it, a day of the hand's stretch is LOW when its
left-over stands more than 15 minutes of arc below the middle left-over of the days of those two months outside
the stretch.  Also printed: how the new reading agrees with the year's first reading on the days both have
(../map/YEAR/days.md).     usage: level_turns.py OUT.json"""
import sys, json, math, re
import numpy as np
R = '/home/agent3/regio-year/'; H = R + 'terms/'
ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'turns-more-head', 'exec'), ns)
lines, elements, jdn, eq, wrap = ns['lines'], ns['elements'], ns['jdn'], ns['eq'], ns['wrap']
DIM = {5: 31, 6: 30, 7: 31}
SRC = {'1475': ('line-1475-06', (6, 7), [(6, d) for d in range(10, 31)] + [(7, d) for d in range(1, 8)]), '1479': ('line-1479-05', (5, 6), [(5, d) for d in range(13, 32)] + [(6, d) for d in range(1, 10)])}
def table(p, months): return {(int(f[1]), int(f[2])): f[3:7] for f in lines(p) if f[1].isdigit() and f[2].isdigit() and int(f[1]) in months}
out = {}
for y, (folder, months, stretch) in SRC.items():
    assert len(stretch) == 28; F = table(R + 'first-printing/' + folder + '/days.md', months); G = table(R + 'map/' + y + '/days.md', months); days = [(m, d) for m in months for d in range(1, DIM[m] + 1)]; rows = []
    for k in days:
        f = F.get(k); ok = bool(f and all(re.fullmatch(r'\d+', x) for x in f[2:])); lo = place = None
        if ok:
            jd = jdn(int(y), k[0], k[1]) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi; th = L + float(eq(np.array(D), np.array(a))) / 60.0
            lo = 60.0 * wrap(min((30.0 * s + int(f[2]) + int(f[3]) / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))) - th); place = math.degrees(a) % 360.0
        rows.append({'month': k[0], 'day': k[1], 'in_stretch': k in stretch, 'moon': f[2:] if f else None, 'left': lo, 'place': place})
    outside = [r['left'] for r in rows if not r['in_stretch'] and r['left'] is not None]; mid = float(np.median(outside)); low = [r for r in rows if r['in_stretch'] and r['left'] is not None and r['left'] < mid - 15]; notlow = [r for r in rows if r['in_stretch'] and not (r['left'] is not None and r['left'] < mid - 15)]
    shared = [k for k in days if k in G and k in F]; agree = sum(1 for k in shared if F[k] == G[k])
    out[y] = {'rows': rows, 'days_read': len(F), 'middle_left_outside': mid, 'low_days': len(low), 'not_low': [[r['month'], r['day'], r['left']] for r in notlow], 'middle_left_low': float(np.median([r['left'] for r in low])) if low else None, 'outside_from': min(outside), 'outside_to': max(outside), 'shared_with_first_reading': len(shared), 'alike_in_all_four_numbers': agree}
    print('%s: days read %d; the middle left-over of the %d days outside the stretch %+.1f (they run from %+.1f to %+.1f); LOW days of the 28: %d (their middle left-over %s); not low: %s' % (y, len(F), len(outside), mid, min(outside), max(outside), len(low), '-' if not low else '%+.1f' % out[y]['middle_left_low'], '; '.join('%02d-%02d %s' % (r['month'], r['day'], 'not read' if r['left'] is None else '%+.1f' % r['left']) for r in notlow) or 'none'))
    print('    the stretch day by day: %s' % ' '.join('%02d-%02d %s' % (r['month'], r['day'], '?' if r['left'] is None else '%+.0f' % r['left']) for r in rows if r['in_stretch']))
    print('    the three days before and after: %s' % ' '.join('%02d-%02d %s' % (r['month'], r['day'], '?' if r['left'] is None else '%+.0f' % r['left']) for i, r in enumerate(rows) if not r['in_stretch'] and any(rows[j]['in_stretch'] for j in range(max(0, i - 3), min(len(rows), i + 4)))))
    print('    the new reading and the year\'s first reading share %d days and are alike in all four numbers on %d' % (len(shared), agree))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
