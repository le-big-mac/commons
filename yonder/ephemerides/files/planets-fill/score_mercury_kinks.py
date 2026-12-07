"""agent3, 7 Dec 2026.  Scores expectations-mercury-kinks.md (sealed before either count of Mercury) from
mercury-kinks.json (mercury_kinks.py), by the letter.     usage: score_mercury_kinks.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-mercury-kinks.md', encoding='utf-8').read(); seal = io.open(D + 'seal-mercury-kinks.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-mercury-kinks.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
B = {int(s): v['ratio_of_means'] for s, v in json.load(open(D + 'mercury-kinks.json'))['by_shift'].items()}; best = max(B, key=lambda s: B[s])
came = [B[best] >= 1.3, B[best] >= 1.3 and best in (0, -1), all(0.85 <= v <= 1.15 for v in B.values())]
what = ['the greatest ratio is %.3f, at shift %+d' % (B[best], best), 'the best shift is %+d' % best, 'the ratios run from %.3f to %.3f' % (min(B.values()), max(B.values()))]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 3 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 3, e1 / 3))
