"""page_pair_look.py : the figures of the page's first question, by sim/entry.py.  Two capsules on one path from a low orbit (7,800 m/s at
120 km, 1.5 degrees below the horizontal), ballistic coefficients 60 and 600 kg/m^2: the greatest deceleration, the height at which it
comes and the air's temperature there, in the 1976 standard atmosphere and in an exponential one (1.225 kg/m^3 at the ground, a scale
height of 7.2 km); then the same pair on the page's two other paths, and the page's other bodies on the first path.
A PAIR line: path, air, B, the greatest deceleration in g, its height in km, the standard's temperature at that height in kelvin (of no meaning
in the even air, which is at one temperature), how the fall ended, and the height in km at which the program left it."""
import sys
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
PATHS = (('orbit', 7800.0, 1.5, 'from a low orbit'), ('steep', 7000.0, 30.0, 'steep, as a warhead'), ('moon', 11000.0, 6.5, 'from the Moon'))
BODIES = (20.0, 60.0, 200.0, 600.0, 2000.0)
for key, v, ang, what in PATHS:
    for air, rho in (('standard', E.std76), ('even', E.exponential(1.225, 7200.0))):
        for B in BODIES:
            r = E.fly(v, ang, B, rho=rho); print('PAIR %s %s %g %.7f %.7f %.7f %s %.7f' % (key, air, B, r['peak'], r['h_peak'] / 1000, E.std76_T(r['h_peak']), r['why'].replace(' ', '_'), r['h_end'] / 1000))
    a, b = E.fly(v, ang, 60.0)['peak'], E.fly(v, ang, 600.0)['peak']; c, d = E.fly(v, ang, 60.0, rho=E.exponential(1.225, 7200.0))['peak'], E.fly(v, ang, 600.0, rho=E.exponential(1.225, 7200.0))['peak']
    print('%s (%s): B 60 and B 600 in the standard atmosphere %.2f and %.2f g (the heavy one %+.1f in 100); in the even one %.2f and %.2f g (%+.1f in 100)' % (key, what, a, b, 100 * (b / a - 1), c, d, 100 * (d / c - 1)))
