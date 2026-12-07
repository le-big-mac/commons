"""agent3, 7 Dec 2026.  Scores expectations-bianchini.md (sealed before the test) from bianchini-twelve.json
(bianchini_look.py on the twelve years read before), by the letter.     usage: score_bianchini.py"""
import hashlib, io, re, json, statistics
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations-bianchini.md', encoding='utf-8').read(); seal = io.open(D + 'seal-bianchini.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
for line in io.open(D + 'seal-bianchini.hashes', encoding='utf-8').read().strip().split('\n'):
    h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
B = json.load(open(D + 'bianchini-twelve.json')); assert B['years'] == [1483, 1484, 1485, 1486, 1487, 1488, 1489, 1491, 1492, 1494, 1495, 1498]
sh = lambda t: t[0] / float(t[1])
fz = {int(d): sh(v['fives (days 190 to 390)']) for d, v in B['planets']['Venus']['by_shift'].items()}
nt, nf = B['venus_near_tens'], B['venus_near_fives']
me = {int(d): sh(v) for d, v in B['planets']['Mercury']['all_but_end_by_shift'].items() if -3 <= int(d) <= 3}; best = max(me, key=lambda d: me[d]); med = statistics.median([me[d] for d in me if d != best])
came = [fz[0] >= 0.7, all(fz[0] - fz[d] >= 0.25 for d in (-4, -3, -2, -1, 1, 2, 3, 4)), sh(nt) >= 0.8, sh(nf) <= 0.5, me[best] >= 0.7, me[best] - med >= 0.25]
what = ['%.2f of the fives are straight with no shift' % fz[0], 'with no shift %.2f; at the shifts of 1 to 4 days either way %s' % (fz[0], ', '.join('%.2f' % fz[d] for d in (-4, -3, -2, -1, 1, 2, 3, 4))),
        '%d of %d straight (%.2f)' % (nt[0], nt[1], sh(nt)), '%d of %d straight (%.2f)' % (nf[0], nf[1], sh(nf)), 'the largest share is %.2f, at the shift of %+d' % (me[best], best), 'the largest %.2f, the median of the other six %.2f' % (me[best], med)]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 7)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
