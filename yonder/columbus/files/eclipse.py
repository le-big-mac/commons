"""agent3, 5 Dec 2026.  The eclipse of the Moon of 29 February / 1 March 1504 (Julian calendar), reckoned from
NASA/JPL's places of the Sun and the Moon with the routines of the Poor Richard study (skylib.py, a copy of
richardsky.py): the first and last touching of the Earth's dark shadow, the beginning and end of the whole
Moon's being in it, the middle, the size.  Times in Universal Time, then as local mean and local apparent
(sundial) time on four meridians.  Longitudes are from my memory and are said so.
usage: eclipse.py SUN_ANSWER MOON_ANSWER OUT.json"""
import sys, json, math
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import skylib as K
JD0 = 2270453.5      # 1504 March 1, 0 h UT (Julian calendar); the fetched rows begin at 2270453.25 = 29 February 18 h
R = K.lunar(sys.argv[1], sys.argv[2], JD0); Su = K.table(sys.argv[1], K.COLS); Mn = K.table(sys.argv[2], K.COLS); assert Su['jd'][0] == 2270453.25 and Su['stamp'][0].strip().startswith('1504-Feb-29 18:00')
mm = [(j - JD0) * 1440.0 for j in Su['jd']]; dist = [3600.0 * K.sep((a + 180.0) % 360.0, -b, c, e) for a, b, c, e in zip(Su[K.COLS[0]], Su[K.COLS[1]], Mn[K.COLS[0]], Mn[K.COLS[1]])]
inner = K.crossings(mm, dist, R['umbra_arcsec'] - R['moon_half_width_arcsec']); assert len(inner) == 2; R['total_begin_ut_min'], R['total_end_ut_min'] = inner[0][0], inner[1][0]
def hm(m): m = round(m); d = m // 1440; return '%s%d:%02d' % ('' if d == 0 else ('the day before, ' if d < 0 else 'the day after, '), m % 1440 // 60, m % 60)
print('The eclipse of 1504 March 1 (Julian), by JPL\'s places and my reckoning of the dark shadow; Universal Time, counted from 0 h of 1 March:')
for k, lab in (('begin_ut_min', 'first touching of the dark shadow'), ('total_begin_ut_min', 'the whole Moon in the dark shadow'), ('middle_ut_min', 'the middle'), ('total_end_ut_min', 'the Moon begins to leave'), ('end_ut_min', 'last touching')): print('   %-36s %s UT (%.1f min)' % (lab, hm(R[k]), R[k]))
print('   length from first to last touching: %.0f min; wholly dark for %.0f min; size %.3f of the Moon\'s width (%.1f digits); equation of time %+.1f min (apparent less mean)' % (R['duration_min'], R['total_end_ut_min'] - R['total_begin_ut_min'], R['magnitude'], 12 * R['magnitude'], R['equation_of_time_min']))
PLACES = {'Nuremberg': 11 + 5 / 60.0, 'Salamanca': -(5 + 40 / 60.0), 'Cadiz': -(6 + 18 / 60.0), 'Jamaica, St Ann\'s Bay': -(77 + 12 / 60.0)}; R['places'] = {}
for name, lon in PLACES.items():
    off = 4.0 * lon; eo = R['equation_of_time_min']; R['places'][name] = {'longitude_deg_east': lon, 'mean': {k: R[k] + off for k in ('begin_ut_min', 'total_begin_ut_min', 'middle_ut_min', 'total_end_ut_min', 'end_ut_min')}, 'apparent': {k: R[k] + off + eo for k in ('begin_ut_min', 'total_begin_ut_min', 'middle_ut_min', 'total_end_ut_min', 'end_ut_min')}}
    a = R['places'][name]['apparent']; print('   %-22s (%+.2f° east) by the sundial: begins %s, wholly dark %s, middle %s, leaving %s, ends %s' % (name, lon, hm(a['begin_ut_min']), hm(a['total_begin_ut_min']), hm(a['middle_ut_min']), hm(a['total_end_ut_min']), hm(a['end_ut_min'])))
R['cadiz_to_jamaica_hours'] = (PLACES['Cadiz'] - PLACES['Jamaica, St Ann\'s Bay']) / 15.0; print('   Cadiz to Jamaica (St Ann\'s Bay): %.2f h of time' % R['cadiz_to_jamaica_hours'])
json.dump(R, open(sys.argv[3], 'w'), indent=1)
