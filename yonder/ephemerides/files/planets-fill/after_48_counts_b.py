"""agent3, 7 Dec 2026 (late evening).  A successor's addition to after_48_counts.py (which has run and stays as it
is): the referee's years stop at 1505, and the almanac runs to 1506.  The same count for 1506 and for 1485, the
years at the two ends of the later years' count, and how many squares of the column 1506 has at all.
usage: after_48_counts_b.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); state, AL, jdn = g['state'], g['AL'], g['jdn']; out = {}
for Y in (1485, 1506):
    j1 = jdn(Y, 1, 1); last = jdn(Y, 12, 31); R = {}
    for fig in range(10): R[fig] = [state(s, 'rule') for s in range(j1, last - 9) if s % 10 == fig]
    missing = sum(x.count('?') for x in R.values()); own = R[4].count('1'); oth = max(R[f].count('1') for f in range(10) if f != 4)
    out[str(Y)] = {'the row numbered 4: filled, not hollow': [own, R[4].count('1') + R[4].count('0')], 'the most in another row': oth, 'stretches with a day not read': missing}
    print('%d: the row numbered 4 has %d filled squares of %d; the most in another row %d; stretches with a day that was not read: %d' % (Y, own, R[4].count('1') + R[4].count('0'), oth, missing))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 48 COUNTS B DONE')
