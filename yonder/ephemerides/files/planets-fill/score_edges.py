"""agent3, 6 Dec 2026.  Scores expectations-edges.md (sealed before the reading) from dealing_look.py's output for
1484, 1488 and 1489 (dealing-look-edges.json) and from the counts of the three years (count-YEAR.json), by the letter.
usage: score_edges.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-edges.md', encoding='utf-8').read(); seal = io.open(D + 'seal-edges.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
hs = io.open(D + 'seal.hashes', encoding='utf-8').read().split('\n')[0].split()[0]; assert hashlib.sha256(io.open(D + 'count_planets.py', 'rb').read()).hexdigest() == hs, 'the counting program is not the sealed one'
he = io.open(D + 'seal-edges.hashes', encoding='utf-8').read().split()[0]; assert hashlib.sha256(io.open(D + 'dealing_look.py', 'rb').read()).hexdigest() == he, 'dealing_look.py is not as it was when the sheet was sealed'
YS = (1484, 1488, 1489); G = json.load(open(D + 'dealing-look-edges.json')); C = {y: json.load(open(D + 'count-%d.json' % y)) for y in YS}
M = {y: G[str(y)]['Mars'] for y in YS}; call = {y: M[y]['called'] for y in YS}; bestp = {y: M[y]['best_place'] for y in YS}
tot = {y: (lambda b: b['spread'] + b['sorted'] + b['alike'])(M[y]['by_place'][bestp[y]]) for y in YS}
unread = sum(len(C[y]['unread'][p]) for y in YS for p in ('Mars', 'Venus', 'Mercury')); cells = sum(3 * (366 if y % 4 == 0 else 365) for y in YS)
came = [call[1484] == 'sorted', call[1488] == 'sorted', call[1489] == 'spread', (call[1484], call[1488], call[1489]) == ('sorted', 'sorted', 'spread'), all(bestp[y] == 3 for y in YS), all(tot[y] >= 30 for y in YS), unread * 50 < cells]
desc = lambda y: '%d is called %s (place %d: spread %d, sorted %d, alike %d of %d)' % (y, call[y], bestp[y], M[y]['by_place'][bestp[y]]['spread'], M[y]['by_place'][bestp[y]]['sorted'], M[y]['by_place'][bestp[y]]['alike'], M[y]['by_place'][bestp[y]]['stretches'])
what = [desc(1484), desc(1488), desc(1489), '; '.join('%d %s' % (y, call[y]) for y in YS), 'best places: ' + ', '.join('%d: %d' % (y, bestp[y]) for y in YS), 'at the best place: ' + ', '.join('%d: %d' % (y, tot[y]) for y in YS), '%d of %d cells open or not a number' % (unread, cells)]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 8)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 7 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 7, e1 / 7))
