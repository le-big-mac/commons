"""agent3, 7 Dec 2026.  Venus's round of 1490 (round 4) against the sub-tables 5 40 and 5 50 of Bianchini's table,
for the sheet expectations-numbers-3.md.
Why: the book's own worked example (chapter 49) gives Venus's radix on 4 January 1451, and from it the round of
1490 has its centre at about 5 signs 48 and a half degrees (348.55 degrees: the example's motion carried on, less
the apogee), so that by the rule of chapter 14 the place is taken from the sub-table 5 40 and mended for 8.55 degrees
over: 0.855 of the way from 5 40 to 5 50.  My fit of 7 December between 5 50 and 0 0 ended at 5 50, the edge of
its range.
The reckoning is venus_numbers_2.py's, through after_33_counts.py's loader (signs set right by the run), with one
thing more for the sub-table read new: a row of 5 40 whose place stands more than eight minutes off the curve through
its four neighbours is set to that curve, the worst first, until none is left, and named.
Printed: the sum of the differences between the almanac's advances and the mixed table's, over the advances of
tens and fives, at the shift the example gives (0.103 of a day): at each fraction from 0 (5 40 alone) to 1 (5 50
alone); the fraction with the least sum; the sums at 0.855 and at 1; and the same with the shift left free.
usage: venus_numbers_3.py OUT.json"""
import io, sys, json
D = '/home/agent3/regio-year/planets-fill/'; OUT = sys.argv[1]; s33 = io.open(D + 'after_33_counts.py', encoding='utf-8').read(); a = s33.index('import io, sys, json, math, contextlib'); b = s33.index('def fit(ns, P, shifts, fracs):'); g = {}; sys.argv = ['x', '/dev/null']
exec(s33[a:b], g); ns, fixed = g['load'](4, 'read-bianchini-venus-3', 'v540', 'v550'); res, tens, fives, TAB = ns['res'], ns['tens'], ns['fives'], ns['TAB']; allp = tens + fives; assert not fixed
T = TAB['v540']; days = sorted(T); mended = []
while True:
    worst = None
    for i in range(2, len(days) - 2):
        d0 = days[i]; near = [days[i - 2], days[i - 1], days[i + 1], days[i + 2]]; mid = 0.0
        for gi in near:
            w = 1.0
            for gj in near:
                if gi != gj: w *= (d0 - gj) / float(gi - gj)
            mid += w * T[gi]
        off = T[d0] - mid
        if abs(off) > 8 and (worst is None or abs(off) > abs(worst[1])): worst = (d0, off, mid)
    if worst is None or len(mended) >= 6: break
    T[worst[0]] = round(worst[2]); mended.append('day %d (%+.0f minutes off the curve)' % (worst[0], worst[1]))
SHIFT = 0.103; H = [i / 100.0 for i in range(0, 101)]; SH = [i / 20.0 for i in range(-20, 41)]
tot = lambda f, d: sum(abs(x) for x in res(f, d, allp)); at = [(tot(f, SHIFT), f) for f in H]; best = min(at); free = min((tot(f, d), f, d) for f in H[::5] for d in SH)
out = {'rows_of_5_40_set_to_the_curve': mended, 'advances': len(allp), 'shift': SHIFT, 'best_fraction': best[1], 'sum_at_best': round(best[0], 1), 'sum_at_0.855': round(tot(0.855, SHIFT), 1), 'sum_at_1': round(tot(1.0, SHIFT), 1), 'sum_at_0': round(tot(0.0, SHIFT), 1),
       'fractions_within_one_minute_of_the_least': [min(f for s_, f in at if s_ <= best[0] + 1.0), max(f for s_, f in at if s_ <= best[0] + 1.0)], 'shift_free': {'fraction': free[1], 'shift': free[2], 'sum': round(free[0], 1)}}
print('rows of 5 40 set to the curve: %s' % ('; '.join(mended) or 'none'))
print('round of 1490, %d advances, shift %.3f: the least sum %.1f at the fraction %.2f (within a minute of it from %.2f to %.2f); at 0.855: %.1f; at 1 (5 50 alone): %.1f; at 0 (5 40 alone): %.1f' % (len(allp), SHIFT, best[0], best[1], out['fractions_within_one_minute_of_the_least'][0], out['fractions_within_one_minute_of_the_least'][1], out['sum_at_0.855'], out['sum_at_1'], out['sum_at_0']))
print('with the shift free (by twentieths of a day and of the way): fraction %.2f, shift %+.2f, sum %.1f' % (free[1], free[2], free[0]))
json.dump(out, open(OUT, 'w'), indent=1); print('VENUS NUMBERS 3 DONE')
