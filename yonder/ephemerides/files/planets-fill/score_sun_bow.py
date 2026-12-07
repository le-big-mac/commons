"""agent3, 7 Dec 2026 (written before the count).  Scores expectations-sun-bow.md from sun-bow.json, by the letter
(the slopes as the count's file has them, to two places), and prints what the sheet's own rule gives for the case
that came.     usage: score_sun_bow.py"""
import hashlib, io, json, re
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-sun-bow.md', encoding='utf-8').read(); seal = io.open(D + 'seal-sun-bow.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
J = json.load(open(D + 'sun-bow.json')); A = lambda t: J[t]['almanac']; s76, s85a, s85b, s77, s80 = (A(t)['slope'] for t in ('1476a', '1485a', '1485b', '1477a', '1480a')); up, dn = A('1476a')['days above the line'], A('1476a')['days below the line']
came = [s76 >= 0.4, up >= 1.5 * dn, s76 - max(s77, s80) >= 0.3, s85b >= 0.4, s85a >= 0.4, s77 < 0.4 and s80 < 0.4]
what = ['January to June 1476: slope %.2f (standard error %.2f); far days left out %d' % (s76, A('1476a')['standard error'], A('1476a')['far days left out']), '%d days above the line, %d below' % (up, dn), '%.2f against %.2f and %.2f: greater by %.2f' % (s76, s77, s80, s76 - max(s77, s80)),
        'June to December 1485: slope %.2f (standard error %.2f); far days left out %d' % (s85b, A('1485b')['standard error'], A('1485b')['far days left out']), 'January to June 1485: slope %.2f (standard error %.2f); far days left out %d' % (s85a, A('1485a')['standard error'], A('1485a')['far days left out']), 'January to June 1477: %.2f; 1480: %.2f' % (s77, s80)]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5', '6']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
if not came[5]: print('BY IT: line 6 failed: the measure is not what I took it for, and nothing of 1476 from it')
else:
    print('BY IT: ' + ('lines 1 and 2 both came: in 1476 the days between the Sun\'s rows follow the Sun\'s own curve between them, in both halves of the year, where the neighbouring years lie on straight lines; this count does not tell whether those days were each reckoned for themselves or filled along a curve' if came[0] and came[1] else 'line 1 came and line 2 did not: only the figures' if came[0] else 'line 1 did not come: the reading of June to December 1476 does not carry to the first half of the year; only the figures'))
    print('BY IT, of 1485: ' + ('lines 4 and 5 both came: 1485 reads as 1476 does by this measure, which rows on other days would give as well' if came[3] and came[4] else 'only the figures'))
