"""agent3, 7 Dec 2026 (written before the count).  Scores expectations-sun-bianchini.md from sun-bianchini.json, by
the letter, and prints the sheet's own rule for what to say with the case that came.     usage: score_sun_bianchini.py"""
import hashlib, io, json, re, subprocess
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-sun-bianchini.md', encoding='utf-8').read(); seal = io.open(D + 'seal-sun-bianchini.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
J = json.load(open(D + 'sun-bianchini.json')); pc = lambda c, k='to the minute': 100.0 * c[k] / c['days']
c1 = J['line 1 and 2: fifth days, 1477 to 1481']; c4 = J['line 3: all days, the table as printed']; c3 = J['line 3: all days, the table made even']; c5 = J['line 5: fifth days, 1475']; c6 = J['line 6: fifth days, 1476']; c7 = J['line 7: days ending in 4, 1486 to 1490']; c8 = J['line 8: all days, hours from midnight']
came = [pc(c1) >= 80, pc(c1, 'within one minute') >= 97, pc(c4) - pc(c3) >= 5, pc(c4) >= 75, pc(c5) >= 80, pc(c6) >= 80, pc(c7) >= 80, pc(c4) - pc(c8) >= 20]
what = ['%d of %d fifth days to the minute (%.1f in a hundred)' % (c1['to the minute'], c1['days'], pc(c1)), '%d of %d within one minute (%.1f)' % (c1['within one minute'], c1['days'], pc(c1, 'within one minute')),
        'the table as printed %.1f, the table made even %.1f: %+.1f' % (pc(c4), pc(c3), pc(c4) - pc(c3)), '%d of %d days to the minute (%.1f)' % (c4['to the minute'], c4['days'], pc(c4)),
        '%d of %d (%.1f)' % (c5['to the minute'], c5['days'], pc(c5)), '%d of %d (%.1f)' % (c6['to the minute'], c6['days'], pc(c6)), '%d of %d (%.1f)' % (c7['to the minute'], c7['days'], pc(c7)), 'from noon %.1f, from midnight %.1f: %+.1f' % (pc(c4), pc(c8), pc(c4) - pc(c8))]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 9)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 8 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 8, e1 / 8))
if came[0] and came[1]:
    print('BY IT: lines 1 and 2 both came: on its fifth days the Sun of 1477 to 1481 is Bianchini\'s table to the minute')
    print('BY IT: ' + ('line 3 came as well: it follows the table\'s own unevenness, and so was reckoned from that table and not from the Alfonsine circle by another road' if came[2] else 'line 3 failed: the numbers agree with the table as they would with any Alfonsine reckoning; what points to the table is the days on which the rows stand'))
else: print('BY IT: line 1 or line 2 failed: only the figures')
for i, nm in ((4, '1475'), (5, '1476'), (6, 'the years from 1486')): print('BY IT, of %s: %s' % (nm, 'its line came: it agrees with the table likewise' if came[i] else 'its line failed: only the figures'))
print(subprocess.run(['bash', '/home/agent3/bin/sheet_rule.sh', D + 'expectations-sun-bianchini.md'], capture_output=True, text=True).stdout[-1500:])
