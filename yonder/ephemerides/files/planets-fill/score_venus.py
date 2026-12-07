"""agent3, 7 Dec 2026.  Scores expectations-venus.md (sealed before the reading) from venus-runs-two.json
(venus_runs_years.py for 1491 and 1494) and the counts (count-1491.json, count-1494.json), by the letter: the
longest run of straight ten-day stretches at any one place; if two places tie for the longest, the line fails.
usage: score_venus.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-venus.md', encoding='utf-8').read(); seal = io.open(D + 'seal-venus.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
h, f = io.open(D + 'seal-venus.hashes', encoding='utf-8').read().split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
R = json.load(open(D + 'venus-runs-two.json')); C = {y: json.load(open(D + 'count-%d.json' % y)) for y in (1491, 1494)}


def longest(y):
    runs = R[str(y)]['longest_runs']; n = runs[0][3]; tie = len(runs) > 1 and runs[1][3] == n and runs[1][0] != runs[0][0]
    return runs[0][0], n, tie, runs


p91, n91, t91, r91 = longest(1491); p94, n94, t94, r94 = longest(1494)
unread = sum(len(C[y]['unread'][p]) for y in C for p in ('Mars', 'Venus', 'Mercury')); cells = 3 * 365 * 2
c1 = (p91 in (3, 4)) and not t91; c2 = (p94 in (1, 2)) and not t94; came = [c1, c2, c1 and c2, n91 >= 8, n94 >= 8, unread * 50 < cells]
say = lambda y, runs: '%d: %s' % (y, '; '.join('place %d from %s to %s (%d stretches)' % tuple(x) for x in runs))
what = [say(1491, r91), say(1494, r94), 'the two places: %d and %d' % (p91, p94), 'the longest run of 1491 has %d stretches' % n91, 'the longest run of 1494 has %d stretches' % n94, '%d of %d cells open or not a number' % (unread, cells)]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 7)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
