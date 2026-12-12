# why7.py (AFTERWARDS; three expectations in sheet/before-why7.txt): Adams's own figures with Flamsteed's sighting of
# 1712 left out, or moved; and the same for 1715 and for both. His formulas (A) and exact gravity (D), eccentricity up to 0.20.
#   why7.py -> why7.out
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hybrid import *
lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
for hyp in (1, 2):
    ALL = list(EARLY_V); W0 = W2(ALL, 7.0, hyp); S0 = W0.S
    d = W0.y8 - S0.y; dm = d * W0.fac; lt = (dm - (W0.B / W0.w[:, None]) @ np.linalg.lstsq(W0.B, dm * W0.w, rcond=None)[0]) / W0.fac
    out(f"hypothesis {hyp} (a' = {W0.ap:.2f}): what is done to his figures | his formulas: place, e, mass, chi-square | exact gravity: place, e, mass, chi-square | what the fit leaves at 1712 and 1715 (his figure less the fit, seconds of true longitude): formulas; exact gravity")
    def run(name, labs, shift=None):
        Wk = W2(labs, 7.0, hyp); Hm = Hy(Wk); yy = Wk.y9.copy()
        if shift:
            for lab, sec in shift.items(): yy[labs.index(lab)] += sec * Wk.fac[labs.index(lab)]
        st = starts_near(Wk); a = Hm.fit('A', yy, st); dd = Hm.fit('D', yy, st)
        # what each fit says of the two sightings: the full watch's figures less the fitted model at 1712 and 1715 (the fitted planet and Uranus's corrections carried to the full watch)
        def at(kind, p):
            H0 = Hy(W0) if kind == 'D' else None; pull = (H0.pull('D', p)[0] if kind == 'D' else W0.w * series(W0.M, p[1] + W0.npl * W0.t, p[0], p[2], p[3], hyp))
            rr = W0.y9 * W0.w - pull; keep = np.array([l in labs for l in ALL] + [True] * 21); c = np.linalg.lstsq(W0.B[keep], rr[keep], rcond=None)[0]; r = (rr - W0.B @ c) / W0.w / W0.fac; return r[0], r[1]
        ra, rd_ = at('A', a[4]), at('D', dd[4])
        out(f'    {name:44s} | {a[1]:+7.2f} {a[2]:.3f} {a[3]:5.2f} {a[0]:6.2f} | {dd[1]:+7.2f} {dd[2]:.3f} {dd[3]:5.2f} {dd[0]:6.2f} | {ra[0]:+6.1f} {ra[1]:+6.1f}; {rd_[0]:+6.1f} {rd_[1]:+6.1f}')
    run('nothing (his 29 figures)', ALL)
    run('1712 left out', [l for l in ALL if l != 1712])
    run('1715 left out', [l for l in ALL if l != 1715])
    run('1712 and 1715 left out', [l for l in ALL if l not in (1712, 1715)])
    run(f'1712 lowered by what is odd in it ({lt[0]:.1f})', ALL, {1712: -lt[0]})
    run('1712 lowered by 45 (to Le Verrier\'s figure)', ALL, {1712: -45.0})
    run(f'1712 and 1715 lowered by what is odd', ALL, {1712: -lt[0], 1715: -lt[1]})
open(os.path.expanduser('~/series/why/why7.out'), 'w').write('\n'.join(lines) + '\n')
