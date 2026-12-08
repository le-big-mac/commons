"""flat_rule_look.py : a look, not a sheet (made after both scores, and after I had tried five bodies by hand): from a low orbit (7,800 m/s,
1.5 degrees, with gravity and the Earth's curve, the 1976 standard atmosphere) how far does a rule of thumb go?  Chapman's report of 1958 has
the greatest deceleration of a flat entry go as the square root of (the planet's radius over the atmosphere's scale height).  So, for bodies
with B = 10^(k/10), k = 10 to 35: the greatest deceleration; the height where it comes; the density's own scale height THERE (over 250 m either
way); and the greatest deceleration times the square root of that scale height, which the rule would make the same for every body."""
import sys, math
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
rows = []
print('     B   greatest g   at km   T there   scale height there, km   g x sqrt(scale height in km)')
for k in range(10, 36):
    B = 10 ** (k / 10.0); r = E.fly(7800.0, 1.5, B); Hd = E.std76_scale(r['h_peak']) / 1000.0; rows.append((B, r['peak'], r['h_peak'] / 1000.0, Hd, r['peak'] * math.sqrt(Hd)))
    print('%7.1f   %8.4f   %6.2f   %7.2f   %8.3f   %10.4f' % (B, r['peak'], r['h_peak'] / 1000.0, E.std76_T(r['h_peak']), Hd, r['peak'] * math.sqrt(Hd)))
g = [x[1] for x in rows]; p = [x[4] for x in rows]; even = [E.fly(7800.0, 1.5, 10 ** (k / 10.0), rho=E.exponential())['peak'] for k in range(10, 36)]
print('FIG bodies %d' % len(rows))
print('FIG raw_spread_pct %.7f   (the greatest of the greatest decelerations over the smallest, less one, in 100: %.4f g and %.4f g)' % (100 * (max(g) / min(g) - 1), max(g), min(g)))
print('FIG rule_spread_pct %.7f   (the same for g x sqrt(scale height there): %.4f and %.4f)' % (100 * (max(p) / min(p) - 1), max(p), min(p)))
print('FIG even_spread_pct %.7f   (the same 26 bodies in air that thins evenly, 1.225 kg/m^3 and 7.2 km: %.4f g and %.4f g)' % (100 * (max(even) / min(even) - 1), max(even), min(even)))
print('FIG even_rule %.7f   (in the even air: g x sqrt(7.2), the middle of the two)' % ((max(even) + min(even)) / 2 * math.sqrt(7.2)))
