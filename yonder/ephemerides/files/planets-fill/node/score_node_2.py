"""agent3, 8 Dec 2026 (written BEFORE the second readings).  Scores expectations-node-2.md from node-count-2.json, by the letter.
usage: score_node_2.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/node/'; sheet = io.open(D + 'expectations-node-2.md', encoding='utf-8').read(); seal = io.open(D + 'seal-node-2.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
t = json.load(open(D + 'node-count-2.json')); g = t['leap months']; c = t['common Januaries']; s = t['step from 1 to 2 January']; f = g['fours from 3 January on']; a = g['on a place ending in 1 or 6']; nl = len(s['a four, leap years']); nc = len(s['a four, common years'])
came = [f > 0 and a >= 0.75 * f, c['fours'] > 0 and c['on a place ending in 0 or 5'] >= 0.85 * c['fours'], nl >= 6, nc <= 1 and len(s['not read, common years']) == 0, g['ten-day gaps'] >= 3 and g['ten-day gaps'] - g['missing four at a place ending in 6'] <= 1, t['months in which every day stands'] >= 19]
what = ['%d of %d fours (%.0f in a hundred)' % (a, f, 100.0 * a / max(1, f)), '%d of %d fours (%.0f in a hundred)' % (c['on a place ending in 0 or 5'], c['fours'], 100.0 * c['on a place ending in 0 or 5'] / max(1, c['fours'])), 'a four in %d of the 8 leap Januaries (%s); not read: %s' % (nl, s['a four, leap years'], s['not read, leap years']),
        'a four in %d of the 8 common Januaries (%s); not read: %s' % (nc, s['a four, common years'], s['not read, common years']), '%d ten-day gaps, %d of them with the missing four at a place ending in 6' % (g['ten-day gaps'], g['missing four at a place ending in 6']), '%d of %d months' % (t['months in which every day stands'], t['months'])]
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5', '6']
e1 = e2 = 0.0
for (i, x, y), k, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if k else 'did not come', w, x, y)); e1 += (float(x) - k) ** 2; e2 += (float(y) - k) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
