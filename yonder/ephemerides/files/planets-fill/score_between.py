"""agent3, 7 Dec 2026.  Scores expectations-between.md (sealed before the reading) from kinds-between.json
(kinds_years.py for 1485 and 1486), dealing-look-between.json (dealing_look.py for the two years) and the counts
(count-1485.json, count-1486.json), by the letter.     usage: score_between.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-between.md', encoding='utf-8').read(); seal = io.open(D + 'seal-between.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-between.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
YS = (1485, 1486); K = json.load(open(D + 'kinds-between.json')); G = json.load(open(D + 'dealing-look-between.json')); C = {y: json.load(open(D + 'count-%d.json' % y)) for y in YS}
cnt = {y: K[str(y)]['count'] for y in YS}; runs = {y: K[str(y)]['runs'] for y in YS}
longest = max([n for y in YS for k, a, b, n in runs[y] if k == 'spread'] or [0])
# a run of spread stretches that goes over the turn of the year: the last run of 1485 and the first of 1486 are one run if both are spread
if runs[1485] and runs[1486] and runs[1485][-1][0] == 'spread' and runs[1486][0][0] == 'spread': longest = max(longest, runs[1485][-1][3] + runs[1486][0][3])
back = K['1486']['going_backward']; starts = [a for a, b in back]; m4 = [a for a in starts if a.split('.')[1] in ('10', '11')]
bestp = {y: G[str(y)]['Mars']['best_place'] for y in YS}
unread = sum(len(C[y]['unread'][p]) for y in YS for p in ('Mars', 'Venus', 'Mercury')); cells = sum(3 * (366 if y % 4 == 0 else 365) for y in YS)
came = [cnt[1485]['sorted'] > cnt[1485]['spread'], cnt[1486]['sorted'] > cnt[1486]['spread'], longest < 5, bool(m4), all(bestp[y] == 3 for y in YS), unread * 50 < cells]
what = ['1485: sorted %d, spread %d (many %d, alike %d, one-odd %d, other %d)' % tuple(cnt[1485][k] for k in ('sorted', 'spread', 'many', 'alike', 'one-odd', 'other')),
        '1486: sorted %d, spread %d (many %d, alike %d, one-odd %d, other %d)' % tuple(cnt[1486][k] for k in ('sorted', 'spread', 'many', 'alike', 'one-odd', 'other')),
        'the longest run of spread stretches in the two years: %d' % longest, 'in 1486 Mars goes backward %s' % ('; '.join('from %s to %s' % (a, b) for a, b in back) or 'on no run of days'),
        'best places: ' + ', '.join('%d: %d' % (y, bestp[y]) for y in YS), '%d of %d cells open or not a number' % (unread, cells)]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 7)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
