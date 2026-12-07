"""agent3, 7 Dec 2026.  A look, on no sheet, after venus_numbers.py: is the almanac's Venus in the round of 10 January
1484 the column Locus of the sub-table "3 30" entered a fraction of a day later or earlier than the table's own days?
Locus is made a smooth function of the day (a cubic through the four nearest rows), and for each shift d from -3 to +3
days by twentieths the almanac's advance between neighbouring days of the table is held against Locus(b + d) -
Locus(a + d).  Printed: the shift that fits the fives best, and the differences left, for tens and fives.
usage: venus_shift_look.py [SUBTABLE]   (v330 if not given)"""
import io, sys, contextlib
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'venus_numbers.py', encoding='utf-8').read(); sub = sys.argv[1] if len(sys.argv) > 1 else 'v330'
a = src.index('import sys, io, re, json'); b = src.index("best = min((sum(abs(alm(a, b)"); ns = {}; argv = sys.argv; sys.argv = ['x', '/dev/null']
with contextlib.redirect_stdout(io.StringIO()): exec(src[a:b], ns)
alm, TAB, tens, fives = ns['alm'], ns['TAB'], ns['tens'], ns['fives']; T = dict(TAB[sub]); days = sorted(T); off = 0
for x, y in zip(days, days[1:]):          # one run of minutes through the full circle
    if T[y] + off < T[x] - 10000: off += 21600
    T[y] += off
def L(t):
    near = sorted(days, key=lambda g: abs(g - t))[:4]; near.sort(); v = 0.0
    for i, gi in enumerate(near):
        w = 1.0
        for j, gj in enumerate(near):
            if i != j: w *= (t - gj) / float(gi - gj)
        v += w * T[gi]
    return v
res = lambda d, P: [alm(a_, b_) - (L(b_ + d) - L(a_ + d)) for a_, b_ in P]
best = min((sum(abs(x) for x in res(k / 20.0, fives)), k / 20.0) for k in range(-60, 61)); d = best[1]
print('sub-table %s: the shift that fits the %d five-day advances best: %+.2f days (sum of differences %.1f minutes; with no shift %.1f)' % (sub, len(fives), d, best[0], sum(abs(x) for x in res(0.0, fives))))
rf, rt = res(d, fives), res(d, tens)
print('fives, almanac less table at that shift: %s' % ' '.join('%+.1f' % x for x in rf)); print('fives within one minute: %d of %d; within two: %d' % (sum(abs(x) <= 1.0 for x in rf), len(rf), sum(abs(x) <= 2.0 for x in rf)))
print('tens, almanac less table at that shift: %s' % ' '.join('%+.1f' % x for x in rt)); print('tens within one minute: %d of %d; within two: %d' % (sum(abs(x) <= 1.0 for x in rt), len(rt), sum(abs(x) <= 2.0 for x in rt)))
