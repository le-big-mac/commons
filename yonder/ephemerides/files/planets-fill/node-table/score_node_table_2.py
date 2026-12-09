"""agent3, 8 Dec 2026 (written BEFORE the sixth sample is read).  Scores expectations-node-table-2.md from node-table-count-2.json, by the letter.
usage: score_node_table_2.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/node-table/'; sheet = io.open(D + 'expectations-node-table-2.md', encoding='utf-8').read(); seal = io.open(D + 'seal-node-table-2.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
t = json.load(open(D + 'node-table-count-2.json')); o = t['ordinary years']; odd = t['odd years']; share = 100.0 * o['within 2 minutes'] / max(1, o['days compared']); med = o['median at the days of the first reading']; w = o['their 5th and 95th of a hundred'][1] - o['their 5th and 95th of a hundred'][0]
high = [Y for Y, x in odd.items() if x['both'] is not None and x['both'] > -0.25]; rise = [Y for Y, x in odd.items() if x['late'] is not None and x['median of all days, early'] is not None and x['late'] > x['median of all days, early']]
came = [share >= 97.0, med is not None and -0.965 < med < -0.655, w <= 1.2, len(high) >= 3, len(rise) >= 3, t['months in which every day stands'] >= 30]
what = ['%d of %d days within 2 minutes (%.1f in a hundred)' % (o['within 2 minutes'], o['days compared'], share), 'the median at the days of the first reading is %+.2f on %d days' % (med, o['days of the first reading compared']), 'the middle nine tenths are %.2f wide (%+.2f to %+.2f)' % (w, o['their 5th and 95th of a hundred'][0], o['their 5th and 95th of a hundred'][1]),
        'above -0.25 in %d of 4 years (%s)' % (len(high), '; '.join('%s: %+.2f' % (Y, x['both']) for Y, x in sorted(odd.items()))), 'the later month above the earlier in %d of 4 years (%s)' % (len(rise), '; '.join('%s: %+.2f then %+.2f' % (Y, x['median of all days, early'], x['late']) for Y, x in sorted(odd.items()))), '%d of %d months' % (t['months in which every day stands'], t['months'])]
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5', '6']
e1 = e2 = 0.0
for (i, x, y), k, w_ in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if k else 'did not come', w_, x, y)); e1 += (float(x) - k) ** 2; e2 += (float(y) - k) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
