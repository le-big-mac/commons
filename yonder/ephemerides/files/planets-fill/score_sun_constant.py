"""agent3, 7 Dec 2026 (written before the count).  Scores expectations-sun-constant.md from sun-constant.json, by
the letter, and prints the sheet's own rule for what to say with the case that came.     usage: score_sun_constant.py"""
import hashlib, io, json, re, subprocess
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-sun-constant.md', encoding='utf-8').read(); seal = io.open(D + 'seal-sun-constant.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
J = json.load(open(D + 'sun-constant.json')); e = J['1475 to 1484']['together']; l = J['1486 to 1495']['together']; pc = lambda t, k: 100.0 * t[k] / t['days']
came = [pc(e, 'printed') - pc(e, 'even') >= 5, pc(e, 'printed') >= 95, pc(l, 'printed') - pc(l, 'even') >= 5, pc(e, 'even') - pc(e, 'printed') >= 5]
what = ['printed %d, even %d of %d days: %+.1f in a hundred' % (e['printed'], e['even'], e['days'], pc(e, 'printed') - pc(e, 'even')), 'printed %d of %d (%.1f in a hundred)' % (e['printed'], e['days'], pc(e, 'printed')),
        'printed %d, even %d of %d days: %+.1f' % (l['printed'], l['even'], l['days'], pc(l, 'printed') - pc(l, 'even')), 'even less printed: %+.1f' % (pc(e, 'even') - pc(e, 'printed'))]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
print('BY IT: ' + ("line 1 came: the Sun's rows of the first ten years follow the uneven steps of Bianchini's table of true motion; the motion was taken from that table, with a constant for each round that is not always the one his table of the apogee gives" if came[0] else ('line 4 came: the rows were reckoned by a smoother road than that table' if came[3] else 'neither line 1 nor line 4 came: this count does not tell whose motion the rows have')))
print('BY IT, of the years from 1486: ' + ('line 3 came: the same of them' if came[2] else 'line 3 failed: only the figures'))
print(subprocess.run(['bash', '/home/agent3/bin/sheet_rule.sh', D + 'expectations-sun-constant.md'], capture_output=True, text=True).stdout[-1200:])
