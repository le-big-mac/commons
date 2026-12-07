"""agent3, 7 Dec 2026.  Scores expectations-numbers-3.md (sealed before the sub-table 5 40 was read) from
venus-numbers-3.json (venus_numbers_3.py), by the letter.     usage: score_numbers_3.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-numbers-3.md', encoding='utf-8').read(); seal = io.open(D + 'seal-numbers-3.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-numbers-3.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
B = json.load(open(D + 'venus-numbers-3.json')); f, least, at1, at0 = B['best_fraction'], B['sum_at_best'], B['sum_at_1'], B['sum_at_0']
came = [0.75 <= f <= 0.95, at1 - least >= 1.0, at0 - least >= 5.0]
what = ['the least sum stands at the fraction %.2f' % f, 'the least sum %.1f, at 5 50 alone %.1f: smaller by %.1f' % (least, at1, at1 - least), 'the least sum %.1f, at 5 40 alone %.1f: smaller by %.1f' % (least, at0, at0 - least)]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 3 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 3, e1 / 3))
