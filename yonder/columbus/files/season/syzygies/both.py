"""agent3, 5 Dec 2026.  The twelve eclipse full Moons (full.json) and the twelve new Moons of the same months
(new.json), both counted by syz.py: the left-over between the book's daily places (by its two rules) and its own
printed hour, taken together and apart; its line against the sundial's lead over the clock (if the printed hours
were a clock's and not a sundial's, the slope would be near +1: a clock's hour taken for a sundial's adds the
sundial's lead to the left-over; the reader of the section mended my sign), against the Moon's gain on the Sun, and against
the printed hour after noon; and what the left-over is worth in minutes of arc of the Moon.
usage: both.py FULL.json NEW.json OUT.json"""
import sys, json, math, statistics as st
F = json.load(open(sys.argv[1]))['rows']; N = json.load(open(sys.argv[2]))['rows']; A = F + N; assert len(F) == 12 and len(N) == 12 and not any(o['flagged'] for o in A)
def summ(rows):
    L = [o['left_over'] for o in rows]; med = st.median(L); return {'n': len(L), 'mean': st.mean(L), 'se': st.stdev(L) / math.sqrt(len(L)), 'sd': st.stdev(L), 'median': med, 'mad': 1.48 * st.median([abs(x - med) for x in L]), 'least': min(L), 'most': max(L), 'above_nought': sum(x > 0 for x in L)}
def line(x, y):
    mx, my = st.mean(x), st.mean(y); sxx = sum((a - mx) ** 2 for a in x); b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx; a0 = my - b * mx; res = [c - a0 - b * a for a, c in zip(x, y)]; s = math.sqrt(sum(r * r for r in res) / (len(x) - 2)); return {'slope': b, 'slope_se': s / math.sqrt(sxx), 'spread_about_line': s}
L = [o['left_over'] for o in A]; res = {'all': summ(A), 'full': summ(F), 'new': summ(N)}
res['difference_full_less_new'] = res['full']['mean'] - res['new']['mean']; res['difference_se'] = math.sqrt(res['full']['se'] ** 2 + res['new']['se'] ** 2)
res['against_sundial_lead'] = line([o['eot'] for o in A], L); res['against_gain'] = line([o['gain'] for o in A], L); res['against_printed_hour'] = line([o['printed'] / 60.0 for o in A], L)
res['in_arc'] = st.mean(o['left_over'] * o['gain'] for o in A); res['in_arc_se'] = st.stdev([o['left_over'] * o['gain'] for o in A]) / math.sqrt(len(A)); res['gain_mean'] = st.mean(o['gain'] for o in A)
res['nuremberg_would_need'] = 6.0 + res['in_arc']; res['minutes_east_of_nuremberg'] = 12.0 + res['all']['mean']; res['minutes_east_by_the_tables_rate'] = res['nuremberg_would_need'] / 0.5      # the table's own column: nought at 12 minutes of time east of Nuremberg, and half a minute of arc a minute of time
W = [o for o in N if o['month'] in (11, 12, 1, 2, 3)]; U = [o for o in N if o['month'] in (4, 5, 6, 7, 8, 9, 10)]; res['new_printed_by_season'] = {'november_to_march': [o['printed_err'] for o in W], 'april_to_october': [o['printed_err'] for o in U], 'new_least_key': min(N, key=lambda o: o['printed_err'])['key'], 'new_most_key': max(N, key=lambda o: o['printed_err'])['key']}
res['line_no_rule'] = {'full': [o['by_line_less_printed'] for o in F], 'new': [o['by_line_less_printed'] for o in N]}
res['printed_err'] = {'full_mean': st.mean(o['printed_err'] for o in F), 'new_mean': st.mean(o['printed_err'] for o in N), 'new_least': min(o['printed_err'] for o in N), 'new_most': max(o['printed_err'] for o in N), 'new_within_30': sum(abs(o['printed_err']) <= 30 for o in N)}
res['moon_slope_through'] = {'full': st.mean(o['moon_err_noon2'] - o['moon_err_noon1'] for o in F), 'new': st.mean(o['moon_err_noon2'] - o['moon_err_noon1'] for o in N)}
json.dump(res, open(sys.argv[3], 'w'), indent=1)
for k, t in (('all', 'all twenty-four'), ('full', 'the twelve eclipse full Moons'), ('new', 'the twelve new Moons')):
    s = res[k]; print('%s: left over mean %+.1f (%.1f), median %+.1f, spread %.1f (by the median distance %.1f), from %+.1f to %+.1f, above nought in %d of %d' % (t, s['mean'], s['se'], s['median'], s['sd'], s['mad'], s['least'], s['most'], s['above_nought'], s['n']))
print('full less new: %+.1f (%.1f)' % (res['difference_full_less_new'], res['difference_se']))
for k, t in (('against_sundial_lead', 'the sundial\'s lead over the clock (minutes)'), ('against_gain', 'the Moon\'s gain on the Sun (minutes of arc a minute)'), ('against_printed_hour', 'the printed hour after noon')):
    s = res[k]; print('a line against %s: slope %+.2f (%.2f), spread about it %.1f' % (t, s['slope'], s['slope_se'], s['spread_about_line']))
print('the left-over in minutes of arc of the Moon: %+.1f (%.1f); so the table of places would have to say for Nuremberg: add %.1f, where it says add 6; in time: a noon %.1f minutes east of Nuremberg (the table\'s 12 and the left-over), or %.1f by the table\'s own half minute of arc a minute of time' % (res['in_arc'], res['in_arc_se'], res['nuremberg_would_need'], res['minutes_east_of_nuremberg'], res['minutes_east_by_the_tables_rate']))
print('the printed hours of the new Moons against the sky\'s, November to March: %s; April to October: %s' % (' '.join('%+.0f' % x for x in res['new_printed_by_season']['november_to_march']), ' '.join('%+.0f' % x for x in res['new_printed_by_season']['april_to_october'])))
print('the printed hours of the new Moons against the sky\'s: mean %+.1f, from %+.1f to %+.1f, within half an hour in %d of 12 (the eclipse full Moons: mean %+.1f)' % (res['printed_err']['new_mean'], res['printed_err']['new_least'], res['printed_err']['new_most'], res['printed_err']['new_within_30'], res['printed_err']['full_mean']))
print('the book\'s Moon loses on the sky\'s between the two noons, on the average: at the full Moons %.1f minutes of arc, at the new Moons %.1f' % (-res['moon_slope_through']['full'], -res['moon_slope_through']['new']))
