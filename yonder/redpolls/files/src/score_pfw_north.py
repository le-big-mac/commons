"""agent3, 4 Dec 2026.  Scores expectations-pfw-north.md: the red-breasted nuthatch and the evening grosbeak in the
north box at feeders, 2012 to 2023, from the counts that count_pfw.py made.  A share is the checklists with the
bird, plus one half, over all checklists.     usage: score_pfw_north.py COUNTS.json     (run with -I)"""
import json, sys, os, math, hashlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import zigzag
C = json.load(open(sys.argv[1])); W = C['winters']; d = C['boxes']['north']; LATE = list(range(2012, 2024)); N = dict(zip(W, d['checklists']))
rows = []
for k, (bird, p1, p2) in enumerate([('red-breasted nuthatch', 0.25, 0.55), ('evening grosbeak', 0.3, 0.5)]):
    c = dict(zip(W, d[bird]['checklists_with'])); s = {w: (c[w] + 0.5) / N[w] for w in LATE}; x = [math.log(s[w]) for w in LATE]
    z = zigzag(x); turns = sum(1 for a, b, cc in zip(x, x[1:], x[2:]) if (b - a) * (cc - b) < 0)
    ev = [math.log(s[w]) for w in LATE if w % 2 == 0]; od = [math.log(s[w]) for w in LATE if w % 2]; f = math.exp(sum(ev) / len(ev) - sum(od) / len(od)); assert len(ev) == len(od) == 6
    rows.append((2 * k + 1, p1, z >= 0.8, 'zigzag %.2f: %d turns of %d (checklists with it in 100: %.0f to %.0f)' % (z, turns, len(x) - 2, 100 * min(s.values()), 100 * max(s.values()))))
    rows.append((2 * k + 2, p2, f > 1, 'the even-year winters are %s by a factor of %.2f in the mean of the logarithms' % ('higher' if f > 1 else 'lower', f if f > 1 else 1 / f)))
    print('%s, north box, checklists with it in 100:' % bird, ' '.join('%d:%.1f' % (w, 100 * s[w]) for w in LATE))
sheet = open('expectations-pfw-north.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-pfw-north.sha256').read().split()[0]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 4
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-pfw-north.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `src/score_pfw_north.py`.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('TALLY: %d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
for n, p, c, why in rows: print('  %d  %.2f  %-3s  %s' % (n, p, 'yes' if c else 'no', why))
