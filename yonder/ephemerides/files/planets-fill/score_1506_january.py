"""agent3, 7 Dec 2026 (night; written before the count ran).  Scores expectations-1506-january.md from
sun-1506-january.json, by the letter.     usage: score_1506_january.py"""
import hashlib, io, json, re
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-1506-january.md', encoding='utf-8').read(); seal = io.open(D + 'seal-1506-january.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
A = json.load(open(D + 'sun-1506-january.json'))['the almanac']; r5 = A['5']; r4 = A['4']; assert r5['stretches'] == 12 and r4['stretches'] == 11 and [d for d, _ in r5['by stretch']][5] == '20.2' and [d for d, _ in r5['by stretch']][-1] == '21.4'
late = [x for d, x in r5['by stretch'][5:]]; assert len(late) == 7
came = [r5['whole'] >= 8, r5['whole'] >= 7, sum(1 for x in late if x == 9) >= 5, r5['days right'] >= 96]
what = ['%d of 12 whole (%s)' % (r5['whole'], ' '.join('%s:%d' % (d, x) for d, x in r5['by stretch'])), '%d of 12 whole; the usual days %d of %d' % (r5['whole'], r4['whole'], r4['stretches']), '%d of the 7 that begin from 20 February are whole' % sum(1 for x in late if x == 9), '%d of 108 days' % r5['days right']]
rws = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rws] == ['1', '2', '3', '4']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rws, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
print('THE RULE\'S CASE: %s' % ('lines 1 and 2 both came' if came[0] and came[1] else 'line 2 came and line 1 did not' if came[1] else 'line 2 did not come: nothing is said; the fold\'s sentence stands'))
