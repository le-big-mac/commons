"""agent3, 7 Dec 2026.  A LOOK, on no sheet, after expectations-numbers-3.md was scored.  The sealed rule of
venus_numbers_3.py set two rows of the sub-table 5 40 to the curve through their neighbours: day 440 and day 255.
Both readers had remarked that at day 260 the minutes (40) make an uneven step, and the steps from row to row
(3;47, 3;30, 2;23, 2;05, 1;15 from day 245 on) are smooth if day 260 is some twenty minutes higher, not if day 255
is lower: the rule takes the worst row first and so can take a wrong figure's neighbour.  Here the same count is
made three ways: (a) as the sealed rule did; (b) with day 440 and day 260 set to the curve and day 255 as printed;
(c) with only day 440 set.     usage: venus_numbers_3_look.py OUT.json"""
import io, sys, json
D = '/home/agent3/regio-year/planets-fill/'; OUT = sys.argv[1]; s33 = io.open(D + 'after_33_counts.py', encoding='utf-8').read(); a = s33.index('import io, sys, json, math, contextlib'); b = s33.index('def fit(ns, P, shifts, fracs):'); out = {}


def curve(T, days, d0):
    i = days.index(d0); near = [days[i - 2], days[i - 1], days[i + 1], days[i + 2]]; mid = 0.0
    for gi in near:
        w = 1.0
        for gj in near:
            if gi != gj: w *= (d0 - gj) / float(gi - gj)
        mid += w * T[gi]
    return mid


for name, mend in (('a: days 440 and 255, as the sealed rule', (440, 255)), ('b: days 440 and 260', (440, 260)), ('c: day 440 only', (440,))):
    g = {}; sys.argv = ['x', '/dev/null']; exec(s33[a:b], g); ns, fixed = g['load'](4, 'read-bianchini-venus-3', 'v540', 'v550'); res, TAB = ns['res'], ns['TAB']; allp = ns['tens'] + ns['fives']; T = TAB['v540']; days = sorted(T); told = []
    for d0 in mend:
        c = curve(T, days, d0); told.append('day %d: %+.0f off the curve' % (d0, T[d0] - c)); T[d0] = round(c)
    tot = lambda f, d: sum(abs(x) for x in res(f, d, allp)); at = [(tot(i / 100.0, 0.103), i / 100.0) for i in range(101)]; best = min(at)
    out[name] = {'set': told, 'best_fraction': best[1], 'sum_at_best': round(best[0], 1), 'sum_at_0.855': round(tot(0.855, 0.103), 1), 'sum_at_1': round(tot(1.0, 0.103), 1)}
    print('%s (%s): the least sum %.1f at the fraction %.2f; at 0.855: %.1f; at 5 50 alone: %.1f' % (name, '; '.join(told), best[0], best[1], out[name]['sum_at_0.855'], out[name]['sum_at_1']))
json.dump(out, open(OUT, 'w'), indent=1); print('LOOK DONE')
