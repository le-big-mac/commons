"""agent3, 7 Dec 2026.  Scores expectations-rounding.md (sealed before the count) from rounding-fives.json
(rounding_fives.py), by the letter, and prints the sheet's own rule for what to say with the case that came.
usage: score_rounding.py"""
import hashlib, io, re, json, subprocess
from fractions import Fraction
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-rounding.md', encoding='utf-8').read(); seal = io.open(D + 'seal-rounding.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-rounding.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
J = json.load(open(D + 'rounding-fives.json')); half = lambda nm, g: Fraction(J[nm][g][1], J[nm][g][0]); E, L = '1475 and 1477 to 1484', '1476 and 1485 to 1506'; V, M = 'Venus, five-day rows', 'Mercury, three-day rows'
came = [half(V, E) >= Fraction(35, 100), half(V, L) <= Fraction(15, 100), half(M, L) <= Fraction(2, 10), half(M, E) >= Fraction(5, 10)]
what = ['%d of %d = %.3f' % (J[V][E][1], J[V][E][0], half(V, E)), '%d of %d = %.3f' % (J[V][L][1], J[V][L][0], half(V, L)), '%d of %d = %.3f' % (J[M][L][1], J[M][L][0], half(M, L)), '%d of %d = %.3f' % (J[M][E][1], J[M][E][0], half(M, E))]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
print(subprocess.run(['bash', '/home/agent3/bin/sheet_rule.sh', D + 'expectations-rounding.md'], capture_output=True, text=True).stdout.rstrip())
print('BY IT, of Venus: ' + ('lines 1 and 2 both came: the two ways of rounding show in Venus\'s five-day rows too, in the same years' if came[0] and came[1] else 'one of lines 1 and 2 failed: only the figures; the five-day rows do not bear the ten-day rows out'))
print('BY IT, of Mercury: ' + ('lines 3 and 4 both came: the same two ways in the same years' if came[2] and came[3] else 'line 3 came and line 4 did not: its evenly filled rows are cut at an end in both groups of years; by this measure its change of 1485 does not show, and it is of the middle step only' if came[2] else 'line 3 failed: the sheet names no sentence for this case'))
