"""chapman_fig20_look.py MEASURE-OUT : Chapman's figure 20(a) flown again (a look made on 8 December 2026, after the first release).  The
figure (NACA TN 4276, 1958) gives the greatest deceleration of bodies without lift that enter his even air at the speed of a circular
orbit, against the angle at which they enter: one curve for all bodies.  looks/fig20-measure.out holds that curve as a program followed
it on a picture of the page.  Here my program flies the page's two bodies (60 and 600 kg/m^2) in the page's even air (1.225 kg/m^3,
7.2 km) from 120 km, at the speed of a circular orbit there, at the same angles; and, for the page's own first path, at 7,800 m/s and
1.5 degrees.  (His figure names its speed as 26,000 feet a second, which is the circular speed of his units, near the ground; 120 km up
that many feet a second is faster than a circular orbit, and I tried it once by mistake: the flattest entry then skips out.)"""
import sys, re, math
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
EARTH = E.EARTH; R = EARTH['R'] if isinstance(EARTH, dict) else EARTH.R; MU = EARTH['mu'] if isinstance(EARTH, dict) else EARTH.mu
curve = dict((float(a), float(b)) for a, b in re.findall(r'(?m)^CURVE ([\d.]+) ([\d.]+)', open(sys.argv[1]).read())); assert len(curve) == 16, len(curve)
# Chapman's unit: his figures count the deceleration in the gravity AT THE HEIGHT OF THE FLIGHT (his equations are made without units by the
# local gravity and radius), not in the ground's 9.80665 m/s^2 that my program prints.  The checker found it at its third look; in his
# unit my five bodies in the even air come to one figure, his dashed line.
def his(x): return x['peak'] * 9.80665 / (MU / (R + x['h_peak']) ** 2)
even = E.exponential(1.225, 7200.0); vc = math.sqrt(MU / (R + 120000.0)); far = 0.0; allh = []
print('the speed of a circular orbit at 120 km: %.1f m/s' % vc)
print('angle, degrees | his curve, g (measured) | my program: B 60, B 600, g | B 60 off his curve, in 100')
for ang in sorted(curve):
    ra, rb = E.fly(vc, ang, 60.0, rho=even), E.fly(vc, ang, 600.0, rho=even); a, b = ra['peak'], rb['peak']; off = 100 * (a / curve[ang] - 1); far = max(far, abs(off)); allh += [100 * (his(ra) / curve[ang] - 1), 100 * (his(rb) / curve[ang] - 1)]
    print('FIG a%s_60_his %.7f\nFIG a%s_600_his %.7f' % (('%.2f' % ang).replace('.', '_'), his(ra), ('%.2f' % ang).replace('.', '_'), his(rb)))
    print('   %.2f | %.3f | %.3f  %.3f | %+.1f' % (ang, curve[ang], a, b, off)); print('FIG a%s_his %.7f\nFIG a%s_60 %.7f\nFIG a%s_600 %.7f' % (('%.2f' % ang).replace('.', '_'), curve[ang], ('%.2f' % ang).replace('.', '_'), a, ('%.2f' % ang).replace('.', '_'), b))
print('FIG farthest_pct %.7f   (the farthest of the sixteen from his curve, in 100; the body of 60, in the ground\'s g)' % far)
print('FIG his_lowest_pct %.7f\nFIG his_highest_pct %.7f   (both bodies at the sixteen angles, counted in his unit: from so far below his curve to so far above it, in 100)' % (min(allh), max(allh)))
print('FIG nearest_pct %.7f' % min(abs(100 * (E.fly(vc, a_, 60.0, rho=even)["peak"] / curve[a_] - 1)) for a_ in curve))
print('FIG page_60 %.7f\nFIG page_600 %.7f\nFIG his_1_5 %.7f' % (E.fly(7800.0, 1.5, 60.0, rho=even)['peak'], E.fly(7800.0, 1.5, 600.0, rho=even)['peak'], curve[1.5]))
a, b = E.fly(7800.0, 1.5, 60.0, rho=even)['peak'], E.fly(7800.0, 1.5, 600.0, rho=even)['peak']
print('the page\'s first path in the even air (7,800 m/s, 1.5 degrees): %.3f and %.3f g; his curve at 1.5 degrees: %.3f g' % (a, b, curve[1.5]))
