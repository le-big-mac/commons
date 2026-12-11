# t_plant2.py: the whole estimator (grid, then exact refinement) on planets of my own making, with noise.
import numpy as np, sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
from mach import *
from multiprocessing import Pool
cases = {'A': (27.0, 0.03, 200.0, 100.0, 1.5), 'B': (33.0, 0.08, 40.0, 250.0, 1.0), 'C': (30.0, 0.0, 0.0, 10.0, 0.8)}
S = None
def work(args):
    seed, fam, truth = args
    z = np.random.default_rng(seed).standard_normal(len(S.yrs)) if seed >= 0 else None
    r = search(S, z, fam)
    v = S.yt if z is None else S.yt + S.proj(z)
    ct = polish(S, v, truth, fam)[0] if truth is not None else np.nan      # a start from the planted orbit: a check only
    return angdiff(r['pred'], S.true_pred), r['chi2'], r['chi0'], ct, r['x']
if __name__ == '__main__':
    G = std_grid(); print(len(G), 'trial orbits in the grid')
    ND = 48
    for name in sys.argv[1:] or ['B', 'C', 'A']:
        a, e, vp, lam, mass = cases[name]
        t = time.time(); S = planted_setting(a, e, vp, lam, mass); S.load(G); prepare(S)
        truth = np.array([a, e, np.radians(vp), np.radians(lam), mass])
        print(f'\ncase {name}: planted a={a} e={e} varpi={vp} lam(1800)={lam} mass={mass}; longitude in 1847 {np.degrees(S.true_pred):.1f}; grid loaded in {time.time()-t:.0f} s')
        with Pool(16) as pool:
            for fam in ('free', 'lv', 'bode', 'truec', 'truee'):
                t = time.time()
                r0 = work((-1, fam, truth if fam == 'free' else None))
                res = pool.map(work, [(k, fam, truth if fam == 'free' else None) for k in range(ND)])
                off = np.abs(np.array([r[0] for r in res])); c = np.array([r[1] for r in res]); ct = np.array([r[3] for r in res])
                line = f'  {fam:6s} no noise: off {r0[0]:+6.1f} chi2 {r0[1]:8.1f} (a={r0[4][0]:.1f} e={r0[4][1]:.2f} m={r0[4][4]:.2f}) | {ND} draws: median off {np.median(off):5.1f}; within 5: {np.mean(off<=5):.2f}; within 10: {np.mean(off<=10):.2f}; beyond 30: {np.mean(off>30):.2f}; median chi2 {np.median(c):6.1f}'
                if fam == 'free': line += f'; a start from the planted orbit ends lower by more than 0.5 in {np.mean(ct < c - 0.5):.2f} of draws'
                print(line + f'  [{time.time()-t:.0f} s]')
