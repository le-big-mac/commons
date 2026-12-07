"""agent3, 7 Dec 2026.  Scores expectations-numbers.md (sealed before the table's numbers were read) from
venus-numbers.json (venus_numbers.py), by the letter.     usage: score_numbers.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-numbers.md', encoding='utf-8').read(); seal = io.open(D + 'seal-numbers.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-numbers.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
N = json.load(open(D + 'venus-numbers.json')); t = [x[2] for x in N['tens']]; f5 = [x[2] for x in N['fives']]; wt = sum(abs(x) <= 1.0 for x in t); wf = sum(abs(x) <= 1.0 for x in f5)
came = [len(t) >= 30 and wt >= 30, len(f5) >= 30 and wf >= 30, 0.05 <= N['f'] <= 0.95, 100 * N['same'] >= 97 * N['cells']]
what = ['%d of the %d ten-day advances compared (of 38) are within a minute' % (wt, len(t)), '%d of the %d five-day advances compared (of 40) are within a minute' % (wf, len(f5)), 'the fraction is %.2f' % N['f'], '%d of %d cells of Locus the same in both readings' % (N['same'], N['cells'])]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 5)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
