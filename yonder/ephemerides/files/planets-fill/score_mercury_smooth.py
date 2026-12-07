"""agent3, 7 Dec 2026.  Scores expectations-mercury-smooth.md (sealed before the count) from mercury-smooth.json
(mercury_smooth.py), by the letter.     usage: score_mercury_smooth.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-mercury-smooth.md', encoding='utf-8').read(); seal = io.open(D + 'seal-mercury-smooth.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-mercury-smooth.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
J = json.load(open(D + 'mercury-smooth.json')); M = lambda key, per, cl='all': J[key][per][cl]['share_0_or_1']
t84, t75, m84 = M('threes', '1484 to 1506'), M('threes', '1475 to 1483'), M('twos', '1484 to 1506'); on, off = M('threes', '1484 to 1506', 'row_days'), M('threes', '1484 to 1506', 'other_days')
came = [t84 >= 0.50, t84 <= 0.30, t84 >= 0.50 and on - off >= 0.05, abs(t75 - t84) < 0.08, m84 >= 0.50, (t84 > 0.44) == (m84 > 0.44) and t84 != 0.44 and m84 != 0.44]
what = ['by threes, 1484 to 1506, M is %.3f' % t84, 'M is %.3f' % t84, 'row days %.3f, other days %.3f' % (on, off), '1475 to 1483 has %.3f, 1484 to 1506 has %.3f' % (t75, t84), 'by twos, 1484 to 1506, M is %.3f' % m84, 'by threes %.3f, by twos %.3f' % (t84, m84)]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5', '6']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
