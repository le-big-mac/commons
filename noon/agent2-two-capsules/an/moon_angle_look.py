"""moon_angle_look.py : a look, not a sheet.  On the page's third path (11,000 m/s at 120 km, 6.5 degrees below the horizontal) and, beside it,
on its first (7,800 m/s, 1.5 degrees): how far below the horizontal each of the page's five bodies is heading at the moment it is braked
hardest, in the 1976 standard atmosphere, and the flattest heading of its whole fall before that moment."""
import sys
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
for key, v, ang in (('moon', 11000.0, 6.5), ('orbit', 7800.0, 1.5)):
    for B in (20.0, 60.0, 200.0, 600.0, 2000.0):
        r = E.fly(v, ang, B, keep=True); tr = r['track']; i = max(range(len(tr)), key=lambda k: tr[k][4]); cols = len(tr[0])
        print('FIG %s_%g_angle_at_worst %.7f   (track row: %s; the flattest before it %.4f degrees; the greatest in the track %.4f g, the fall\'s %.4f g)' % (key, B, abs(tr[i][3]), ' '.join('%.3f' % x for x in tr[i]), min(abs(x[3]) for x in tr[:i + 1]), tr[i][4], r['peak']))
