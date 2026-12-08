"""agent3, 8 Dec 2026 (written BEFORE the readings).  Scores expectations-node.md from node-count.json, by the letter.
usage: score_node.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/node/'; sheet = io.open(D + 'expectations-node.md', encoding='utf-8').read(); seal = io.open(D + 'seal-node.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
t = json.load(open(D + 'node-count.json')); f = t['fours']; g = t['fours on a day whose place ends in 0 or 5']; gaps = t['the missing four of a ten-day gap, by the last figure of its place']; n10 = sum(gaps.values()); off = n10 - gaps.get('5', 0)
lp = t["in the leap years' months after February"]; six = t["gaps of six days outside a leap year's February"]
came = [f > 0 and g >= 0.9 * f, t['months in which every four is on such a day'] >= 28, n10 >= 5 and off <= 1, lp['fours'] > 0 and lp['fours on a day whose place ends in 0 or 5'] >= 0.9 * lp['fours'], t['cells on which the two readers agree'] >= 0.95 * t['cells'], six < 5, t['steps neither 3 nor 4'] <= 10]
what = ['%d of %d fours (%.0f in a hundred)' % (g, f, 100.0 * g / max(1, f)), '%d of %d months' % (t['months in which every four is on such a day'], t['months with a four']), '%d ten-day gaps, %d of them with the missing four not at a place ending in 5 (%s)' % (n10, off, gaps),
        '%d of %d fours' % (lp['fours on a day whose place ends in 0 or 5'], lp['fours']), '%d of %d cells (%.1f in a hundred)' % (t['cells on which the two readers agree'], t['cells'], 100.0 * t['cells on which the two readers agree'] / t['cells']), '%d gaps of six' % six, '%d such steps of %d read' % (t['steps neither 3 nor 4'], t['steps read'])]
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5', '6', '7']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 7 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 7, e1 / 7))
