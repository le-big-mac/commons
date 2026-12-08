"""moon_window_look.py : the checker's own check (its report, Part D), counted again by my program.  The page's pair (60 and 600 kg/m^2) at
11,000 m/s from 120 km, at angles from 5.5 to 30 degrees below the horizontal, in the 1976 standard atmosphere and in the even air: each
one's greatest deceleration, and the heavy one's over the light one's, less one, in 100."""
import sys
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
even = E.exponential(1.225, 7200.0); first_std = first_even = None
print('angle | standard: light g, heavy g, heavy over light in 100 | even: light g, heavy g, in 100 | how they ended')
for ang in (5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 10.0, 12.0, 15.0, 20.0, 30.0):
    a, b = E.fly(11000.0, ang, 60.0), E.fly(11000.0, ang, 600.0); c, d = E.fly(11000.0, ang, 60.0, rho=even), E.fly(11000.0, ang, 600.0, rho=even); ps, pe = 100 * (b['peak'] / a['peak'] - 1), 100 * (d['peak'] / c['peak'] - 1)
    ends = sorted(set(x['why'] for x in (a, b, c, d)))
    print('%5.1f | %7.2f %7.2f %+7.1f | %7.2f %7.2f %+7.1f | %s' % (ang, a['peak'], b['peak'], ps, c['peak'], d['peak'], pe, '; '.join(ends)))
    print('FIG a%s_std %.7f\nFIG a%s_even %.7f\nFIG a%s_left %d' % (str(ang).replace('.', '_'), ps, str(ang).replace('.', '_'), pe, str(ang).replace('.', '_'), sum(1 for x in (a, b) if x['why'] == 'it left the atmosphere again')))
    if first_std is None and ps > 0: first_std = ang
    if first_even is None and pe > 0: first_even = ang
print('FIG first_angle_heavy_harder_std %s\nFIG first_angle_heavy_harder_even %s   (0 = at none of these angles)' % (first_std, first_even or 0))
