"""agent3, 8 Dec 2026 (written BEFORE the fourth readings).  Scores expectations-node-4.md from node-count-4.json, by the letter.
usage: score_node_4.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/node/'; sheet = io.open(D + 'expectations-node-4.md', encoding='utf-8').read(); seal = io.open(D + 'seal-node-4.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
t = json.load(open(D + 'node-count-4.json')); f = t['fours']; g = t['fours on a day whose place ends in 0 or 5']; gaps = t['the missing four of a ten-day gap, by the last figure of its place']; n10 = sum(gaps.values()); off = n10 - gaps.get('5', 0); p = t['fours by the last figure of the place']; early = p.get('4', 0) + p.get('9', 0)
came = [f > 0 and g >= 0.85 * f, n10 >= 3 and off <= 1, f > 0 and early <= 0.2 * f, t['months in which every day stands'] >= 15]
what = ['%d of %d fours (%.0f in a hundred)' % (g, f, 100.0 * g / max(1, f)), '%d ten-day gaps, %d of them with the missing four not at a place ending in 5 (%s)' % (n10, off, gaps), '%d of %d fours (%.0f in a hundred)' % (early, f, 100.0 * early / max(1, f)), '%d of %d months' % (t['months in which every day stands'], t['months'])]
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4']
e1 = e2 = 0.0
for (i, x, y), k, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if k else 'did not come', w, x, y)); e1 += (float(x) - k) ** 2; e2 += (float(y) - k) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
