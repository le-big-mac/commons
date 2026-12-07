"""agent3, 7 Dec 2026.  Scores expectations-outer-2.md (sealed before 1487 to 1489 were looked at) from
outer-three-new.json (outer_look_2.py, the mended program, on 1487 to 1489), by the letter.  Made by program from
score_outer.py.     usage: score_outer_2.py"""
import hashlib, io, re, json, statistics
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-outer-2.md', encoding='utf-8').read(); seal = io.open(D + 'seal-outer-2.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-outer-2.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
B = json.load(open(D + 'outer-three-new.json')); assert B['years'] == [1487, 1488, 1489]
came = []; what = []
for p, least, gap in (('Jupiter', 0.6, 0.15), ('Saturn', 0.6, 0.10)):
    sh = {int(d): v[0] / float(v[2]) for d, v in B['planets'][p]['by_shift'].items() if -3 <= int(d) <= 3}; best = max(sh, key=lambda d: sh[d]); med = statistics.median([sh[d] for d in sh if d != best])
    came += [sh[best] >= least, sh[best] - med >= gap]; what += ['%s: the best shift is %+d with %.2f straight' % (p, best, sh[best]), '%s: the best %.2f, the median of the other six %.2f' % (p, sh[best], med)]
for p in ('Jupiter', 'Saturn'):
    mb = B['planets'][p]['moves_back']; ok = [x in (1, 2) for x in mb]; came.append(len(mb) > 0 and 3 * sum(ok) >= 2 * len(mb)); what.append('%s: %d of %d pairs move back by one or two (the moves: %s)' % (p, sum(ok), len(mb), ', '.join('no place' if x is None else str(x) for x in mb)))
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 7)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
