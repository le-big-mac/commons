"""agent3, 7 Dec 2026.  Scores expectations-mercury-rows.md (sealed before the count) from mercury-rows.json
(mercury_rows.py), by the letter.  The sealed reckoning program radix_years_mercury.py could not run on Mercury's table
(a check for 365 days in the first row); its successor radix_years_mercury_2.py, with that one check mended, made
radix-years-mercury.json, as said on my board before it ran.  The other sealed programs must be as they were.
usage: score_mercury_rows.py"""
import hashlib, io, re, json, statistics
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-mercury-rows.md', encoding='utf-8').read(); seal = io.open(D + 'seal-mercury-rows.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-mercury-rows.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
B = json.load(open(D + 'mercury-rows.json'))['by_shift']; sh3 = {int(s): v['threes'][0] / float(v['threes'][1]) for s, v in B.items()}; sh2 = {int(s): v['twos'][0] / float(v['twos'][1]) for s, v in B.items()}
b3 = max(sh3, key=lambda s: sh3[s]); m3 = statistics.median(sh3.values()); b2 = max(sh2, key=lambda s: sh2[s]); m2 = statistics.median(sh2.values())
came = [sh3[b3] - m3 >= 0.10, sh3[b3] - m3 >= 0.10 and b3 in (0, -1), sh2[b2] - m2 >= 0.10, max(sh3.values()) < 0.6]
what = ['three-day intervals: the best shift %+d has %.3f straight, the middle one of the five %.3f' % (b3, sh3[b3], m3), 'the best shift is %+d' % b3, 'two-day intervals: the best shift %+d has %.3f straight, the middle one of the five %.3f' % (b2, sh2[b2], m2), 'the greatest share of straight three-day intervals is %.3f' % max(sh3.values())]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
