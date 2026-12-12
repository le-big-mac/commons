# slow.py: lasting errors of the theory (a fresh reader's point; and Le Verrier's own: "la masse de Saturne ... peut
# differer de la verite au point qu'il en resulte une erreur de 2 a 3 secondes sur les positions d'Uranus", page 239).
# On a faultless watch, let the theory behind the figures have had Saturn's (or Jupiter's) mass too small by a part
# in a hundred, while the estimator goes on believing the true masses. How large is what Uranus's own corrections
# cannot take up, and how far do the answers move?   slow.py lv | adams     (his_watch main; Adams's 29 dates about the Sun)
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from watch import *
from multiprocessing import Pool
S = None
def one(args):
    fam, v = args; r = search(S, v, fam, 12); return fam, angdiff(r['pred'], S.true_pred), r['chi2'], r['x'][0]
if __name__ == '__main__':
    which = sys.argv[1]; set_truth_real()
    if which == 'lv': S = his_watch('main'); ne = S.nearly
    else:
        sys.path.insert(0, os.path.expanduser('~/neptune/src')); from adams_dates import T0, UNIT, T_EARLY; from adams_watch import EARLY_V
        clear_earth(); yrs = np.array([T0 + UNIT * T_EARLY[l][0] for l in EARLY_V] + [T0 + UNIT * k for k in range(-10, 11)]); S = setting_g(yrs, np.r_[np.full(8, 7.0), np.full(21, 1.5)]); ne = 8
    S.load(std_grid()); prepare(S)
    FAMS = ['lv36', 'ad37', 'truee', 'truec', 'free']
    print(f'{"Le Verrier" if which == "lv" else "Adams"}\'s dates ({len(S.yrs)}; {"as seen from the Earth" if S.geo else "about the Sun"}); a faultless watch; the theory behind the figures given a planet\'s mass too small or too large by 1 part in 100')
    sens = {}
    for name, ib in (('Saturn', 2), ('Jupiter', 1)):
        lo = []
        for sg in (+1, -1):
            g = S.gm4.copy(); g[ib] *= 1 + sg * 1e-3
            lo.append(mach.run(g, S.st4, S.t0, S.times, DUMMY, 'lon', HTRIAL)[0][:, 0])
        sens[name] = ((lo[0] - lo[1] + np.pi) % (2 * np.pi) - np.pi) / 2e-3 * AS          # seconds of Uranus's longitude for the mass larger by its whole self (linear)
        p = S.proj(S.w * sens[name] * 0.01) / S.w
        print(f'  {name}: 1 part in 100 moves Uranus\'s longitude by up to {np.abs(sens[name]).max() * 0.01:.1f} seconds over the watch; after Uranus\'s own corrections are taken out there is left: early rows rms {np.sqrt((p[:ne]**2).mean()):.2f}, later rows rms {np.sqrt((p[ne:]**2).mean()):.2f}, largest {np.abs(p).max():.2f} seconds')
    jobs = [('no error', S.yt)]
    for name in ('Saturn', 'Jupiter'):
        for pc in (+1.0, -1.0, +0.4, -0.4, +2.2, -2.2):
            # the theory's mass too SMALL by pc parts in 100: observed less theory = true pull + pc/100 * sens
            jobs.append((f"the theory's {name} too {'small' if pc > 0 else 'large'} by {abs(pc):g} in 100", S.yt + S.proj(S.w * sens[name] * pc / 100)))
    with Pool(14) as pool:
        print('  ' + ' ' * 46 + ' '.join(f'{f:>7s}' for f in FAMS) + '  (free: distance)   chi-square at lv36, truec')
        for lab, v in jobs:
            R = {r[0]: r for r in pool.map(one, [(f, v) for f in FAMS])}
            print(f'  {lab:46s}' + ' '.join(f'{R[f][1]:+7.2f}' for f in FAMS) + f'  ({R["free"][3]:5.2f})            {R["lv36"][2]:7.1f} {R["truec"][2]:7.1f}')
