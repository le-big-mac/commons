"""agent3, 5 Dec 2026.  The figures of the wider count, from reckon.json: Regiomontanus's forty-one eclipses of the
Moon and Zacuto's sixteen against the sky.  Writes stats.json and prints it in words.     usage: stats_all.py"""
import json, statistics as st
import numpy as np
K = json.load(open('reckon.json')); R = K['regiomontanus']; Z = K['zacuto']; assert len(R) == 41 and len(Z) == 16
sky = [r for r in R if r['umbral']]; nosky = [r for r in R if not r['umbral']]; assert len(sky) == 40 and [(r['year'], r['month'], r['day']) for r in nosky] == [(1530, 10, 7)]
def desc(rows, key):
    v = [r[key] for r in rows]; a = [abs(x) for x in v]; q1, q3 = np.percentile(v, [25, 75])
    return {'n': len(v), 'median_size': st.median(a), 'mean': st.mean(v), 'median': st.median(v), 'sd': st.stdev(v), 'above_nought': sum(x > 0 for x in v), 'within_15': sum(x <= 15 for x in a), 'within_30': sum(x <= 30 for x in a), 'q1': float(q1), 'q3': float(q3), 'least': min(v), 'most': max(v)}
S = {'regiomontanus': {'boxes': len(R), 'with_sky': len(sky), 'no_eclipse_in_the_named_night': [[r['year'], r['month'], r['day']] for r in nosky]}}
S['regiomontanus']['apparent'] = desc(sky, 'err_apparent'); S['regiomontanus']['mean_time'] = desc(sky, 'err_mean'); S['regiomontanus']['length'] = desc(sky, 'err_length')
wo = [r for r in sky if (r['year'], r['month'], r['day']) != (1520, 10, 25)]; assert len(wo) == 39
S['regiomontanus']['apparent_without_1520'] = desc(wo, 'err_apparent'); S['regiomontanus']['mean_time_without_1520'] = desc(wo, 'err_mean')
S['regiomontanus']['kind_agrees'] = sum(r['printed_whole'] == r['modern_whole'] for r in sky); S['regiomontanus']['whole_printed'] = sum(r['printed_whole'] for r in R); S['regiomontanus']['part_printed'] = sum(not r['printed_whole'] for r in R)
r04 = [r for r in sky if (r['year'], r['month'], r['day']) == (1504, 2, 29)][0]; a = S['regiomontanus']['apparent']
S['regiomontanus']['r1504'] = {'err_apparent': r04['err_apparent'], 'err_mean': r04['err_mean'], 'in_middle_half': bool(a['q1'] <= r04['err_apparent'] <= a['q3']), 'later_than_it': sum(r['err_apparent'] > r04['err_apparent'] for r in sky), 'larger_in_size': sum(abs(r['err_apparent']) > abs(r04['err_apparent']) for r in sky)}
# the points printed against the sky's size, for the eclipses of a part
S['regiomontanus']['parts'] = [{'date': [r['year'], r['month'], r['day']], 'points': r['printed_points'], 'sky_points': 12 * r['magnitude']} for r in sky if not r['printed_whole']]
# Zacuto
zl = [z for z in Z if 'err_apparent' in z['letter']]; zm = [z for z in Z if 'err_apparent' in z['mended']]; assert len(zm) == 16
reg = {(r['year'], r['month'], r['day']): r for r in sky}
def zdesc(rows, which):
    v = [z[which]['err_apparent'] for z in rows]; a = [abs(x) for x in v]; g = [reg[(z[which].get('year', z['year']), z['month'], z['day'])] for z in rows]; ap = [abs(z[which]['apart_greenwich']) for z in rows]
    return {'n': len(v), 'median_size': st.median(a), 'mean': st.mean(v), 'sd': st.stdev(v), 'above_nought': sum(x > 0 for x in v), 'within_30': sum(x <= 30 for x in a), 'regiomontanus_median_size_same_nights': st.median([abs(r['err_apparent']) for r in g]), 'regiomontanus_mean_same_nights': st.mean([r['err_apparent'] for r in g]),
            'apart_within_20': sum(x <= 20 for x in ap), 'apart_within_15': sum(x <= 15 for x in ap), 'apart': [z[which]['apart_greenwich'] for z in rows], 'zacuto_nearer_the_sky': sum(abs(z[which]['err_apparent']) < abs(r['err_apparent']) for z, r in zip(rows, g)),
            'mean_time_mean': st.mean([z[which]['err_mean'] for z in rows]), 'mean_time_sd': st.stdev([z[which]['err_mean'] for z in rows])}
