"""agent3, 5 Dec 2026.  The year 1498 (year.json: from four noons of the book alone; sky.json: the same Moons through
the sky, by ../syzygies/syz.py) beside the twenty-four Moons of the eclipses' months (../syzygies/four.json): the
left-over with and without the one far row of 1498 (the new Moon of 20 May), the two sets apart and together, the
lines that the twenty-four had seemed to show (against the printed hour's distance from the nearer noon; full
against new), and the printed hours of 1498 against the sky's new and full Moons by the time of year.
usage: all.py YEAR.json SKY.json FOUR.json OUT.json"""
import sys, json, math, statistics as st
Y = json.load(open(sys.argv[1])); S = {o['key']: o for o in json.load(open(sys.argv[2]))['rows']}; F = json.load(open(sys.argv[3]))['rows']
FAR = '1498-05-20'; yr = [o for o in Y['rows'] if o['left'] is not None]; yr_ = [o for o in yr if o['key'] != FAR]; far = [o for o in yr if o['key'] == FAR][0]; assert len(yr) == 25 and len(yr_) == 24 and len(F) == 24
def summ(L): return {'n': len(L), 'mean': st.mean(L), 'se': st.stdev(L) / math.sqrt(len(L)), 'sd': st.stdev(L), 'median': st.median(L), 'least': min(L), 'most': max(L), 'above_nought': sum(x > 0 for x in L)}
def line(x, y):
    mx, my = st.mean(x), st.mean(y); sxx = sum((a - mx) ** 2 for a in x); b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx; a0 = my - b * mx; res = [c - a0 - b * a for a, c in zip(x, y)]; s = math.sqrt(sum(r * r for r in res) / (len(x) - 2)); return {'slope': b, 'slope_se': s / math.sqrt(sxx)}
ly = [o['left'] for o in yr]; ly_ = [o['left'] for o in yr_]; lf = [o['left_four'] for o in F]
res = {'year_all': summ(ly), 'year_without_far': summ(ly_), 'eclipse_months': summ(lf), 'together_without_far': summ(ly_ + lf), 'together_all': summ(ly + lf),
       'eclipse_months_less_year': st.mean(lf) - st.mean(ly_), 'eclipse_months_less_year_se': math.sqrt(st.variance(lf) / len(lf) + st.variance(ly_) / len(ly_)),
       'far': {'key': FAR, 'left': far['left'], 'printed': far['printed'], 'by_the_daily_places': far['printed'] + far['left'], 'printed_against_sky': S[FAR]['printed_err'], 'daily_places_against_sky': S[FAR]['time_from_errors'], 'if_an_hour_earlier_were_meant': far['left'] + 60.0},
       'year_full_less_new_without_far': st.mean(o['left'] for o in yr_ if o['kind'] == 'opposition') - st.mean(o['left'] for o in yr_ if o['kind'] == 'conjunction'),
       'year_slope_distance_without_far': line([o['from_nearer_noon_h'] for o in yr_], ly_), 'together_slope_distance_without_far': line([o['from_nearer_noon_h'] for o in yr_] + [o['from_nearer_noon_h'] for o in F], ly_ + lf),
       'four_less_sky_in_the_year': summ([o['left'] - S[o['key']]['left_over'] for o in yr])}
pe = [(o['key'], S[o['key']]['printed_err']) for o in yr]; cold = [e for k, e in pe if int(k[5:7]) in (9, 10, 11, 12, 1, 2, 3)]; warm = [e for k, e in pe if int(k[5:7]) in (4, 5, 6, 7, 8)]; warm_ = [e for k, e in pe if int(k[5:7]) in (4, 5, 6, 7, 8) and k != FAR]
res['printed_against_sky'] = {'september_to_march': {'n': len(cold), 'mean': st.mean(cold), 'late': sum(e > 0 for e in cold)}, 'april_to_august': {'n': len(warm), 'mean': st.mean(warm), 'late': sum(e > 0 for e in warm)}, 'april_to_august_without_far': {'n': len(warm_), 'mean': st.mean(warm_), 'late': sum(e > 0 for e in warm_)},
                              'least': min(e for k, e in pe), 'most': max(e for k, e in pe), 'most_without_far': max(e for k, e in pe if k != FAR), 'within_30': sum(abs(e) <= 30 for k, e in pe)}
json.dump(res, open(sys.argv[4], 'w'), indent=1)
for k, t in (('year_all', '1498, all twenty-five'), ('year_without_far', '1498 without the new Moon of 20 May'), ('eclipse_months', 'the twenty-four of the eclipses\' months'), ('together_without_far', 'the two together without it'), ('together_all', 'all forty-nine')):
    s = res[k]; print('%s: mean %+.1f (%.1f), median %+.1f, spread %.1f, from %+.1f to %+.1f, above nought in %d of %d' % (t, s['mean'], s['se'], s['median'], s['sd'], s['least'], s['most'], s['above_nought'], s['n']))
print('the eclipses\' months less the year: %+.1f (%.1f)' % (res['eclipse_months_less_year'], res['eclipse_months_less_year_se']))
f = res['far']; hm = lambda x: '%d:%02d' % (int(round(x)) // 60, int(round(x)) % 60)
print('the new Moon of 20 May 1498: printed %s; by the daily places %s; left-over %+.1f; the printed hour against the sky %+.1f; the daily places against the sky %+.1f; had an hour earlier been meant, the left-over would be %+.1f' % (hm(f['printed']), hm(f['by_the_daily_places']), f['left'], f['printed_against_sky'], f['daily_places_against_sky'], f['if_an_hour_earlier_were_meant']))
s = res['year_slope_distance_without_far']; t = res['together_slope_distance_without_far']; print('against the distance from the nearer noon: in the year %+.2f (%.2f) a hour; in the forty-eight %+.2f (%.2f), that is %.1f standard errors; full less new in the year: %+.1f' % (s['slope'], s['slope_se'], t['slope'], t['slope_se'], t['slope'] / t['slope_se'], res['year_full_less_new_without_far']))
s = res['four_less_sky_in_the_year']; print('in the year, four noons of the book alone less two noons through the sky: mean %+.1f, spread %.1f, from %+.1f to %+.1f' % (s['mean'], s['sd'], s['least'], s['most']))
p = res['printed_against_sky']; print('the printed hours of 1498 against the sky: September to March %d Moons, %d late, mean %+.1f; April to August %d, %d late, mean %+.1f (without 20 May: %d, %d late, mean %+.1f); from %+.1f to %+.1f (%+.1f without it); within half an hour in %d of 25' % (p['september_to_march']['n'], p['september_to_march']['late'], p['september_to_march']['mean'], p['april_to_august']['n'], p['april_to_august']['late'], p['april_to_august']['mean'], p['april_to_august_without_far']['n'], p['april_to_august_without_far']['late'], p['april_to_august_without_far']['mean'], p['least'], p['most'], p['most_without_far'], p['within_30']))
