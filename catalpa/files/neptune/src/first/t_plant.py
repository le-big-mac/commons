# t_plant.py: trials of the machinery on planets of my own making (the real Neptune taken away).
import numpy as np, sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
from mach import *
rng = np.random.default_rng(1)
cases = [('A', 27.0, 0.03, 200.0, 100.0, 1.5), ('B', 33.0, 0.08, 40.0, 250.0, 1.0), ('C', 30.0, 0.0, 0.0, 10.0, 0.8)]
t = time.time()
G = grid([24, 27, 30, 33, 36, 38.8, 42], [0, 0.08, 0.16], 12, 120)
print(len(G), 'trial orbits')
for name, a, e, vp, lam, mass in cases:
    s = planted_setting(a, e, vp, lam, mass)
    s.load(G)
    # linearity in the trial's mass: the same trial orbit with 1 and with 3 Neptune masses
    sub = G[::997]
    P1, _ = pulls(s.gm4, s.st4, s.t0, s.times, s.tpred, sub, 1.0, procs=1); P3, _ = pulls(s.gm4, s.st4, s.t0, s.times, s.tpred, sub, 3.0, procs=1)
    lin = np.abs(P3 - P1).max() * AS; big = np.abs(P1).max() * AS
    i, m, c1, c0 = s.fit()
    print(f'\ncase {name}: planted a={a} e={e} varpi={vp} lam(1800)={lam} mass={mass}; its longitude in 1847: {np.degrees(s.true_pred):.1f}')
    print(f'  the pull on Uranus before fitting: up to {np.abs(s.y).max():.0f}"; after Uranus\'s own corrections, rms in sigma units {np.sqrt((s.yt**2).mean()):.2f}')
    print(f'  linearity: a trial of 3 masses less one of 1, per mass: at most {lin:.3f}" where the pull is up to {big:.0f}"')
    print(f'  no noise: best trial a={G[i,0]} e={G[i,1]} varpi={np.degrees(G[i,2]):.0f} mass={m:.2f}; predicted {np.degrees(s.pred[i]):.1f}, off by {angdiff(s.pred[i], s.true_pred):+.1f} deg; chi2 {c1:.1f} from {c0:.1f}')
    for label, sel in (('all', None), ('a=38.8 circular', (G[:, 0] == 38.8) & (G[:, 1] == 0)), ('a 36 to 38.8', (G[:, 0] >= 36) & (G[:, 0] <= 38.8))):
        off = []
        for k in range(200):
            z = rng.standard_normal(len(s.yrs))
            i, m, c1, c0 = s.fit(z, sel)
            off.append(angdiff(s.pred[i], s.true_pred))
        off = np.abs(np.array(off))
        print(f'  200 noise draws, family {label:16s}: median off {np.median(off):5.1f} deg; within 5 deg {np.mean(off<=5):.2f}; within 10 {np.mean(off<=10):.2f}; beyond 30 {np.mean(off>30):.2f}')
print(f'\n{time.time()-t:.0f} s')
