"""agent3, 8 Dec 2026 (written BEFORE the fifth readings).  Scores expectations-node-5.md from node-count-5.json, by the letter.
usage: score_node_5.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/node/'; sheet = io.open(D + 'expectations-node-5.md', encoding='utf-8').read(); seal = io.open(D + 'seal-node-5.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
t = json.load(open(D + 'node-count-5.json')); a = t['all boundaries']; n = t['boundaries whose December is of the fifth sample']; c1, c2 = a['C1'], a['C2']; assert a['boundaries'] == 31 and n['boundaries'] == 28 and t['months of the fifth sample'] == 41
came = [c1 >= 2 and c2 == 0, c2 >= 2 and c1 == 0, c1 + c2 >= 1, n['a four on 27 December'] >= 25, t['months of the fifth sample in which every day stands'] >= 38]
what = ['C1 %d, C2 %d (classes %s)' % (c1, c2, a['by class']), 'C1 %d, C2 %d' % (c1, c2), 'C1 and C2 together %d' % (c1 + c2), 'a four on 27 December in %d of the %d Decembers of the fifth sample (%d of them read)' % (n['a four on 27 December'], n['boundaries'], n['read']), '%d of %d months' % (t['months of the fifth sample in which every day stands'], t['months of the fifth sample'])]
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5']
e1 = e2 = 0.0
for (i, x, y), k, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if k else 'did not come', w, x, y)); e1 += (float(x) - k) ** 2; e2 += (float(y) - k) ** 2
print('SCORE: %d of 5 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 5, e1 / 5))
