# main2.py (AFTERWARDS, with Uranus's two tied terms in: see fit2.py): the figures of the page.   HYP=1|2 main2.py -> out/main2-{HYP}.out
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fit2
from fit2 import *
HYP = firm.HYP; H = os.path.expanduser; lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
Wk = W2(list(EARLY_V), 7.0, HYP); S = Wk.S; W0 = W2(list(EARLY_V), 7.0, HYP, tied=False)
out(f"Adams's formulas of his hypothesis {HYP} (a' = {Wk.ap:.2f}), Uranus corrected as he corrects it (the two tied terms in); my weights: 7 seconds on each of 8 old sightings, 1.5 on each of 21 three-year figures")
out('(a) his formulas, least squares: chi-square, the planet on 1 January 1847 (degrees from Neptune), e, mass (Neptunes), leftovers rms early and three-year (seconds of true longitude)')
R = {}
for name, yy in (('his figures', Wk.y9), ('figures with no errors', Wk.y0)):
    for ecap in (4.0, 8.0):
        c, p = Wk.fit(yy, ecap=ecap); lon, e, mN = Wk.place(p); l = Wk.left(p, yy); R[name, ecap] = (c, Wk.off(p), e, mN, p)
        out(f'    {name}, eccentricity up to {ecap / 20:.2f}: chi-square {c:.2f} at {Wk.off(p):+.2f}; e {e:.3f}, mass {mN:.2f}; leftovers {l[0]:.2f} and {l[1]:.2f}')
    c, p = W0.fit(yy, ecap=4.0); out(f'    {name}, WITHOUT the two tied terms (as the page was first drafted), eccentricity up to 0.20: chi-square {c:.2f} at {W0.off(p):+.2f}; e {W0.place(p)[1]:.3f}, mass {W0.place(p)[2]:.2f}')
# (b) his own printed planet
ph = his_p(Wk, HYP); c_own = Wk.chi(ph, Wk.y9); l = Wk.left(ph, Wk.y9); c_ls = R['his figures', 4.0][0]
T = np.array([[float(x) for x in l_.split('\t')] for l_ in open(H('~/series/data/sec51.tsv')) if l_[0].isdigit()]); res = T[:, 4 * HYP]; c_print = float(((res * Wk.w)**2).sum()); rt = res / Wk.fac
out(f'(b) his own printed planet (sections 31 and 48) in his formulas, Uranus\'s corrections fitted: chi-square {c_own:.2f} at {Wk.off(ph):+.2f} (e {Wk.place(ph)[1]:.3f}, mass {Wk.place(ph)[2]:.2f}); leftovers {l[0]:.2f} and {l[1]:.2f}; that is {c_own - c_ls:.2f} above the least-squares solution ({c_ls:.2f} at {R["his figures", 4.0][1]:+.2f})')
out(f'    his own printed leftovers (section 52), on my weights: chi-square {c_print:.2f}; rms in true longitude early {np.sqrt((rt[:8]**2).mean()):.2f}, three-year {np.sqrt((rt[8:]**2).mean()):.2f} (as he prints them, in mean longitude: {np.sqrt((res[:8]**2).mean()):.2f} and {np.sqrt((res[8:]**2).mean()):.2f}); that is {c_print - c_ls:.2f} above the least-squares solution')
c0 = W0.chi(his_p(W0, HYP), W0.y9); out(f'    WITHOUT the two tied terms his own printed planet has chi-square {c0:.2f} (leftovers {W0.left(his_p(W0, HYP), W0.y9)[0]:.2f} and {W0.left(his_p(W0, HYP), W0.y9)[1]:.2f})')
# (c) exact gravity at the same distance
mach.FAMILIES['a2'] = (Wk.ap, Wk.ap, 0.20); mach.FAMILIES['a2e'] = (Wk.ap, Wk.ap, 0.40)
S.load(grid([Wk.ap], [0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40], 12, 120)); prepare(S); X = {}
out('(c) exact gravity at the same distance, least squares: chi-square, the planet, e, mass, leftovers rms early and three-year')
for name, v in (('his figures', S.proj(S.w * Wk.y8)), ('figures with no errors', S.yt)):
    for fam in ('a2', 'a2e'):
        b = search(S, v, fam, 12); lo = (v - model(S, *b['x'])[0]) / S.w; X[name, fam] = (b['chi2'], angdiff(b['pred'], S.true_pred), b['x'][1], b['x'][4])
        out(f'    {name}, eccentricity up to {mach.FAMILIES[fam][2]:.2f}: chi-square {b["chi2"]:.2f} at {angdiff(b["pred"], S.true_pred):+.2f}; e {b["x"][1]:.3f}, mass {b["x"][4]:.2f}; leftovers {np.sqrt((lo[:8]**2).mean()):.2f} and {np.sqrt((lo[8:]**2).mean()):.2f}')
