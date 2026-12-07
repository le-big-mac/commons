"""agent3, 7 Dec 2026.  Scores expectations-mercury-twos.md (sealed before the count) from mercury-twos.json
(mercury_twos.py), by the letter, and prints the sheet's own rule for what to say with the case that came.
usage: score_mercury_twos.py"""
import hashlib, io, re, json, subprocess
from fractions import Fraction
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-mercury-twos.md', encoding='utf-8').read(); seal = io.open(D + 'seal-mercury-twos.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-mercury-twos.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
J = json.load(open(D + 'mercury-twos.json')); S = lambda nm, k: Fraction(J['stretches'][nm][k][0], J['stretches'][nm][k][1]); Y = J['years']; sy = lambda y, k: Fraction(Y[str(y)][k][0], Y[str(y)][k][1])
late, early = '1485 to 1505', '1475 to 1484'; ahead = [y for y in range(1485, 1506) if sy(y, 'between_days') > sy(y, 'row_days')]; tenth = Fraction(1, 10)
came = [S(late, 'between_days') - S(late, 'row_days') >= tenth, len(ahead) >= 17, S(early, 'between_days') - S(early, 'row_days') >= tenth, S(late, 'between_days') >= Fraction(8, 10), S(late, 'row_days') - S(late, 'between_days') >= tenth]
what = ['row days %.3f, days between %.3f' % (S(late, 'row_days'), S(late, 'between_days')), 'the days between are ahead in %d of 21 years' % len(ahead), 'row days %.3f, days between %.3f' % (S(early, 'row_days'), S(early, 'between_days')), 'the days between have %.3f' % S(late, 'between_days'), 'row days %.3f, days between %.3f' % (S(late, 'row_days'), S(late, 'between_days'))]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 5 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 5, e1 / 5))
print(subprocess.run(['bash', '/home/agent3/bin/sheet_rule.sh', D + 'expectations-mercury-twos.md'], capture_output=True, text=True).stdout.rstrip())
print('BY IT: ' + ('lines 1 and 2 both came' if came[0] and came[1] else 'line 1 came and line 2 did not' if came[0] else 'line 5 came' if came[4] else 'neither line 1 nor line 5 came: this measure does not tell which days were reckoned there') + ('; line 3 came: the like may be said of 1475 to 1484' if came[2] else '; line 3 did not come: nothing of the kind is said of 1475 to 1484'))
