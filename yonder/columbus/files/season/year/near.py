"""agent3, 5 Dec 2026.  Which new and full Moons of 1498 came near an eclipse in the sky, though the Calendar
foretells none for the year: for each Moon the Moon's distance from the ecliptic (its latitude, from NASA/JPL's
answers in ephem/) at the sky's own new or full Moon, and the left-over of the count (year.json) for those within
about a degree (1.05, which takes in the five that the reader named) against the rest.  A check that the reader of the section named and made first.
usage: near.py YEAR.json SKY.json EPHEMDIR OUT.json"""
import sys, os, json, statistics as st
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import skylib as K
Y = {o['key']: o for o in json.load(open(sys.argv[1]))['rows']}; S = {o['key']: o for o in json.load(open(sys.argv[2]))['rows']}; out = []
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
for key, s in S.items():
    M = K.table(os.path.join(sys.argv[3], key, 'moon', 'answer.txt'), ['ObsEcLon', 'ObsEcLat']); y, m, d = [int(v) for v in key.split('-')]
    noon1 = jdn(y, m, d) + (-4.0 * (11 + 5 / 60.0) - s['eot']) / 1440.0; jd = noon1 + s['sky'] / 1440.0; i = int((jd - M['jd'][0]) * 1440.0); f = (jd - M['jd'][i]) * 1440.0; lat = M['ObsEcLat'][i] + f * (M['ObsEcLat'][i + 1] - M['ObsEcLat'][i])
    out.append({'key': key, 'kind': s['kind'], 'moon_latitude_deg': lat, 'left': Y[key]['left']})
near = [o for o in out if abs(o['moon_latitude_deg']) < 1.05]; rest = [o for o in out if abs(o['moon_latitude_deg']) >= 1.05 and o['key'] != '1498-05-20']
res = {'rows': out, 'within_a_degree': [o['key'] for o in near], 'left_near_mean': st.mean(o['left'] for o in near), 'left_rest_mean_without_20_may': st.mean(o['left'] for o in rest), 'n_near': len(near), 'n_rest': len(rest), 'nearest': min(out, key=lambda o: abs(o['moon_latitude_deg']))}
json.dump(res, open(sys.argv[4], 'w'), indent=1)
for o in sorted(out, key=lambda o: abs(o['moon_latitude_deg']))[:8]: print('  %s  %-11s  the Moon %+.2f degrees from the ecliptic   left-over %+.1f' % (o['key'], o['kind'], o['moon_latitude_deg'], o['left']))
print('within about a degree (1.05) of the ecliptic: %d Moons (%s); their left-overs: mean %+.1f; the other %d (without the new Moon of 20 May): mean %+.1f' % (len(near), ', '.join(o['key'] for o in near), res['left_near_mean'], len(rest), res['left_rest_mean_without_20_may']))
