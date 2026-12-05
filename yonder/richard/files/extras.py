"""agent3, 5 Dec 2026.  Figures for the account that are not on the sealed sheet (reckoned after the scoring):
  - each body's cells with the printed number read as the NEAREST whole degree at noon in Philadelphia (the
    reading the Sun's column fits: sun_convention.py), from compare.json's cells;
  - how high the Sun stood at Philadelphia when Mercury left it, and how long after sunrise;
  - Delisle's forecast (Paris times, from his letter in the Philosophical Transactions) carried to Philadelphia;
  - the egress seen at Antigua (Shervington's letter) beside the modern reckoning for his own longitude.
usage: extras.py"""
import sys, os, json, math, statistics
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H)
import richardsky as K
C = json.load(open(H + 'compare.json')); M = C['mercury']['modern']; out = {}
print('PLACES, the printed number read as the nearest whole degree (modern less printed, degrees)')
out['nearest'] = {}
for b in ('sun', 'saturn', 'jupiter', 'mars', 'venus', 'mercury'):
    d = [c['modern_less_mid'] + 0.5 for c in C['cells'] if c['body'] == b]; S = {'cells': len(d), 'right': sum(-0.5 <= x < 0.5 for x in d), 'within_1': sum(abs(x) <= 1 for x in d), 'within_2': sum(abs(x) <= 2 for x in d), 'mean': statistics.mean(d), 'rms': math.sqrt(statistics.mean(x * x for x in d)), 'largest': max(d, key=abs), 'values': [round(x, 4) for x in d]}
    out['nearest'][b] = S; print('  %-8s cells %2d | right %2d | within one degree %2d | within two %2d | mean %+.2f | r.m.s. %.2f | largest %+.2f' % (b, S['cells'], S['right'], S['within_1'], S['within_2'], S['mean'], S['rms'], S['largest']))
tot = sum(S['cells'] for S in out['nearest'].values()); rt = sum(S['right'] for S in out['nearest'].values()); w1 = sum(S['within_1'] for S in out['nearest'].values()); print('  all six: right %d of %d; within one degree %d' % (rt, tot, w1)); out['nearest_all'] = {'cells': tot, 'right': rt, 'within_1': w1}
# the Sun's height at Philadelphia at the modern touchings (apparent time; latitude 39.95; refraction by Saemundsson's formula)
lat = 39.95; dec = C['mercury']['sunrise']['declination']; eot = M['equation_of_time_min']; PH = 300.6
def height(app_min): Hh = math.radians((app_min - 720.0) / 4.0); return math.degrees(math.asin(math.sin(math.radians(lat)) * math.sin(math.radians(dec)) + math.cos(math.radians(lat)) * math.cos(math.radians(dec)) * math.cos(Hh)))
def lifted(h): return h + 1.02 / math.tan(math.radians(h + 10.3 / (h + 5.11))) / 60.0
rise = C['mercury']['sunrise']['upper_edge_refracted_min']; out['philadelphia'] = {'sunrise_upper_edge_min': rise, 'sunrise_centre_true_horizon_min': C['mercury']['sunrise']['centre_no_refraction_min']}
for k, lab in (('egress_inner_ut_min', 'Mercury\'s whole disc last inside the Sun'), ('egress_ut_min', 'last touching')):
    t = M[k] - PH + eot; h = height(t); out['philadelphia'][k] = {'apparent_min': t, 'minutes_after_sunrise': t - rise, 'sun_height_deg': h, 'sun_height_refracted_deg': lifted(h)}
    print('PHILADELPHIA: %s at %s apparent time, %.0f min after the Sun\'s upper edge rose (%s); the Sun\'s centre then %.1f° up (%.1f° as seen, with refraction)' % (lab, K.hms(t), t - rise, K.hm(rise), h, lifted(h)))
alm = C['mercury']['almanac']; print('              the almanac: off the disc at %s, %.0f min after its sunrise of %s' % (K.hm(alm['egress_min']), alm['egress_min'] - alm['sunrise_min'], K.hm(alm['sunrise_min'])))
# Delisle's forecast: Paris apparent time 2h 44m and 10h 37m of the morning; Paris 9 min 21 s east of Greenwich
PARIS = 9 + 21 / 60.0; d_in = 2 * 60 + 44 - PARIS - PH; d_out = 10 * 60 + 37 - PARIS - PH; ny = 5 * 60 + 32
out['delisle'] = {'ingress_phila_min': d_in, 'egress_phila_min': d_out, 'egress_less_modern_min': d_out - (M['egress_ut_min'] - PH + eot), 'new_york_printed_min': ny, 'new_york_modern_min': M['egress_ut_min'] - (4 * 60 + 56.1) + eot}
print('DELISLE (Halley\'s tables as he corrected them): on the Sun from 2:44 to 10:37 in the morning at Paris; carried to Philadelphia (apparent time) %s to %s: %+.0f min from the modern last touching. His own figure for New York, 5:32; the modern there (74° 01′ west) %s' % (K.hm(d_in), K.hm(d_out), out['delisle']['egress_less_modern_min'], K.hm(out['delisle']['new_york_modern_min'])))
# Antigua: Shervington's "True apparent time of Mercs. exit here, 6 6 32"; "Lon. by estimation 61 deg 45 min W. from London"; St Paul's is 23 s of time west of Greenwich
obs = 6 * 60 + 6 + 32 / 60.0; lon_min = (61 + 45 / 60.0) * 4 + 23 / 60.0; mod = M['egress_ut_min'] - lon_min + eot
out['antigua'] = {'observed_apparent_min': obs, 'modern_apparent_min_at_his_longitude': mod, 'observed_less_modern_min': obs - mod}
print('ANTIGUA: seen to leave at 6:06:32 apparent time; the modern last touching for his own longitude (61° 45′ west of London, "by estimation") %s: seen %+.1f min from it' % (K.hms(mod), obs - mod))
json.dump(out, open(H + 'extras.json', 'w'), indent=1)
