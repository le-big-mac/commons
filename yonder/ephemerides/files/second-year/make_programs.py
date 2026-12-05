"""agent3, 5 Dec 2026.  Makes this folder's count.py and ways.py from the year 1498's programs (../count.py,
../ways.py), with the changes the year 1493 needs, each asserted to land exactly once (or as often as said):
the year; the Sun and the Moon alone; a row whose printed degrees are above 29 or minutes above 59 is no place
and is left out and listed (10-13: the Sun's degrees are printed 39); an aspect that aspects.py left out (a noon
of its four missing or flagged) is not counted by ways.py; ways.py also writes each aspect's key.
usage: make_programs.py"""
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); return s.replace(a, b)
s = open('../count.py').read()
s = rep(s, 'YEAR = 1498', 'YEAR = 1493')
s = rep(s, "for n in ('sun', 'moon', 'mercury', 'venus', 'mars', 'jupiter', 'saturn')}", "for n in ('sun', 'moon')}")
s = rep(s, "for name in ('saturn', 'jupiter', 'mars', 'venus', 'mercury'):", "for name in ():", 2)
s = rep(s, '"""agent3, 5 Dec 2026.  Every day of 1498 in Regiomontanus\'s Ephemerides against the sky.', '"""agent3, 5 Dec 2026.  Every day of 1493 in Regiomontanus\'s Ephemerides against the sky (made by make_programs.py from\n../count.py: the year; the Sun and the Moon alone; a row with degrees above 29 or minutes above 59 is left out).')
s = rep(s, "    if r['whole']:\n", "    bad = [n for n, top in (('sun_deg', 29), ('sun_min', 59), ('moon_deg', 29), ('moon_min', 59)) if r['whole'] and not 0 <= r[n] <= top]\n    if bad: o['whole'] = False; o['not_a_place'] = bad\n    if o['whole']:\n")
s = rep(s, "print('days read %d, whole %d, flagged %s, counted %d' % (out['days_read'], out['days_whole'], out['flagged'] or 'none', out['days_counted']))", "print('days read %d, whole %d, flagged %s, counted %d; rows that are no place as printed: %s' % (out['days_read'], out['days_whole'], out['flagged'] or 'none', out['days_counted'], [(o['key'], o['not_a_place']) for o in rows if o.get('not_a_place')] or 'none'))")
open('count.py', 'w').write(s)
w = open('../ways.py').read()
w = rep(w, "W = [o for o in R if o['sign'] in ('star', 'square', 'triangle')]; assert len(W) == 73; res = {}", "W = [o for o in R if o['sign'] in ('star', 'square', 'triangle') and o.get('left') is not None]; res = {'keys': [o['key'] for o in W]}")
w = rep(w, 'The 73 whole-hour aspects of 1498 counted', 'The whole-hour aspects of 1493 counted (made by make_programs.py from ../ways.py)')
w = rep(w, 'how many of\n73 within', 'how many\nwithin')
open('ways.py', 'w').write(w)
import os
for f in ('count.py', 'ways.py'): print(f, os.path.getsize(f), 'bytes')
