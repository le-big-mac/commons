# adams_watch.py (AFTERWARDS; not on the sealed sheet; the look is the checker's idea, made again here by my own
# program): Adams's own 29 printed figures of observation less theory (his memoir of 1846, section 8, read by me
# from the scan's page image: lit/ia/adams1846.pdf, page 12 of the file) put through the sealed estimator in place
# of the faultless watch. The theory behind his figures is Bouvard's Tables with Adams's corrections; whatever in
# them is a matter of Uranus's own elements is taken out by the estimator, as for the faultless watch.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mach import *
EARLY_V = {1712: 92.7, 1715: 73.8, 1750: -47.6, 1753: -39.5, 1756: -45.7, 1764: -34.9, 1769: -19.3, 1771: -2.3}
F1690 = 61.2
MODERN_V = dict(zip(range(1780, 1841, 3), [3.46, 8.45, 12.36, 19.02, 18.70, 21.38, 20.95, 22.21, 24.16, 22.07, 23.16, 22.00, 22.88, 20.69, 20.97, 18.16, 10.82, -3.98, -20.80, -42.66, -66.64]))
if __name__ == '__main__':
    set_truth_real()
    G = std_grid()
    FAMS = ['lv36', 'ad37', 'lv', 'w36c', 'bode', 'truec', 'truee', 'truer', 'free']
    for kind, vals in (('adams', list(EARLY_V.values()) + list(MODERN_V.values())), ('f1690', [F1690] + list(EARLY_V.values()) + list(MODERN_V.values()))):
        S = make_setting(0.0, kind); S.load(G); prepare(S)
        y = np.array(vals); assert len(y) == len(S.yrs)
        v = S.proj(S.w * y); c0 = float(v @ v)
        print(f'\nAdams\'s own figures as the watch ({"with" if kind == "f1690" else "without"} Flamsteed\'s 1690; {len(y)} dates; the plan\'s errors of 7 and 1.5 seconds as weights). Chi-square with no planet: {c0:.0f} (the faultless watch: {float(S.yt @ S.yt):.0f})')
        print('  family   his figures: off      a      e   mass  chi-square  leftovers rms early, three-year (arcsec) | the faultless watch: off  chi-square')
        for fam in FAMS:
            r = search(S, v, fam, 12); x = r['x']
            res = (v - model(S, *x)[0]) / S.w; ne = len(y) - 21
            r0 = search(S, S.yt, fam, 12)
            print(f'  {fam:6s}        {angdiff(r["pred"], S.true_pred):+7.2f}  {x[0]:6.2f}  {x[1]:.3f}  {x[4]:5.2f}  {r["chi2"]:8.1f}     {np.sqrt((res[:ne]**2).mean()):5.2f}  {np.sqrt((res[ne:]**2).mean()):5.2f}                    | {angdiff(r0["pred"], S.true_pred):+7.2f}  {r0["chi2"]:8.2f}')
        if kind == 'adams':
            r = search(S, -v, 'ad37', 12); print(f'  a check: his figures with the sign turned, ad37: chi-square {r["chi2"]:.0f}, mass {r["x"][4]:.1f} (no sensible planet should come)')
