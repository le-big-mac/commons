# effect.py (a private look, 13 December 2026): what the mended constant of 1771 does to the second piece's figures.
# Le Verrier's 115 equations through the same exact sums as ~/leverrier/src/run_lv.py part (a), twice: with the constant
# of 18 December 1771 as printed (+11.9) and as his own ephemeris gives it at the sighting's time (-12.6).  -> out/effect.out
import numpy as np, sys, os, time
sys.path.insert(0, os.path.expanduser('~/leverrier/src'))
import run_lv
from run_lv import *
from multiprocessing import Pool
MEND = float(os.environ.get('MEND', -12.6)); KINDS = os.environ.get('KINDS', 'main,hiswts,histol').split(','); FAM = ['lv36', 'ad37', 'lv', 'truee', 'truec', 'free']
if __name__ == '__main__':
    t0 = time.time(); set_truth_real(); f = open(os.path.expanduser('~/slip1771/out/effect.out'), 'w')
    def out(s=''): f.write(s + '\n'); f.flush(); print(s, flush=True)
    G = std_grid()
    out(f'Le Verrier\'s 115 equations in exact gravity with the constant of 18 December 1771 as printed (+11.9) and mended ({MEND:+.1f}); off: degrees from Neptune on 1 January 1847, minus is behind')
    for kind in KINDS:
        S, y = his_watch(kind, figures=True); S2, y2 = his_watch(kind, figures=True, change={(1771, 12): MEND}); assert np.sum(y != y2) == 1 and abs((y2 - y).sum() - (11.9 - MEND)) < 1e-9
        S.load(G); prepare(S); run_lv.S = S; i = int(np.where(y != y2)[0][0]); ne = S.nearly
        v = S.proj(S.w * y); v2 = S.proj(S.w * y2)
        with Pool(16) as pool: A = run_lv.fits(pool, v, FAM); B = run_lv.fits(pool, v2, FAM)
        out(f'\nthe watch "{kind}": the row of 1771 is weighed at {S.sig[i]:.1f} seconds; chi-square with no planet: as printed {float(v @ v):.0f}, mended {float(v2 @ v2):.0f}')
        out('  family | as printed: off, distance, e, mass, chi-square, the leftover at 1771 | mended: the same | the move')
        for fam in FAM:
            ra, rb = A[fam], B[fam]
            if 'failed' in ra or 'failed' in rb: out(f'  {fam}: failed'); continue
            la = ((v - model(S, *ra['x'])[0]) / S.w)[i]; lb = ((v2 - model(S, *rb['x'])[0]) / S.w)[i]; oa = angdiff(ra['pred'], S.true_pred); ob = angdiff(rb['pred'], S.true_pred)
            out(f"  {fam:6s} | {oa:+7.2f} {ra['x'][0]:6.2f} {ra['x'][1]:.3f} {ra['x'][4]:5.2f} {ra['chi2']:7.1f} {la:+6.1f} | {ob:+7.2f} {rb['x'][0]:6.2f} {rb['x'][1]:.3f} {rb['x'][4]:5.2f} {rb['chi2']:7.1f} {lb:+6.1f} | {ob - oa:+6.2f}")
    out(f'\n({time.time() - t0:.0f} seconds)'); f.close()
