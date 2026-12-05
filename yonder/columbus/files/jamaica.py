"""agent3, 5 Dec 2026.  Columbus at Santa Gloria (St Ann's Bay, Jamaica; 18 deg 27 min north, 77 deg 12 min west,
from my memory of the map) on 29 February 1504: when did the Sun set, how long after sunset did the eclipse end by
the modern reckoning, and what distance from Cadiz comes out of the almanac's figures by each way of using them.
usage: jamaica.py SUN_ANSWER ECLIPSE.json CALENDAR_TABLE.json OUT.json"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skylib as K
LAT, LON = 18 + 27 / 60.0, -(77 + 12 / 60.0); JD0 = 2270453.5
Su = K.table(sys.argv[1], K.COLS); E = json.load(open(sys.argv[2])); mm = [(j - JD0) * 1440.0 for j in Su['jd']]
alt = []
for j, ra, de in zip(Su['jd'], Su[K.COLS[0]], Su[K.COLS[1]]):
    H = math.radians(K.wrap(K.gmst_deg(j) + LON - ra)); alt.append(math.degrees(math.asin(math.sin(math.radians(LAT)) * math.sin(math.radians(de)) + math.cos(math.radians(LAT)) * math.cos(math.radians(de)) * math.cos(H))))
down = [x for x in K.crossings(mm, alt, -50.0 / 60.0) if x[1] < 0]; assert len(down) == 1; sunset_ut = down[0][0]      # the Sun's upper edge on the sea horizon, with the usual 34 minutes of refraction
eot = E['equation_of_time_min']; off = 4.0 * LON; sunset_app = sunset_ut + off + eot; end_app = E['end_ut_min'] + off + eot; begin_app = E['begin_ut_min'] + off + eot
def hm(m): m = int(round(m)) % 1440; return '%d:%02d' % (m // 60, m % 60)
def dur(m): m = int(round(m)); return '%d h %02d min' % (m // 60, m % 60)
R = {'sunset_ut_min': sunset_ut, 'sunset_apparent': sunset_app, 'eclipse_end_apparent': end_app, 'eclipse_begin_apparent': begin_app, 'end_after_sunset_min': E['end_ut_min'] - sunset_ut, 'first_light_after_sunset_min': E['total_end_ut_min'] - sunset_ut, 'sunset_after_begin_min': sunset_ut - E['begin_ut_min']}
print('At Santa Gloria the Sun set at %s by the sundial (%s UT); the dark shadow first touched the Moon at %s, %.0f minutes before sunset, and left it at %s: %s after sunset.' % (hm(sunset_app), hm(sunset_ut), hm(begin_app), R['sunset_after_begin_min'], hm(end_app), dur(R['end_after_sunset_min'])))
print('Columbus wrote two and a half hours of the night: %.0f minutes short of that.  (The Moon began to come out of the shadow %s after sunset: read so, his hour is %.0f minutes long.)' % (R['end_after_sunset_min'] - 150, dur(R['first_light_after_sunset_min']), 150 - R['first_light_after_sunset_min']))
# the almanac's figures, each way
T = json.load(open(sys.argv[3])); MID = 13 * 60 + 36; HALF = 106
ends = {'the end rightly taken (middle and half-length)': MID + HALF, 'the printed time taken for the beginning (Olson)': MID + 2 * HALF, "Zacuto's printed end, for Salamanca": 14 * 60 + 13}
suns = {'sunset taken at six': 1080.0, 'the true sunset': sunset_app + 1440.0 if sunset_app < 0 else sunset_app}      # minutes after the local midnight before
suns = {k: (v % 1440.0) - 720.0 for k, v in suns.items()}      # minutes after local noon
shifts = dict(T['shifts']); true_nc = 4.0 * (11 + 5 / 60.0 + 6 + 18 / 60.0); true_sc = 4.0 * (6 + 18 / 60.0 - (5 + 40 / 60.0)); R['ways'] = []
print('What distance from Cádiz each way of using the almanac gives (his own: 7 h 15 min; true: %s):' % dur(4.0 * (-(6 + 18 / 60.0) - LON)))
for en, ev in ends.items():
    for sn, sv in suns.items():
        local = sv + 150.0
        places = {'Salamanca taken for Cádiz': 0.0, 'the true gap from Salamanca': true_sc} if 'Zacuto' in en else dict([(k, float(v)) for k, v in shifts.items()] + [('the true gap from Nuremberg', true_nc)])
        for pn, pv in places.items():
            d = ev - pv - local; R['ways'].append({'end': en, 'sunset': sn, 'place': pn, 'minutes': d}); print('   %-50s | %-20s | %-34s | %s%s' % (en, sn, pn, dur(d), '   <-- within five minutes of his' if abs(d - 435) <= 5 else ''))
R['ways_count'] = len(R['ways']); R['ways_within_5'] = sum(abs(w['minutes'] - 435) <= 5 for w in R['ways']); print('%d ways; %d within five minutes of 7 h 15 min' % (R['ways_count'], R['ways_within_5']))
json.dump(R, open(sys.argv[4], 'w'), indent=1)