f_his, f_made, x_his, x_made = R['his figures', 4.0][1], R['figures with no errors', 4.0][1], X['his figures', 'a2'][1], X['figures with no errors', 'a2'][1]
out(f'    so (eccentricity up to 0.20 for both): from figures with no errors to his figures the formulas\' answer moves {f_his - f_made:+.2f} degrees and exact gravity\'s {x_his - x_made:+.2f}; on his figures the formulas stand {f_his - x_his:+.2f} from exact gravity, on figures with no errors {f_made - x_made:+.2f}')
# (e) the hollows of the formulas' misfit on his figures
for ecap in (4.0, 8.0):
    out(f'(e) every hollow of the formulas\' misfit on his figures from 36 starts in the planet\'s longitude and 5 in its eccentricity, eccentricity up to {ecap / 20:.2f}: ' + '; '.join(f'{c:.2f} at {off:+.2f} (e {e:.3f}, mass {mN:.2f})' for c, off, e, mN in Wk.hollows(Wk.y9, ecap)[:5]))
# (f) the sheet's five lines as they come out with the tied terms (hypothesis 1 only; the sheet was scored on the run without them)
if HYP == 1:
    c, off, e, mN, p = R['his figures', 8.0]; x20, x40 = X['his figures', 'a2'][1], X['his figures', 'a2e'][1]
    out(f'(f) the sheet\'s five lines with the tied terms in (the sheet was scored on the run without them: real_adams.out): A1 (2.0 degrees or more behind): {off:+.2f}, {"holds" if off <= -2.0 else "fails"}; '
        f'A2 (within 3.0 of exact gravity): {off - x20:+.2f} (e to 0.20), {off - x40:+.2f} (e to 0.40), {"holds" if abs(off - x20) <= 3.0 else "fails"}; A3 (within 3.0 of his first orbit\'s +1.72): {off - 1.72:+.2f}, {"holds" if abs(off - 1.72) <= 3.0 else "fails"}; '
        f'A4 (mass 2.5 or more): {mN:.2f}, {"holds" if mN >= 2.5 else "fails"}; A5 (e within 0.04 of 0.161): {e:.3f}, {"holds" if abs(e - 0.161) <= 0.04 else "fails"}')
# (d) other weights for the old sightings
out('(d) the old sightings weighed otherwise (seconds): his formulas (e up to 0.20): the planet, e, mass, chi-square | his own printed planet above that | exact gravity at the same distance (e up to 0.20): the planet, e, mass, chi-square')
for name, labs, es in (('7 (as above)', list(EARLY_V), 7.0), ('3.5', list(EARLY_V), 3.5), ('14', list(EARLY_V), 14.0), ('28', list(EARLY_V), 28.0), ('left out', [], 7.0), ("7, with Flamsteed's 1690", [1690] + list(EARLY_V), 7.0)):
    Wv = W2(labs, es, HYP); c, p = Wv.fit(Wv.y9); lon, e, mN = Wv.place(p); own = Wv.chi(his_p(Wv, HYP), Wv.y9) - c
    Sk = Wv.S; mach.FAMILIES['a2'] = (Wv.ap, Wv.ap, 0.20); Sk.load(grid([Wv.ap], [0, 0.05, 0.10, 0.15, 0.20], 12, 120)); prepare(Sk); x = search(Sk, Sk.proj(Sk.w * Wv.y8), 'a2', 12)
    out(f'    {name:28s} {Wv.off(p):+7.2f}  {e:.3f}  {mN:5.2f}  {c:7.2f} | {own:6.2f} | {angdiff(x["pred"], Sk.true_pred):+7.2f}  {x["x"][1]:.3f}  {x["x"][4]:5.2f}  {x["chi2"]:7.2f}')
open(H(f'~/series/out/main2-{HYP}.out'), 'w').write('\n'.join(lines) + '\n')
