"""checks.py : the entry program held against things known beforehand.
 (a) A straight path (no gravity, no curve) in an exponential atmosphere: the greatest deceleration should be the old formula's,
     v^2 sin(angle) / (2 e H), whatever the body, and come where the speed has fallen to v / sqrt(e).
 (b) No air: a pass through the top of the atmosphere should keep its energy and its angular momentum and leave as it came.
 (c) The steps: the same entries with steps half and a quarter as long.
 (d) A flat entry at the speed of a low orbit: the greatest deceleration should be nearly the same for light and heavy bodies and for
     all small angles (Chapman's result is some 8 g for the Earth).
 (e) The standard atmosphere's density at the heights where its layers begin, and where the formulas hand over to the table (86 km)."""
import sys, math
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
bad = 0
print('(a) a straight path in an exponential atmosphere (density 1.225 at the ground, scale height H)')
for v0, ang, H in ((7000.0, 30.0, 7200.0), (11000.0, 90.0, 7200.0), (3000.0, 10.0, 6000.0), (7800.0, 2.0, 8000.0)):
    f = E.formula(v0, ang, H); row = []
    for B in (10.0, 100.0, 1000.0):
        a = E.fly(v0, ang, B, rho=E.exponential(1.225, H), gravity=False, h0=150000.0); row.append('B %5.0f: %.4f g at %5.1f km, speed there %.4f of the first' % (B, a['peak'], a['h_peak'] / 1000, a['v_peak'] / v0)); bad += abs(a['peak'] / f - 1) > 2e-3 or abs(a['v_peak'] / v0 - math.exp(-0.5)) > 0.01
    print('   %5.0f m/s, %2.0f degrees, H %4.0f m: formula %.4f g, speed there %.4f | %s' % (v0, ang, H, f, math.exp(-0.5), ' | '.join(row)))
print('(b) no air: 8,200 m/s at 120 km, 1 degree below the horizontal (a path whose lowest point is above the ground)')
a = E.fly(8200.0, 1.0, 100.0, rho=lambda h: 0.0, keep=True); tr = a['track']; R, mu = E.EARTH['R'], E.EARTH['mu']
en = [0.5 * v * v - mu / (R + h) for (_, h, v, _, _) in tr]; am = [(R + h) * v * math.cos(math.radians(g)) for (_, h, v, g, _) in tr]
print('   ended because: %s, after %.0f s, at %.1f km with %.3f m/s; lowest %.3f km; energy changed by %.2e of itself, angular momentum by %.2e' % (a['why'], a['t_end'], a['h_end'] / 1000, a['v_end'], min(h for (_, h, _, _, _) in tr) / 1000, (max(en) - min(en)) / abs(en[0]), (max(am) - min(am)) / am[0]))
bad += (max(en) - min(en)) / abs(en[0]) > 1e-7 or (max(am) - min(am)) / am[0] > 1e-7 or a['why'] != 'it left the atmosphere again'
print('(c) the steps, in the standard atmosphere: the greatest deceleration with the steps as they are, half and a quarter as long')
for v0, ang, B in ((7800.0, 1.5, 400.0), (7000.0, 30.0, 5000.0), (11000.0, 8.0, 60.0), (2300.0, 40.0, 300.0)):
    p = [E.fly(v0, ang, B, acc=k)['peak'] for k in (1.0, 0.5, 0.25)]; print('   %5.0f m/s, %4.1f degrees, B %4.0f: %.5f  %.5f  %.5f g' % (v0, ang, B, p[0], p[1], p[2])); bad += abs(p[0] / p[2] - 1) > 5e-4
print('(d) a flat entry at 7,800 m/s from 120 km in the standard atmosphere')
for ang in (0.1, 0.5, 1.0, 2.0):
    print('   %.1f degrees: ' % ang + '; '.join('B %4.0f: %.2f g at %.1f km' % (B, a['peak'], a['h_peak'] / 1000) for B in (20.0, 100.0, 500.0, 2000.0) for a in [E.fly(7800.0, ang, B)]))
print('(e) the standard atmosphere: density in kg/m^3')
print('   ' + '; '.join('%g km %.4e' % (z, E.std76(z * 1000.0)) for z in (0, 11, 20, 32, 47, 51, 71, 80, 86, 86.001, 90, 100, 120)))
bad += abs(E.std76(86000.0) / E.std76(86001.0) - 1) > 1e-3
print('CHECKS: %d things amiss' % bad)
