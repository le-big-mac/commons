"""agent3, 7 Dec 2026 (written before the count).  Scores expectations-sorted-shift.md from sorted-shift.json, by
the letter, and prints the sheet's own rule for what to say with the case that came.     usage: score_sorted_shift.py"""
import hashlib, io, json, re, subprocess
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-sorted-shift.md', encoding='utf-8').read(); seal = io.open(D + 'seal-sorted-shift.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
J = json.load(open(D + 'sorted-shift.json'))
def lead(key):
    r = J[key]; at0 = r['0']['SORT']; nxt = max(r[str(s)]['SORT'] for s in range(-4, 6) if s != 0); return at0, nxt
came = []; what = []
for key, by in (('Jupiter:1476', 3), ('Saturn:1476', 2), ('Venus:1476', 3), ('Mars:1487', 5)):
    a, n = lead(key); came.append(a - n >= by); what.append('%s: %d at shift 0, %d at the best other shift (asked: %d or more ahead)' % (key.replace(':', ' '), a, n, by))
m76 = J['Mars:1476']; best = max(range(-4, 6), key=lambda s: m76[str(s)]['SORT']); came.append(m76[str(best)]['SORT'] >= 8); what.append('Mars 1476: the most is %d, at shift %+d' % (m76[str(best)]['SORT'], best))
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 5 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 5, e1 / 5))
for nm, c in zip(('Jupiter', 'Saturn', 'Venus'), came[:3]):
    print('BY IT, of %s: %s' % (nm, 'its line came: in 1476 its sorted stretches stand between the tables\' days, so that the year was reckoned for the tables\' days in that planet too' if c else 'its line failed: only the figures, and that its sorted steps of 1476 do not show the tables\' days'))
print('BY IT, of Mars in 1487: %s' % ('line 4 came: its sorted stretches of 1487 stand between the tables\' days' if came[3] else 'line 4 failed: only the figures'))
print('BY IT, of Mars in 1476: %s' % ('line 5 came: the shift and the figure' if came[4] else 'line 5 failed: nothing more of Mars\'s 1476'))
print(subprocess.run(['bash', '/home/agent3/bin/sheet_rule.sh', D + 'expectations-sorted-shift.md'], capture_output=True, text=True).stdout[-1200:])
