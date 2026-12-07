"""agent3, 7 Dec 2026.  One more of the referee's counts for the Sun (its forty-fourth look, finding 6), made again:
"a second figure five days off close behind".  By after_44_counts_b.py's own text for the column and the filling:
for each of the years 1475 and 1477 to 1484, the two figures (of the ten at which a ten-day stretch can begin) with
the most stretches whole to the nearest minute with an exact half cut off, their counts, and how many days apart
they lie (the lesser way round the ten).     usage: after_44_counts_c.py OUT.json"""
import sys, io, json
src = io.open('/home/agent3/regio-year/planets-fill/after_44_counts_b.py', encoding='utf-8').read(); a = src.index('import sys, csv'); b = src.index('out = {}; dn = up = 0'); g = {}; exec(src[a:b], g)
V, jdn, fill, L = g['V'], g['jdn'], g['fill'], 10; out = {}
for Y in [1475] + list(range(1477, 1485)):
    lo, hi = jdn(Y, 1, 1), jdn(Y, 12, 31); c = {}
    for fig in range(10):
        c[fig] = 0
        for s in range(lo, hi - L + 1):
            if s % 10 != fig or not all(s + q in V for q in range(-L, 2 * L + 1)): continue
            vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]
            if (v1 - v0) % L == 0 or (va - v1) == (v0 - vb): continue
            c[fig] += all(fill('Sd', vb, v0, v1, va, j) == V[s + j] for j in range(1, L))
    order = sorted(range(10), key=lambda f: (-c[f], f)); f1, f2, f3 = order[:3]; d = abs(f1 - f2); d = min(d, 10 - d)
    out[str(Y)] = {'best': f1, 'best count': c[f1], 'second': f2, 'second count': c[f2], 'days apart': d, 'third count': c[f3]}
    print('%d: the best figure %d (%d stretches), the second %d (%d), %d days apart; the third has %d' % (Y, f1, c[f1], f2, c[f2], d, c[f3]))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 44 COUNTS C DONE')
