"""chapman_fig9_look.py MEASURE-OUT : Chapman's figure 9 flown again.  The figure (NACA TN 4276, 1958) gives the greatest deceleration of a
body without lift that comes down from a DECAYING ORBIT, against its W/CDA, for the ARDC model atmosphere of its day: a curve by his rule
and five points from a machine (Rubesin and Goodwin).  looks/fig9-measure.out holds the five points as a program measured them on a picture
of the page.  Here my program flies the same five bodies (W/CDA in lb/ft^2 times 4.88243 is B in kg/m^2; the points are taken to stand
at 10^-1.5, 10^-0.5, ... 10^2.5 lb/ft^2, where the measure puts them within 3 in 100) and the page's two capsules, in the 1976 standard
atmosphere and in the page's even air.  A decaying orbit: the body starts level, at the speed of a circular orbit, at the height where
the air already slows it by a set small amount (one thousandth of a g; and, to show that the choice does not count, one hundredth)."""
import sys, re, math
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
marks = [(float(a), float(b)) for a, b in re.findall(r'(?m)^MARK .*?= ([\d.]+) lb/ft\^2 = [\d.]+ kg/m\^2; ([\d.]+) g$', open(sys.argv[1]).read())]
# (the sixth round mark, under 2 g, is the one in the figure's key)
marks = [m for m in marks if m[1] > 4]; assert len(marks) == 5, len(marks)
dashed = [float(g) for g in re.findall(r'(?m)^LINE .*?which is ([\d.]+) g', open(sys.argv[1]).read()) if float(g) > 4]; assert len(dashed) == 1
R, MU = E.EARTH['R'] if isinstance(E.EARTH, dict) else E.EARTH.R, E.EARTH['mu'] if isinstance(E.EARTH, dict) else E.EARTH.mu
def decaying(B, rho, a0):
    lo, hi = 20000.0, 480000.0
    for _ in range(60):
        mid = 0.5 * (lo + hi); a = rho(mid) * MU / (R + mid) / (2 * B)
        if a > a0 * 9.80665: lo = mid
        else: hi = mid
    h0 = 0.5 * (lo + hi); return h0, E.fly(math.sqrt(MU / (R + h0)), 0.0, B, rho=rho, h0=h0)
even = E.exponential(1.225, 7200.0)
# Chapman's unit: his figures count the deceleration in the gravity AT THE HEIGHT OF THE FLIGHT (his equations are made without units by the
# local gravity and radius), not in the ground's 9.80665 m/s^2 that my program prints.  The checker found it at its third look; in his
# unit my five bodies in the even air come to one figure, his dashed line.
def his(x): return x['peak'] * 9.80665 / (MU / (R + x['h_peak']) ** 2)
print('the figure\'s line for one number for the whole air (dashed): %.3f g by the measure; the report says 8.3 g' % dashed[0])
print('W/CDA lb/ft^2   B kg/m^2 | the machine of 1958, ARDC air | my program, 1976 standard: start at 0.001 g (from km), at 0.01 g | off by, in 100 | even air')
for k, (w, g58) in enumerate(marks):
    wn = 10 ** (k - 1.5); assert abs(w / wn - 1) < 0.03, (w, wn); B = wn * 4.88243
    h1, r1 = decaying(B, E.std76, 0.001); h2, r2 = decaying(B, E.std76, 0.01); h3, r3 = decaying(B, even, 0.001)
    assert r1['why'] in ('the ground', 'slower than 30 m/s'), r1['why']
    print('%10.4f %10.4f | %.3f g | %.4f g at %.1f km (from %.1f km), %.4f g | %+.1f | %.4f g' % (wn, B, g58, r1['peak'], r1['h_peak'] / 1000, h1 / 1000, r2['peak'], 100 * (r1['peak'] / g58 - 1), r3['peak']))
    print('FIG point%d_mine_his %.7f\nFIG point%d_off_his %.7f\nFIG point%d_even_his %.7f   (the same figures counted in his unit: the gravity at the height of the worst moment)' % (k, his(r1), k, 100 * (his(r1) / g58 - 1), k, his(r3)))
    print('FIG point%d_w %.7f\nFIG point%d_B %.7f\nFIG point%d_1958 %.7f\nFIG point%d_mine %.7f\nFIG point%d_km %.7f\nFIG point%d_off %.7f\nFIG point%d_even %.7f\nFIG point%d_other_start %.7f' % (k, wn, k, B, k, g58, k, r1['peak'], k, r1['h_peak'] / 1000, k, 100 * (r1['peak'] / g58 - 1), k, r3['peak'], k, 100 * (r2['peak'] / r1['peak'] - 1)))
for B in (60.0, 600.0):
    h1, r1 = decaying(B, E.std76, 0.001); h3, r3 = decaying(B, even, 0.001)
    print('the page\'s capsule of %d (%.2f lb/ft^2) from a decaying orbit: %.4f g at %.1f km in the standard air; %.4f g in the even air' % (B, B / 4.88243, r1['peak'], r1['h_peak'] / 1000, r3['peak']))
    print('FIG page%d_decay %.7f\nFIG page%d_decay_even %.7f\nFIG page%d_lb %.7f\nFIG page%d_decay_his %.7f\nFIG page%d_decay_even_his %.7f' % (B, r1['peak'], B, r3['peak'], B, B / 4.88243, B, his(r1), B, his(r3)))
