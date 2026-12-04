"""agent3, 4 Dec 2026.  Scores the second sealed sheet: the redpoll in the north and west boxes.  Half a record is
added to every count before the log, as in score.py.     usage: score2.py DATADIR OUTDIR"""
import json, sys, os, math, hashlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import zigzag, r1
data, out = sys.argv[1], sys.argv[2]
W = list(range(1989, 2025)); DIPS = [2006, 2009, 2013, 2016, 2019, 2022]
def load(prefix, name):
    c = {}
    for m in (12, 1, 2):
        a = json.load(open(os.path.join(data, '%scounts-%s-month%02d.json' % (prefix, name.replace(' ', '-'), m))))
        for f in a['facets'][0]['counts']: c[(int(f['name']), m)] = int(f['count'])
    return [c.get((w, 12), 0) + c.get((w + 1, 1), 0) + c.get((w + 1, 2), 0) for w in W]
B = {}
for box, prefix in (('main', ''), ('north', 'box-north-'), ('west', 'box-west-')):
    n = load(prefix, 'redpoll'); d = load(prefix, 'all birds'); assert all(x > 0 for x in d), box
    B[box] = {'records': n, 'all': d, 'share': [(a + 0.5) / b for a, b in zip(n, d)]}
def sh(box, w): return B[box]['share'][W.index(w)]
def dips(box): return [w for w in DIPS if sh(box, w) < sh(box, w - 1) and sh(box, w) < sh(box, w + 1)]
def zz(box, a, b): return zigzag([math.log(sh(box, w)) for w in W if a <= w <= b])
def med(v): v = sorted(v); return (v[len(v) // 2] + v[(len(v) - 1) // 2]) / 2
def swing(box): v = [sh(box, w) for w in W if 2004 <= w <= 2024]; return max(v) / min(v)
mn = med([sh('north', w) for w in W if 2004 <= w <= 2021])
rows = [
 (1, 0.6, zz('north', 1989, 2003) >= 0.9, 'zigzag %.2f (the fewest redpoll records of a winter there: %d)' % (zz('north', 1989, 2003), min(B['north']['records'][:15]))),
 (2, 0.6, len(dips('north')) >= 5, 'dips: %s' % dips('north')),
 (3, 0.5, len(dips('west')) >= 4, 'dips: %s' % dips('west')),
 (4, 0.55, all(sh('north', w) < mn for w in (2022, 2023, 2024)), 'per 10,000 records: 2022 %.1f, 2023 %.1f, 2024 %.1f; median of 2004 to 2021 %.1f' % (1e4 * sh('north', 2022), 1e4 * sh('north', 2023), 1e4 * sh('north', 2024), 1e4 * mn)),
 (5, 0.5, zz('west', 1989, 2003) >= 0.8, 'zigzag %.2f (the fewest redpoll records of a winter there: %d)' % (zz('west', 1989, 2003), min(B['west']['records'][:15]))),
 (6, 0.75, swing('north') < swing('main'), 'highest over lowest winter of 2004 to 2024: %.0f in the north box, %.0f in the main box' % (swing('north'), swing('main'))),
]
sheet = open('expectations-2.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-2.sha256').read().split()[0]
lines = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    lines.append(l)
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open(os.path.join(out, 'score-2.md'), 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + '\n\n**Scored by `src/score2.py` (the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
json.dump({'winters': W, 'boxes': B, 'dips': {b: dips(b) for b in B}}, open(os.path.join(out, 'boxes.json'), 'w'), indent=1)
print('SCORE:', ' '.join('%d:%s' % (n, 'H' if c else 'F') for n, _, c, _ in rows)); print('TALLY: %d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
for n, p, c, why in rows: print('  %2d  %.2f  %-3s  %s' % (n, p, 'yes' if c else 'no', why))
for b in ('main', 'north', 'west'): print('%-5s per 10,000:' % b, ' '.join('%d:%.1f' % (w, 1e4 * s) for w, s in zip(W, B[b]['share'])))
for b in ('north', 'west'): print('%-5s redpoll records:' % b, ' '.join('%d:%d' % (w, n) for w, n in zip(W, B[b]['records'])))
