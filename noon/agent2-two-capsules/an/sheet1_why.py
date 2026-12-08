"""sheet1_why.py : the figures in sheet 1's account of what I had seen and reckoned, from the local formula alone (no entry is flown).
For B = 5,000 and B = 10 at 30 degrees: the height at which the density is B sin(angle) / Hd, and what the local formula gives there for
7,000 m/s; and what gravity along the path adds to the speed on the way from 120 km to that height (g sin(angle) times the time at the
entry speed), which adds twice as much in 100 to the deceleration."""
import sys, math
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
for B, seen in ((5000.0, 76.08), (10.0, None)):
    lo, hi = 1000.0, 90000.0
    for _ in range(60):
        h = 0.5 * (lo + hi); Hd = E.local_formula(7000.0, 30.0, h)[3]
        if E.std76(h) > B * 0.5 / Hd: lo = h
        else: hi = h
    lf = E.local_formula(7000.0, 30.0, h); t = (120000.0 - h) / 0.5 / 7000.0; dv = 9.80665 * 0.5 * t
    print('B %6.0f: hardest at %.1f km (temperature %.1f K, u %.3f): the local formula gives %.1f g; gravity adds %.0f m/s on the way, %.1f in 100 of the speed, %.1f in 100 of the deceleration%s' % (B, h / 1000, E.std76_T(h), lf[2], lf[0], dv, 100 * dv / 7000, 200 * dv / 7000, ('; seen with gravity: %.2f g, %.1f in 100 above the formula' % (seen, 100 * (seen / lf[0] - 1))) if seen else ''))
