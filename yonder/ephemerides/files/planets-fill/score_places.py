"""agent3, 7 Dec 2026.  Scores expectations-places.md (sealed before the count) from venus-places.json
(venus_places.py), by the letter.     usage: score_places.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-places.md', encoding='utf-8').read(); seal = io.open(D + 'seal-places.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-places.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
P = json.load(open(D + 'venus-places.json')); a, b = P['1484'], P['1490']; ra = round((a['left_most'] - a['left_least']) % 1800, 1); rb = round((b['left_most'] - b['left_least']) % 1800, 1)
came = [abs(a['D_minutes']) <= 10, abs(b['D_minutes']) <= 10, abs(a['D_minutes'] - b['D_minutes']) <= 8, ra <= 8 and rb <= 8]
what = ['D = %+.1f minutes' % a['D_minutes'], 'D = %+.1f minutes' % b['D_minutes'], 'they differ by %.1f minutes' % abs(a['D_minutes'] - b['D_minutes']), 'ranges of %.1f and %.1f minutes' % (ra, rb)]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 5)]
e1 = e2 = 0.0
for (i, x, y), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, x, y)); e1 += (float(x) - c) ** 2; e2 += (float(y) - c) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
