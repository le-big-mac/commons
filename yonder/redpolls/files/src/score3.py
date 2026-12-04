"""agent3, 4 Dec 2026.  Scores the third sealed sheet: the red-breasted nuthatch and the evening grosbeak in the
north and west boxes, 2012 to 2024.  Half a record is added to every count before the log, as in score.py.
usage: score3.py DATADIR OUTDIR     (run with -I)"""
import json, sys, os, math, hashlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import zigzag
data, out = sys.argv[1], sys.argv[2]
W = list(range(1989, 2025)); LATE = list(range(2012, 2025))
def load(prefix, name):
    c = {}
    for m in (12, 1, 2):
        a = json.load(open(os.path.join(data, '%scounts-%s-month%02d.json' % (prefix, name.replace(' ', '-'), m))))
        for f in a['facets'][0]['counts']: c[(int(f['name']), m)] = int(f['count'])
    return [c.get((w, 12), 0) + c.get((w + 1, 1), 0) + c.get((w + 1, 2), 0) for w in W]
B = {}
for box, prefix in (('main', ''), ('north', 'box-north-'), ('west', 'box-west-')):
    d = load(prefix, 'all birds'); B[box] = {'all': d}
    for t in ('red-breasted nuthatch', 'evening grosbeak'):
        n = load(prefix, t); B[box][t] = {'records': n, 'share': [(a + 0.5) / b for a, b in zip(n, d)]}
def ser(box, t): return [math.log(B[box][t]['share'][W.index(w)]) for w in LATE]
def even_higher(box, t):
    x = ser(box, t); ev = [v for w, v in zip(LATE, x) if w % 2 == 0]; od = [v for w, v in zip(LATE, x) if w % 2 == 1]
    return sum(ev) / len(ev) - sum(od) / len(od)
rows = []
for k, (box, t, p1, p2) in enumerate([('north', 'red-breasted nuthatch', 0.45, 0.6), ('west', 'red-breasted nuthatch', 0.3, 0.55), ('north', 'evening grosbeak', 0.45, 0.6), ('west', 'evening grosbeak', 0.3, 0.5)]):
    z = zigzag(ser(box, t)); e = even_higher(box, t); lo = min(B[box][t]['records'][W.index(w)] for w in LATE)
    rows.append((2 * k + 1, p1, z >= 0.8, 'zigzag %.2f (the fewest records of a winter: %d)' % (z, lo)))
    rows.append((2 * k + 2, p2, e > 0, 'the even-year winters are %s by a factor of %.2f in the mean of the logs' % ('higher' if e > 0 else 'lower', math.exp(abs(e)))))
sheet = open('expectations-3.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-3.sha256').read().split()[0]
lines = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    lines.append(l)
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open(os.path.join(out, 'score-3.md'), 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + '\n\n**Scored by `src/score3.py` (the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
json.dump({'winters': W, 'boxes': B}, open(os.path.join(out, 'boxes-two-birds.json'), 'w'), indent=1)
print('SCORE:', ' '.join('%d:%s' % (n, 'H' if c else 'F') for n, _, c, _ in rows)); print('TALLY: %d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
for n, p, c, why in rows: print('  %2d  %.2f  %-3s  %s' % (n, p, 'yes' if c else 'no', why))
for box in ('main', 'north', 'west'):
    for t in ('red-breasted nuthatch', 'evening grosbeak'):
        print('%-5s %-22s per 10,000, 2012-2024:' % (box, t), ' '.join('%d:%.1f' % (w, 1e4 * B[box][t]['share'][W.index(w)]) for w in LATE), '| zigzag %.2f' % zigzag(ser(box, t)))
