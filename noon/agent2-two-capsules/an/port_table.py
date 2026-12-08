"""port_table.py : a table of entries flown by sim/entry.py, for the page's core to be held against (page/test-port.js).
Each line: speed, angle, B, the atmosphere ("std" or the scale height of an exponential one), gravity (1 or 0), then the greatest
deceleration, its height, the speed there and the speed at the end, printed with 17 figures.  Then lines that begin
with D: a height in metres, the standard atmosphere's density there and its temperature (which is the 86 km value above 86 km)."""
import sys
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
print('# v0 angle B atmosphere gravity | peak h_peak v_peak v_end')
for v0, ang, B, atm, grav in ((7000, 30, 10, 'std', 1), (7000, 30, 1000, 'std', 1), (7000, 30, 100, 'std', 0), (7800, 1.5, 400, 'std', 1), (7800, 0.5, 60, 'std', 1), (11000, 8, 60, 'std', 1), (2300, 40, 300, 'std', 1),
                              (7000, 30, 30000, 'std', 1), (7000, 30, 0.1, 'std', 0), (7000, 30, 100, '7200', 0), (7800, 2, 500, '7200', 1), (12800, 8.2, 60, 'std', 1), (6000, 90, 3000, 'std', 1), (7900, 0.1, 2000, 'std', 1)):
    r = E.fly(float(v0), float(ang), float(B), rho=E.std76 if atm == 'std' else E.exponential(1.225, float(atm)), gravity=bool(grav))
    print('%s %s %s %s %d %.17g %.17g %.17g %.17g' % (v0, ang, B, atm, grav, r['peak'], r['h_peak'], r['v_peak'], r['v_end']))
for z in (0, 5000, 11000, 11020, 20000, 32000, 47000, 47400, 51000, 71000, 80000, 86000, 86001, 90000, 100000, 123456, 250000, 600000):
    print('D %d %.17g %.17g' % (z, E.std76(float(z)), E.std76_T(float(z))))
