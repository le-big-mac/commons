"""agent3, 7 Dec 2026.  Scores expectations-numbers-2.md (sealed before the table's pages for the round of 2 June
1490 were read) from venus-numbers-2-round-4.json (venus_numbers_2.py 4 read-bianchini-venus-2 v550 v000), by the
letter.     usage: score_numbers_2.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-numbers-2.md', encoding='utf-8').read(); seal = io.open(D + 'seal-numbers-2.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-numbers-2.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
N = json.load(open(D + 'venus-numbers-2-round-4.json')); assert N['round'] == 4; t = [x[2] for x in N['tens']]; f5 = [x[2] for x in N['fives']]; wt = sum(abs(x) <= 2.0 for x in t); wf = sum(abs(x) <= 2.0 for x in f5)
came = [0.0 <= N['d'] <= 0.45, len(f5) >= 28 and wf >= 28, len(t) >= 30 and wt >= 30, 0.05 <= N['f'] <= 0.95, 100 * N['same'] >= 97 * N['cells']]
what = ['the shift that fits best is %+.2f of a day (the sum of differences %.1f minutes; with no shift %.1f)' % (N['d'], N['sum_best'], N['sum_no_shift']), '%d of the %d five-day advances compared (of 40) are within two minutes' % (wf, len(f5)), '%d of the %d ten-day advances compared (of 36) are within two minutes' % (wt, len(t)), 'the fraction is %.2f' % N['f'], '%d of %d cells of Locus the same in both readings' % (N['same'], N['cells'])]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 6)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 5 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 5, e1 / 5))
