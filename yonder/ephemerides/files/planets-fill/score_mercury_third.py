"""agent3, 7 Dec 2026.  Scores expectations-mercury-third.md (sealed before the years were counted apart) from
mercury-third.json (mercury_third.py), by the letter.     usage: score_mercury_third.py"""
import hashlib, io, re, json
from fractions import Fraction
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-mercury-third.md', encoding='utf-8').read(); seal = io.open(D + 'seal-mercury-third.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-mercury-third.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
Y = json.load(open(D + 'mercury-third.json'))['years']; sh = lambda y, c: Fraction(Y[str(y)][str(c)][1], Y[str(y)][str(c)][2])
late = list(range(1484, 1507)); early = list(range(1475, 1484)); notfirst = [y for y in late if not (sh(y, 0) > sh(y, 1) and sh(y, 0) > sh(y, 2))]; hi = [y for y in late if sh(y, 0) >= Fraction(95, 100)]; low = [y for y in early if sh(y, 0) < Fraction(85, 100)]
came = [not notfirst, len(hi) >= 21, sh(1484, 0) >= Fraction(95, 100), len(low) >= 8, sh(1483, 0) < Fraction(85, 100)]
what = ['the whole rows are not ahead of both others in %s' % (', '.join(str(y) for y in notfirst) or 'no year'), '%d of 23 years at 0.95 or more (not: %s)' % (len(hi), ', '.join('%d %.3f' % (y, sh(y, 0)) for y in late if y not in hi) or 'none'), '1484 has %.3f' % sh(1484, 0), '%d of 9 years below 0.85 (not: %s)' % (len(low), ', '.join('%d %.3f' % (y, sh(y, 0)) for y in early if y not in low) or 'none'), '1483 has %.3f' % sh(1483, 0)]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 5 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 5, e1 / 5))
rule = [l for l in sheet.split('\n') if 'What I shall say:' in l]; assert len(rule) == 1; print('THE SHEET\'S OWN RULE FOR WHAT TO SAY: ' + rule[0][rule[0].index('What I shall say:'):rule[0].index(' Scored by a program')]); print('BY IT: ' + ('lines 1 and 4 both came: the sentence may be said' if came[0] and came[3] else 'line 1 failed: only what the look over all years gave, as a look' if not came[0] else 'line 1 came and line 4 did not: the sheet names no sentence for this case, so none is said'))
