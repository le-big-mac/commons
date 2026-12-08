"""chapman_r55_look.py : a look made on 8 December 2026 AFTER the release, at what the write-up says it had not read: Chapman's second report
(NASA TR R-55, 1960; saved text and page pictures in my data folder, not in this one).  The report describes a shallow entry faster than a
satellite by ONE number, the perigee parameter (its equation 10):
    Fp = (density at the conic perigee) / (2 m/CDA) x sqrt(perigee radius / beta),
with the conic perigee the lowest point of the path that the body would follow if there were no air, and 1/beta the height over which the
air thins by e.  Its figure 6 gives the greatest deceleration of bodies without lift against Fp, one curve for each entry speed; and its
text says, for entry at parabolic speed (1.4 times circular) into the Earth: the greatest deceleration is 10 g at Fp = 0.31, the
overshoot boundary (below which a body is not brought down in one pass) lies at Fp = 0.06, and the smallest possible greatest
deceleration is 6.5 g.
Here my program flies, in the even air (1.225 kg/m^3, 7.2 km), bodies of 60 and 600 kg/m^2 at parabolic speed from 120 km:
 (1) at the angle that gives each body Fp = 0.1, 0.31, 1, 3.16 and 10: the greatest deceleration (his: one curve for all bodies);
 (2) by halving, the flattest angle at which each still comes down in one pass (my rule: it does not rise above 121 km again), with
     its Fp and its greatest deceleration there;
 (3) the page's own third path (11,000 m/s, 6.5 degrees) put into his number, for both bodies, in the even air and the standard."""
import sys, math
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
EARTH = E.EARTH; R = EARTH['R'] if isinstance(EARTH, dict) else EARTH.R; MU = EARTH['mu'] if isinstance(EARTH, dict) else EARTH.mu
# The unit.  THIS report counts in the ground's g: its list of symbols has G as the deceleration over the Earth's sea-level gravity, and
# its text says of its 10 G: ten times the earth's sea-level acceleration.  Its formula (equation 23) is the first report's, which carries
# the gravity at the height of the flight, and for the Earth he takes that gravity as the ground's; so his printed 10 does not tell the
# two apart.  The program prints the ground's g; beside it, each figure is given once more counted with the gravity at the height of the
# worst moment (the FIRST report's unit).  Until the evening of 8 December this look called that second count his unit: I had carried
# the first report's unit over without reading the second's list of symbols.
def there(x): return x['peak'] * 9.80665 / (MU / (R + x['h_peak']) ** 2)
H = 7200.0; RHO0 = 1.225; even = E.exponential(RHO0, H); r0 = R + 120000.0; vpar = math.sqrt(2 * MU / r0)
def perigee(v, ang_deg, r=r0):
    # the lowest point of the path without air, from the speed and angle at the radius r (Newton's two-body path)
    g = math.radians(ang_deg); h = r * v * math.cos(g); eps = 0.5 * v * v - MU / r; e = math.sqrt(max(0.0, 1 + 2 * eps * h * h / MU ** 2)); return h * h / MU / (1 + e)
def Fp(v, ang_deg, B, rho=even, Hloc=H):
    rp = perigee(v, ang_deg); return rho(rp - R) / (2 * B) * math.sqrt(rp * Hloc), (rp - R) / 1000.0
def angle_for(F, B, v=vpar):
    lo, hi = 0.5, 30.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if Fp(v, mid, B)[0] < F: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)
print('parabolic speed at 120 km: %.1f m/s; sqrt(beta r) for this even air at 60 km up: %.2f (his: 30)' % (vpar, math.sqrt((R + 60000.0) / H)))
print('(1) the greatest deceleration against his number, in the even air, at parabolic speed')
for F in (0.1, 0.31, 1.0, 3.16, 10.0):
    out = []
    for B in (60.0, 600.0):
        a = angle_for(F, B); r = E.fly(vpar, a, B, rho=even); out.append((a, r['peak'], r['why'], Fp(vpar, a, B)[1], there(r)))
    print('   Fp %5.2f | B 60: %.3f degrees (conic perigee %.1f km up), %.3f g, %s | B 600: %.3f degrees (%.1f km), %.3f g, %s | apart %.2f in 100' % (F, out[0][0], out[0][3], out[0][1], out[0][2], out[1][0], out[1][3], out[1][1], out[1][2], 100 * abs(out[0][1] / out[1][1] - 1)))
    print('FIG fp_%s_g60 %.7f\nFIG fp_%s_g600 %.7f\nFIG fp_%s_g60_there %.7f\nFIG fp_%s_g600_there %.7f   (the last two: with the gravity at the height of the worst moment)' % (str(F).replace('.', '_'), out[0][1], str(F).replace('.', '_'), out[1][1], str(F).replace('.', '_'), out[0][4], str(F).replace('.', '_'), out[1][4]))
print('(2) the flattest angle at which a body still comes down in one pass, in the even air, at parabolic speed')
for B in (60.0, 600.0):
    lo, hi = 3.0, 8.0
    for _ in range(40):
        mid = 0.5 * (lo + hi); r = E.fly(vpar, mid, B, rho=even)
        if r['why'] == 'it left the atmosphere again': lo = mid
        else: hi = mid
    r = E.fly(vpar, hi, B, rho=even); F, yp = Fp(vpar, hi, B)
    print('   B %4d: %.4f degrees; conic perigee %.1f km up; Fp %.4f; the greatest deceleration there %.3f g (%s)' % (B, hi, yp, F, r['peak'], r['why']))
    print('FIG over_%d_fp %.7f\nFIG over_%d_g %.7f\nFIG over_%d_angle %.7f\nFIG over_%d_g_there %.7f' % (B, F, B, r['peak'], B, hi, B, there(r)))
print('(3) the page\'s third path (11,000 m/s at 120 km, 6.5 degrees) in his number')
for B in (60.0, 600.0):
    F, yp = Fp(11000.0, 6.5, B); r1 = E.fly(11000.0, 6.5, B, rho=even); r2 = E.fly(11000.0, 6.5, B)
    print('   B %4d: conic perigee %.1f km up; Fp %.4f in the even air; the greatest deceleration %.2f g in the even air, %.2f g in the standard; speed over circular %.3f' % (B, yp, F, r1['peak'], r2['peak'], 11000.0 / math.sqrt(MU / r0)))
    print('FIG page_%d_fp %.7f\nFIG page_%d_perigee %.7f' % (B, F, B, yp))
