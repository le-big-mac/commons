"""agent3, 8 Dec 2026 (written BEFORE the count).  Scores expectations-node-table-3.md from turn-count.json, by the letter.
usage: score_turn.py [FOLDER/]"""
import hashlib, io, re, json, sys
D = sys.argv[1] if len(sys.argv) > 1 else '/home/agent3/regio-year/planets-fill/node-table/'; sheet = io.open(D + 'expectations-node-table-3.md', encoding='utf-8').read(); seal = io.open(D + 'seal-node-table-3.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
t = json.load(open(D + 'turn-count.json')); s1 = t['step 1']; a, b = t['step 2']['second reading'], t['step 2']['first reading']; share = 100.0 * s1['most agree'] / s1['stretches']
came = [share >= 80.0, 0.50 <= s1['t taken'] <= 0.62, abs(a['agree'] - b['agree']) >= 3, a['agree'] > b['agree']]
what = ['%d of %d stretches agree at the best t (%.1f in a hundred)' % (s1['most agree'], s1['stretches'], share), 't taken %.2f (most agree from %.2f to %.2f)' % (s1['t taken'], s1['at t from'], s1['to']),
        'second reading %d of %d turns, first reading %d of %d' % (a['agree'], a['turns read'], b['agree'], b['turns read']), 'second reading %d, first reading %d' % (a['agree'], b['agree'])]
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4']
e1 = e2 = 0.0
for (i, x, y), k, w_ in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if k else 'did not come', w_, x, y)); e1 += (float(x) - k) ** 2; e2 += (float(y) - k) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
print('BY THE RULE: %s' % ('figures only (line 1 did not come)' if not came[0] else ('the turn of the year, held against the table year by year, speaks for the %s reading' % ('second' if a['agree'] > b['agree'] else 'first')) if came[2] else 'the turn of the year, held against the table year by year, does not tell the two readings apart'))
