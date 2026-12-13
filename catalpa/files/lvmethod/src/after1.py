# after1.py: LOOKED AT AFTER the sheet's run (nothing here was predicted). His own printed orbit in the first-power
# model: how well does it fit his figures there, with his mass and with the best mass, beside exact gravity for the same
# orbit; and the best first-power answers near Neptune's side of the sky, hold by hold.
import numpy as np, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from first import *
if __name__ == '__main__':
    kind = sys.argv[1] if len(sys.argv) > 1 else 'hiswts'; set_truth_real(); f = open(os.path.expanduser(f'~/lvmethod/out/after1-{kind}.out'), 'w')
    def out(s=''): f.write(s + '\n'); f.flush(); print(s, flush=True)
    S, y = his_watch(kind, figures=True); F = First(S); v = S.proj(S.w * y); ne = S.nearly; n = np.array([q['nobs'] for q in S.rows])
    a_, e_, w_, lam_, mN = lv_planet(S); C = F.cols(a_, lam_); u = C[:, 0] + e_ * (np.cos(w_) * C[:, 1] + np.sin(w_) * C[:, 2]); kb = float(u @ v) / float(u @ u)
    xe = model(S, a_, e_, w_, lam_, 1.0)[0]; xe_m = model(S, a_, e_, w_, lam_, mN)[0]; kbe = float(xe @ v) / float(xe @ xe)
    def left(res): lo = res / S.w; return np.sqrt((lo[:ne] ** 2).mean()), np.sqrt((lo[ne:] ** 2 * n[ne:]).mean())
    out(f'His printed orbit (a {a_}, e {e_}, perihelion {np.degrees(w_) % 360:.1f} and mean longitude at 1800 {np.degrees(lam_) % 360:.1f} of the equinox of J2000, mass {mN:.2f} Neptunes) against his figures, the watch "{kind}" (chi-square with no planet {float(v @ v):.0f}):')
    for name, res in (('first power, his mass', v - mN * u), (f'first power, the best mass ({kb:.2f})', v - kb * u), ('exact gravity, his mass', v - xe_m), (f'exact gravity, the best mass ({kbe:.2f}; the pull taken as proportional to the mass)', v - kbe * xe)):
        le, lm = left(res); out(f'  {name}: chi-square {float(res @ res):.0f}; left, root mean square: early rows {le:.1f}, modern (as one observation) {lm:.1f} seconds')
    out(f'  the first-power pull and the exact pull of that orbit, both at one Neptune mass, as fitted figures: they differ by {np.sqrt(((u - xe) ** 2).mean()):.2f} (root mean square, in units of a row\'s error) where the exact pull itself is {np.sqrt((xe ** 2).mean()):.2f}')
    # the first-power answers on Neptune's side of the sky (within 60 degrees of it), hold by hold
    out(); out('The best first-power answers with the planet within 60 degrees of Neptune in 1847 (by its ellipse), at his distance:')
    lam_true = None
    for cap in (None, 0.30, 0.20, 0.15, 0.1076, 0.05, 0.0):
        best = None
        for l in np.radians(np.arange(0.0, 360.0, 1.0)):
            if cap == 0.0:
                C = F.cols(A := a_, l); mm = float(C[:, 0] @ v) / float(C[:, 0] @ C[:, 0]); r = (float(((v - mm * C[:, 0]) ** 2).sum()), mm, 0.0, 0.0) if mm > 0 else (np.inf, 0, 0, 0)
            else: r = F.at(v, a_, l, cap)
            if not np.isfinite(r[0]): continue
            d = dict(a=a_, lam=float(l), chi2=r[0], m=r[1], e=r[2], w=r[3]); p2 = F.place(d, exact=False)[0]
            if abs(p2) <= 60 and (best is None or d['chi2'] < best[0]['chi2']): best = (d, p2)
        d, p2 = best; pe = F.place(d)[1]
        out(f"  e {'free' if cap is None else ('to %.2f' % cap if cap not in (0.1076, 0.0) else ('to 0.1076' if cap else 'a circle'))}: chi-square {d['chi2']:7.1f}, mass {d['m']:5.2f}, e {d['e']:.3f}, perihelion {np.degrees(d['w']) % 360:6.1f}, off {pe:+7.2f}")
    f.close()