S['zacuto'] = {'rows': len(Z), 'letter': zdesc(zl, 'letter'), 'mended': zdesc(zm, 'mended'), 'letter_no_eclipse': [[z['year'], z['month'], z['day']] for z in Z if 'err_apparent' not in z['letter']], 'feria_fits_printed_year': sum(z['feria_printed'] == z['feria_of_printed_date'] for z in Z), 'feria_fits_mended_year': sum(z['feria_printed'] == z['mended']['feria_of_date'] for z in Z)}
S['zacuto']['mended']['length_within_15'] = sum(abs(z['mended']['err_length']) <= 15 for z in zm); S['zacuto']['digits'] = [{'date': [z['mended']['year'], z['month'], z['day']], 'digits': z['digits'], 'sky_size_in_twelfths': 12 * z['mended']['magnitude']} for z in zm]
S['zacuto']['mended']['regiomontanus_less_zacuto_printed'] = [z['mended']['regiomontanus_less_zacuto_printed'] for z in zm]
json.dump(S, open('stats.json', 'w'), indent=1)
a = S['regiomontanus']['apparent']; m = S['regiomontanus']['mean_time']; L = S['regiomontanus']['length']; b = S['regiomontanus']['apparent_without_1520']; bm = S['regiomontanus']['mean_time_without_1520']
print("Regiomontanus: %d boxes of the Moon; %d have an eclipse of the dark shadow in the night named (not: %s)." % (len(R), len(sky), S['regiomontanus']['no_eclipse_in_the_named_night']))
print('  by the sundial: median size of error %.1f min; mean %+.1f; spread %.1f; %d of %d late; within 15 min: %d; within 30: %d; quartiles %+.1f and %+.1f; from %+.1f to %+.1f' % (a['median_size'], a['mean'], a['sd'], a['above_nought'], a['n'], a['within_15'], a['within_30'], a['q1'], a['q3'], a['least'], a['most']))
print('  in mean time:   median size %.1f; mean %+.1f; spread %.1f; %d late; within 15: %d; within 30: %d' % (m['median_size'], m['mean'], m['sd'], m['above_nought'], m['within_15'], m['within_30']))
print('  without 25 October 1520: by the sundial median size %.1f, mean %+.1f, spread %.1f, %d of %d late, within 15: %d, within 30: %d, quartiles %+.1f and %+.1f; in mean time median size %.1f, mean %+.1f, spread %.1f' % (b['median_size'], b['mean'], b['sd'], b['above_nought'], b['n'], b['within_15'], b['within_30'], b['q1'], b['q3'], bm['median_size'], bm['mean'], bm['sd']))
print('  lengths: within 15 min of the sky in %d of %d; median size of the difference %.1f; mean %+.1f' % (L['within_15'], L['n'], L['median_size'], L['mean']))
print('  kind (whole or part) as the sky in %d of %d; 1504: %+.1f by the sundial, in the middle half: %s; %d later than it, %d larger in size' % (S['regiomontanus']['kind_agrees'], len(sky), r04['err_apparent'], S['regiomontanus']['r1504']['in_middle_half'], S['regiomontanus']['r1504']['later_than_it'], S['regiomontanus']['r1504']['larger_in_size']))
print('  parts: ' + '; '.join('%d-%02d-%02d %d points printed, %.1f in the sky' % (*p['date'], p['points'], p['sky_points']) for p in S['regiomontanus']['parts']))
for w in ('letter', 'mended'):
    d = S['zacuto'][w]; print("Zacuto, %s: %d rows with a sky; median size of error %.1f; mean %+.1f; spread %.1f; %d late; within 30: %d; Regiomontanus on the same nights: median size %.1f, mean %+.1f; the two within 20 min of each other at Greenwich: %d (within 15: %d); Zacuto nearer the sky: %d" % (w, d['n'], d['median_size'], d['mean'], d['sd'], d['above_nought'], d['within_30'], d['regiomontanus_median_size_same_nights'], d['regiomontanus_mean_same_nights'], d['apart_within_20'], d['apart_within_15'], d['zacuto_nearer_the_sky']))
print('  Zacuto: the weekday printed fits the printed date in %d of 16 rows, the mended date in %d; lengths (mended) within 15 min: %d of 16' % (S['zacuto']['feria_fits_printed_year'], S['zacuto']['feria_fits_mended_year'], S['zacuto']['mended']['length_within_15']))
print('  Zacuto digits against the sky (twelfths of the Moon\'s width): ' + '; '.join('%d: %d / %.1f' % (x['date'][0], x['digits'], x['sky_size_in_twelfths']) for x in S['zacuto']['digits']))
