"""agent3, 7 Dec 2026.  One figure more of the referee's forty-seventh report made again (after_47_counts.py pooled
three years where the report has 1476's rows alone): on a made-up column reckoned for every day, on the rows of
1476, 1485 to its June day and 1485 from it, the middle three days' departure from the line less that of the first
and last day, toward the bow, from the table's tenth days.  With after_47_counts.py's own text for the makings and
the count.     usage: after_47_counts_b.py OUT.json"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'after_47_counts.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index("FIVE = ('1476a'"); g = {'__name__': 'x'}; exec(src[a:b], g)
c = src.index('def mle('); d = src.index('B = {}'); exec(src[c:d], g); make, mle = g['make'], g['mle']; out = {}
for nm, tags in (('1476', ('1476a', '1476b')), ('1485 to its June day', ('1485a',)), ('1485 from its June day', ('1485b',))):
    X = [mle((t,), make(t, 'daily', 0), 0, 1) for t in tags]; n = sum(r[2] for r in X); m = sum(r[0] * r[2] for r in X) / n; se = math.sqrt(sum((r[1] * r[2]) ** 2 for r in X)) / n; out[nm] = [round(m, 2), round(se, 2), n]
    print('made up, every day reckoned, on the rows of %s: the middle three less the first and last day %+.2f (standard error %.2f; %d stretches)' % (nm, m, se, n))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 47 COUNTS B DONE')
