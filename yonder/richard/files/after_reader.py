"""agent3, 5 Dec 2026.  Figures the reader of the page asked for (report-reader.md), each from the files already
made: the counts by both readings of a printed degree, body by body; the Sun's cell of 27 February as printed;
the middle size of each body's error; Jupiter by months; Mercury's width against the Sun's; what the Sun's place
says of the meridian; the almanac's two Mercuries (the reckoning's and the monthly table's) on 7 May; the
like-for-like lateness; the catalogue's eclipse; the node.     usage: after_reader.py"""
import sys, os, json, math, statistics
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H); J = lambda n: json.load(open(H + n))
C = J('compare.json'); C2 = J('compare-second.json'); X = J('extras.json'); KJ = J('conjunction.json'); CC = J('catalogue-check.json'); out = {}
BOD = ['sun', 'saturn', 'jupiter', 'mars', 'venus', 'mercury']; MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
cut = {b: C['places_summary'][b]['right'] for b in BOD}; near = {b: X['nearest'][b]['right'] for b in BOD}; out['cut_off'] = cut; out['nearest'] = near; out['cut_off_all'] = sum(cut.values()); out['nearest_all'] = sum(near.values())
print('right, a printed degree read as the degree begun (the sealed reading): %s; all %d of 431' % (', '.join('%s %d' % (b, cut[b]) for b in BOD), out['cut_off_all']))
print('right, read as the nearest whole degree:                               %s; all %d of 431' % (', '.join('%s %d' % (b, near[b]) for b in BOD), out['nearest_all']))
s2 = [c['modern_less_mid'] + 0.5 for c in C2['cells'] if c['body'] == 'sun']; out['sun_as_printed_nearest'] = sum(-0.5 <= x < 0.5 for x in s2); out['all_as_printed_nearest'] = out['nearest_all'] - near['sun'] + out['sun_as_printed_nearest']
print('with the Sun on 27 February as printed (19): the Sun right in %d of 72 by the nearest degree, all six %d of 431' % (out['sun_as_printed_nearest'], out['all_as_printed_nearest']))
out['median_size'] = {b: statistics.median(abs(v) for v in X['nearest'][b]['values']) for b in BOD}; print('the middle size of modern less printed, degrees: %s' % ', '.join('%s %.2f' % (b, out['median_size'][b]) for b in BOD))
jm = {}
for m in range(1, 13): v = [c['modern_less_mid'] + 0.5 for c in C['cells'] if c['body'] == 'jupiter' and c['month'] == m]; jm[MON[m - 1]] = statistics.mean(v)
far = max((c for c in C['cells'] if c['body'] == 'jupiter'), key=lambda c: abs(c['modern_less_mid'] + 0.5)); out['jupiter_by_month'] = jm; out['jupiter_farthest'] = {'month': far['month'], 'day': far['day'], 'modern_less_printed': far['modern_less_mid'] + 0.5}
out['jupiter_jan_mar'] = statistics.mean([jm[k] for k in ('Jan', 'Feb', 'Mar')]); out['jupiter_jul_dec'] = [min(jm[k] for k in MON[6:]), max(jm[k] for k in MON[6:])]
print('Jupiter, modern less printed, by month: %s | farthest %+.2f on %d %s | January to March %+.2f | July to December between %+.2f and %+.2f' % (', '.join('%s %+.2f' % (k, v) for k, v in jm.items()), out['jupiter_farthest']['modern_less_printed'], far['day'], MON[far['month'] - 1], out['jupiter_jan_mar'], out['jupiter_jul_dec'][0], out['jupiter_jul_dec'][1]))
M = C['mercury']['modern']; A = C['mercury']['almanac']; out['sun_widths_of_mercury'] = M['sun_half_width_arcsec'] / M['mercury_half_width_arcsec']; print('the Sun is %.0f times as wide as Mercury (%.1f″ against %.1f″ across)' % (out['sun_widths_of_mercury'], 2 * M['sun_half_width_arcsec'], 2 * M['mercury_half_width_arcsec']))
# the Sun's motion, and what a reckoning for London's meridian would give
import richardsky as K
S = K.table(H + 'ephem-conj/sun-conj/answer.txt', ['ObsEcLon']); Mq = K.table(H + 'ephem-conj/mercury-conj/answer.txt', ['ObsEcLon']); rate = (S['ObsEcLon'][-1] - S['ObsEcLon'][0]) * 3600.0 / ((S['jd'][-1] - S['jd'][0]) * 24.0)
out['sun_arcsec_per_hour'] = rate; out['sun_in_5h_0p6min_arcmin'] = rate * (300.6 / 60.0) / 60.0; sun_off = 3600 * (KJ['almanac']['lon'] - KJ['modern']['sun_longitude_at_almanac_moment_deg']); out['sun_off_arcsec'] = sun_off; out['sun_off_as_minutes_of_time'] = abs(sun_off) / rate * 60.0
print('the Sun moves %.0f″ an hour: over the 5 h 0.6 min between London and Philadelphia %.1f′; the almanac\'s Sun is %+.0f″ from JPL\'s at its own moment, which is %.0f minutes of time' % (rate, out['sun_in_5h_0p6min_arcmin'], sun_off, out['sun_off_as_minutes_of_time']))
# the almanac's Mercury at noon (Philadelphia apparent) of 7 May by its own reckoning, with JPL's motion of the Sun, against its monthly table and JPL
hours = 48.0 - KJ['almanac']['conj_h']; merc_rate = rate - KJ['almanac']['el6'] / 6.0; reck = KJ['almanac']['lon'] + merc_rate * hours / 3600.0; cell = [c for c in C['cells'] if c['body'] == 'mercury' and c['month'] == 5 and c['day'] == 7][0]
out['mercury_7_may'] = {'by_the_reckoning_deg': reck, 'table_printed_deg': cell['printed'], 'jpl_deg': cell['modern']}; d = lambda x: '%d° %02d′ of Taurus' % (int(x - 30), int(round((x - 30) * 60)) % 60)
print('Mercury at noon on 7 May: by the almanac\'s reckoning of the passage %s; its monthly table prints %d of Taurus; JPL %s' % (d(reck), cell['printed'] - 30, d(cell['modern'])))
out['like_for_like'] = {'enters_late_min': A['ingress_min'] - M['ingress_centre_min'], 'emerges_late_min': A['egress_min'] - M['egress_centre_min'], 'modern_centre_duration_min': M['duration_centre_min'], 'modern_emerges_centre_min': M['egress_centre_min'], 'touching_late_min': {'first': A['ingress_min'] - M['ingress_min'], 'last': A['egress_min'] - M['egress_min']}}
print('like for like (Mercury\'s centre on the Sun\'s edge): the almanac\'s "enters" %+.1f min, "emerges" %+.1f min; JPL\'s time between the two %.1f min (almanac 467); against the touchings %+.1f and %+.1f min' % (out['like_for_like']['enters_late_min'], out['like_for_like']['emerges_late_min'], M['duration_centre_min'], A['ingress_min'] - M['ingress_min'], A['egress_min'] - M['egress_min']))
E = CC['eclipse_1753_oct']; O = C['eclipse_oct']; out['eclipse_oct'] = {'mine_min': O['duration_min'], 'catalogue_min': E['partial_min'], 'mine_digits': 12 * O['magnitude'], 'catalogue_digits': 12 * E['umbral_magnitude'], 'equation_of_time_min': O['equation_of_time_min']}
print('the eclipse of 12 October: in the dark shadow %.1f min by my reckoning, %.1f in NASA\'s catalogue; %.1f digits and %.1f; sundial time is %.1f min ahead of clock time that day' % (O['duration_min'], E['partial_min'], 12 * O['magnitude'], 12 * E['umbral_magnitude'], O['equation_of_time_min']))
ND = C['node']; out['node'] = {'printed': len(ND), 'nearest_right_true': sum(-0.5 <= n['true_less_printed'] < 0.5 for n in ND), 'nearest_right_mean': sum(-0.5 <= n['modern_less_printed'] < 0.5 for n in ND), 'true_farthest': max(abs(n['true_less_printed']) for n in ND), 'mean_farthest': max(abs(n['modern_less_printed']) for n in ND)}
out['moon_latitude_within_1'] = sum(abs(l['modern_abs_less_printed']) <= 1 for l in C['moon_latitude'])
print('the node: %d of %d printed places are the nearest whole degree to the true node (%d to the mean node); farthest %.1f° (%.1f°) | the Moon\'s latitude within one degree in %d of 72' % (out['node']['nearest_right_true'], len(ND), out['node']['nearest_right_mean'], out['node']['true_farthest'], out['node']['mean_farthest'], out['moon_latitude_within_1']))
json.dump(out, open(H + 'after-reader.json', 'w'), indent=1)
