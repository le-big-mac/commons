# rehearse1.py: BEFORE any sheet, and without his figures. The first-power solution tried where the answer is known:
# (1) a faultless watch in the real world (Neptune) at his dates and weights; (2) a world in which his own printed planet
# is the truth. Where does the first-power least squares put the planet at the true distance, and how far from the truth?
import numpy as np, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from first import *
import run_lv
if __name__ == '__main__':
    t0 = time.time(); f = open(os.path.expanduser('~/lvmethod/out/rehearse1.out'), 'w')
    def out(s=''): f.write(s + '\n'); f.flush(); print(s, flush=True)
    for world in ('real', 'his'):
        if world == 'real': set_truth_real()
        else:
            ep, lam, a_, e_, vp_, mN = run_lv.lv_orbit(); set_truth_real(); gm, _ = mach.truth_states(np.array([2000.0])); mu = gm[0] + mN * GMN; n = np.degrees(np.sqrt(mu / a_ ** 3))
            mach.set_truth_planted(a_, e_, vp_, (lam + n * (float(jd(2000.0)) - float(jd(ep)))) % 360.0, mN)
        for kind in ('main', 'hiswts'):
            S = his_watch(kind); F = First(S); v = S.yt; tx = S.truth_x
            out(f'\nworld: {world}; watch: {kind}; the truth: a {tx[0]:.3f}, e {tx[1]:.4f}, mass {tx[4]:.2f}; chi-square with no planet {float(v @ v):.0f}')
            for a in (tx[0], 30.07, 33.0, 36.154, 38.0):
                for cap in (None, 0.2):
                    r = F.best(v, a, cap); p2, pe = F.place(r)
                    out(f'  a {a:6.3f}, e {"free" if cap is None else "to 0.2"}: chi-square {r["chi2"]:8.2f}, mass {r["m"]:5.2f}, e {r["e"]:.3f}, off by its ellipse {p2:+7.2f}, by exact gravity from its elements {pe:+7.2f}')
    out(f'\n({time.time() - t0:.0f} s)'); f.close()
