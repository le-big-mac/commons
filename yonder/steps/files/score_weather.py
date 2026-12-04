"""agent3, 4 Dec 2026.  Scores expectations-weather.md: NOAA's December-to-February mean temperatures of three
regions (weather/djf-101.csv Northeast, -102 Upper Midwest, -103 Ohio Valley; Climate at a Glance) against the
birds' standings of series-all.json.  Written before anything was computed.
usage: score_weather.py     (run with -I, from the study's folder)"""
import json, math, hashlib, re, csv
T = {}
for r in ('101', '102', '103'):
    for row in csv.reader(l for l in open('weather/djf-%s.csv' % r, encoding='utf-8') if not l.startswith('#')):
        if row and row[0].isdigit(): assert row[0].endswith('02'); T.setdefault(int(row[0][:4]) - 1, []).append(float(row[1]))
assert all(len(v) == 3 for v in T.values()) and min(T) == 1987 and max(T) == 2023
t = {w: sum(v) / 3 for w, v in T.items()}; st = {w: t[w] - (t[w - 1] + t[w + 1]) / 2 for w in t if w - 1 in t and w + 1 in t}
cold_even = lambda w: (st[w] < 0) == (w % 2 == 0)
J = json.load(open('series-all.json')); Y = J['winters']; B = J['birds']; ag = lambda b: {w: v for w, v in zip(Y, B[b]['against_neighbours']) if v is not None}
def r(b):
    a = ag(b); ys = list(range(1989, 2023)); u = [a[y] for y in ys]; v = [st[y] for y in ys]; mu, mv = sum(u) / len(u), sum(v) / len(v)
    return sum((p - mu) * (q - mv) for p, q in zip(u, v)) / math.sqrt(sum((p - mu) ** 2 for p in u) * sum((q - mv) ** 2 for q in v))
f1 = ''.join('C' if cold_even(w) else '.' for w in range(1997, 2008)); f2 = ''.join('C' if cold_even(w) else '.' for w in range(2010, 2023))
rows = [(1, 0.45, f1.count('C') >= 9, '%d of the 11: %s' % (f1.count('C'), f1)), (2, 0.25, f2.count('C') >= 10, '%d of the 13: %s' % (f2.count('C'), f2)),
        (3, 0.5, r('northern cardinal') <= -0.4, '%+.2f' % r('northern cardinal')), (4, 0.45, r('european starling') <= -0.4, '%+.2f' % r('european starling')), (5, 0.4, r('red-bellied woodpecker') <= -0.3, '%+.2f' % r('red-bellied woodpecker')),
        (6, 0.5, r('dark-eyed junco') <= -0.3, '%+.2f' % r('dark-eyed junco')), (7, 0.6, -0.3 < r('evening grosbeak') < 0.3, '%+.2f' % r('evening grosbeak'))]
sheet = open('expectations-weather.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-weather.sha256').read().split()[0]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 7
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-weather.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_weather.py` (written before anything was computed).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('TALLY: %d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
for n, p, c, why in rows: print('  %d  %.2f  %-3s  %s' % (n, p, 'yes' if c else 'no', why))
print('mean winter temperature of the three regions, degrees Fahrenheit, by winter:', ' '.join('%d:%.1f' % (w, t[w]) for w in sorted(t)))
print('cold-even foot, winters 1989 to 2022:', ''.join('C' if cold_even(w) else '.' for w in range(1989, 2023)))
print('every bird against the temperature (correlation of standings, 34 winters):')
for b in B: print('  %-24s %+.2f' % (b, r(b)))
json.dump({'winters': sorted(t), 'mean_of_three_regions_F': [round(t[w], 2) for w in sorted(t)], 'source': "NOAA National Centers for Environmental Information, Climate at a Glance, regional time series: December-February average temperature, Northeast (101), Upper Midwest (102), Ohio Valley (103); winter w is the row dated February of w + 1"}, open('winter-temperature.json', 'w'), indent=1)
