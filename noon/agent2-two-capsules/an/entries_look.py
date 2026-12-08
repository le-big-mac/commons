"""entries_look.py : a look made AFTER sheet 1's score (no line of the sheet is about it): the same sweep of bodies on other entries.
For each entry (speed at 120 km, angle below the horizontal), with gravity and the Earth's curve, in the 1976 standard atmosphere, bodies
with B = 10^(k/10) kg/m^2, k = 10 to 35 (10 to 3,162): the gentlest body and the hardest braked (B, the height at which each brakes hardest,
the greatest deceleration), how many times the second is the first, and what the old formula gives with a scale height of 7.2 km.
Every figure is printed with seven places, so that what is made from this print-out is rounded once."""
import sys, math
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
print('entry (m/s, degrees)      gentlest: B, km, g        hardest: B, km, g       times    old formula (H = 7.2 km)   B = 60 and B = 600: g')
for v0, ang, what in ((7800.0, 0.5, 'from a low orbit, very flat'), (7800.0, 1.5, 'from a low orbit'), (7800.0, 3.0, 'from a low orbit, steeper'), (7000.0, 10.0, ''), (7000.0, 30.0, 'sheet 1\'s'), (7000.0, 90.0, 'straight down'), (11000.0, 6.5, 'from the Moon'), (12800.0, 8.2, 'from between the planets'), (2300.0, 40.0, 'a short hop')):
    rows = [(10 ** (k / 10.0), E.fly(v0, ang, 10 ** (k / 10.0))) for k in range(10, 36)]; rows = [(B, r) for B, r in rows if r['why'] != 'it left the atmosphere again']
    lo = min(rows, key=lambda x: x[1]['peak']); hi = max(rows, key=lambda x: x[1]['peak']); a60, a600 = E.fly(v0, ang, 60.0)['peak'], E.fly(v0, ang, 600.0)['peak']
    print('%6.0f %5.1f %-26s B %.7f at %.7f km: %.7f g   B %.7f at %.7f km: %.7f g   %.7f   %.7f g   %.7f and %.7f (%d bodies came down)' % (v0, ang, what, lo[0], lo[1]['h_peak'] / 1000, lo[1]['peak'], hi[0], hi[1]['h_peak'] / 1000, hi[1]['peak'], hi[1]['peak'] / lo[1]['peak'], E.formula(v0, ang, 7200.0), a60, a600, len(rows)))
