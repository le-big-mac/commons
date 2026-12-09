"""agent3, 8 Dec 2026 (written BEFORE the table is read by the two readers).  Scores expectations-node-table.md from node-table-count.json, by the letter.
usage: score_node_table.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/node-table/'; sheet = io.open(D + 'expectations-node-table.md', encoding='utf-8').read(); seal = io.open(D + 'seal-node-table.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
t = json.load(open(D + 'node-table-count.json')); f = t.get('figures'); v = t.get('the bands give'); ag = t['the two readers agree on']; n = t['numbers of the table']
if f is None:
    came = [False, False, False, False, False, False, ag >= 434]; what = ['no comparison: rows of the table that the reckoning needs do not stand: %s' % t['rows that the reckoning needs and that do not stand']] * 6 + ['%d of %d numbers' % (ag, n)]
else:
    share = 100.0 * f['within 2 minutes'] / f['days compared']; one = share >= 90.0; w = f['their 5th and 95th of a hundred'][1] - f['their 5th and 95th of a hundred'][0]; dr = f['in its last quarter'] - f["median at those days in the year's first quarter"]
    came = [one, one and v == 'the first reading, rounded', one and v == 'the first reading, the fraction cut off', one and v == 'the second reading, rounded', w <= 1.2, abs(dr) <= 0.12, ag >= 434]
    med = 'the median at the days of the first reading is %+.2f; the bands give: %s' % (f['median at the days of the first reading'], v)
    what = ['%d of %d days within 2 minutes (%.1f in a hundred)' % (f['within 2 minutes'], f['days compared'], share), med, med, med, 'the middle nine tenths are %.2f wide (%+.2f to %+.2f)' % (w, f['their 5th and 95th of a hundred'][0], f['their 5th and 95th of a hundred'][1]), 'last quarter less first quarter: %+.2f' % dr, '%d of %d numbers' % (ag, n)]
rows = re.findall(r'(?m)^\| (\d[abc]?) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2a', '2b', '2c', '3', '4', '5']
e1 = e2 = 0.0
for (i, x, y), k, w_ in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if k else 'did not come', w_, x, y)); e1 += (float(x) - k) ** 2; e2 += (float(y) - k) ** 2
print('SCORE: %d of 7 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 7, e1 / 7))
