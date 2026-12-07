"""agent3, 7 Dec 2026 (written before the count).  Scores expectations-sun-1476.md from sun-1476.json, by the
letter, and prints the sheet's own rule for what to say with the case that came.     usage: score_sun_1476.py"""
import hashlib, io, json, re, subprocess
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-sun-1476.md', encoding='utf-8').read(); seal = io.open(D + 'seal-sun-1476.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
J = json.load(open(D + 'sun-1476.json')); M = lambda y: 100.0 * J[str(y)]['M'][0] / J[str(y)]['M'][1]; T = lambda y: float(J[str(y)]['T'][0]) / J[str(y)]['T'][1]; O = [1475] + list(range(1477, 1486))
came = [M(1476) - max(M(y) for y in O) >= 8, M(1476) >= 70, all(T(1476) < T(y) for y in O)]
what = ['M of 1476 is %.1f; the greatest of the other ten years %.1f (%d)' % (M(1476), max(M(y) for y in O), max(O, key=M)), 'M of 1476 is %.1f' % M(1476), 'T of 1476 is %d of %d (%.2f); the least of the other ten years %.2f (%d)' % (J['1476']['T'][0], J['1476']['T'][1], T(1476), min(T(y) for y in O), min(O, key=T))]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 3 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 3, e1 / 3))
print('BY IT: %s' % ("line 1 came: the Sun's column of 1476 is smoother than its neighbours' too, so that the year's other make is of the Sun as well as of Saturn, Jupiter and Venus" if came[0] else "line 1 failed: only the figures, and that the Sun's 1476 does not share it"))
print(subprocess.run(['bash', '/home/agent3/bin/sheet_rule.sh', D + 'expectations-sun-1476.md'], capture_output=True, text=True).stdout[-900:])
