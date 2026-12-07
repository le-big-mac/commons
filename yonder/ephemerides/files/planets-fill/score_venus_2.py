"""agent3, 7 Dec 2026.  Scores expectations-venus-2.md (sealed before the reading) from the counts of 1492 and 1495
(count-1492.json, count-1495.json, by count_planets.py) and the runs (venus-runs-two-b.json, by venus_runs_years.py),
by the letter: a tie for the most, or for the longest, fails its line.     usage: score_venus_2.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-venus-2.md', encoding='utf-8').read(); seal = io.open(D + 'seal-venus-2.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-venus-2.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
C = {y: json.load(open(D + 'count-%d.json' % y)) for y in (1492, 1495)}; R = json.load(open(D + 'venus-runs-two-b.json'))


def most(y, planet):
    bo = [a for a, b in C[y]['planets'][planet]['by_day_count']['10']['by_offset']]; top = max(bo); return bo.index(top), bo.count(top) > 1, bo


def longest(y):
    runs = R[str(y)]['longest_runs']; n = runs[0][3]; tie = len(runs) > 1 and runs[1][3] == n and runs[1][0] != runs[0][0]; return runs[0][0], n, tie, runs


v92, t92, b92 = most(1492, 'Venus'); v95, t95, b95 = most(1495, 'Venus'); l92, n92, lt92, r92 = longest(1492); l95, n95, lt95, r95 = longest(1495); m92, mt92, mb92 = most(1492, 'Mars'); m95, mt95, mb95 = most(1495, 'Mars')
unread = sum(len(C[y]['unread'][p]) for y in C for p in ('Mars', 'Venus', 'Mercury')); cells = 3 * (366 + 365)
c1 = v92 == 7 and not t92; c2 = v95 == 5 and not t95; came = [c1, c2, c1 and c2, l92 == 7 and not lt92, l95 == 5 and not lt95, m92 == 3 and not mt92 and m95 == 3 and not mt95, unread * 50 < cells]
say = lambda y, runs: '%d: %s' % (y, '; '.join('place %d from %s to %s (%d stretches)' % tuple(x) for x in runs))
what = ['1492, Venus, straight stretches by place 0 to 9: %s' % ' '.join(map(str, b92)), '1495, Venus, straight stretches by place 0 to 9: %s' % ' '.join(map(str, b95)), 'the two places with the most: %d and %d' % (v92, v95), say(1492, r92), say(1495, r95),
        'Mars, straight stretches by place: 1492: %s; 1495: %s' % (' '.join(map(str, mb92)), ' '.join(map(str, mb95))), '%d of %d cells open or not a number' % (unread, cells)]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 8)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 7 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 7, e1 / 7))
