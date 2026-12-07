"""agent3, 7 Dec 2026.  The successor of score_fine_rows.py (written before the count), which stopped at its own
check: in the count's file the key "rows" holds the list of the rows' days for the almanac, not their number, and
the scorer added two lists.  One expression is changed (the number of rows is the length of that list); the five
tests and the rule are as they were written before the count.  Scores expectations-fine-rows.md from fine-rows.json, by the
letter, and prints what the sheet's own rule gives for the case that came.     usage: score_fine_rows_2.py"""
import hashlib, io, json, re
D = '/home/agent3/regio-year/planets-fill/fine-rows/'; sheet = io.open(D + 'expectations-fine-rows.md', encoding='utf-8').read(); seal = io.open(D + 'seal-fine-rows.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
J = json.load(open(D + 'fine-rows.json')); a, b, c7, c8 = J['1476a'], J['1476b'], J['1477b'], J['1480b']; tot = lambda k: a[k] + b[k]
out_, frac, edge, rows, places = tot('left out'), tot('rows that must have a fraction'), tot('of them at the edge'), len(a['rows']) + len(b['rows']), tot('places'); he, hp = tot('held with one constant, even'), tot('held with one constant, printed'); best = max(he, hp); assert (rows, places) == (37, 352), (rows, places)
came = [out_ <= 16, best >= 28, frac >= 15, frac > 0 and 4 * edge <= frac, all(x['left out'] <= 3 and x['rows that must have a fraction'] <= 3 for x in (c7, c8))]
what = ['%d of %d printed places left out' % (out_, places), 'the table made even holds %d rows of %d, as printed %d (each row allowed its whole minute: %d and %d)' % (he, rows, hp, tot('held, each row its whole minute, even'), tot('held, each row its whole minute, printed')),
        '%d rows of %d must have had a fraction' % (frac, rows), '%d of those %d lie at the edge' % (edge, frac), 'June to December 1477: %d left out, %d rows with a fraction; 1480: %d and %d' % (c7['left out'], c7['rows that must have a fraction'], c8['left out'], c8['rows that must have a fraction'])]
rws = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rws] == ['1', '2', '3', '4', '5']
e1 = e2 = 0.0
for (i, p, q), c, w in zip(rws, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, p, q)); e1 += (float(p) - c) ** 2; e2 += (float(q) - c) ** 2
print('SCORE: %d of 5 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 5, e1 / 5))
if not came[4]: print('BY IT: line 5 failed: the count is not what I took it for, and nothing of 1476 from it')
elif came[0] and came[1]: print('BY IT: lines 1 and 2 both came: with %d places left out the days of 1476 are straight lines between rows kept more finely than the printed minute, and the fine rows are those of Bianchini\'s table (%s) with one constant for each half-year, which of the nine made-up makings only that one gives' % (out_, 'made even' if he >= hp else 'as printed'))
else: print('BY IT: line 2 did not come: only the figures, and that the fractions of the rows, if they had any, are not Bianchini\'s table with one constant' if not came[1] else 'BY IT: line 1 did not come: only the figures')
