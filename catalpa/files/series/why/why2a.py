# why2a.py: the four models on MADE-UP figures with no errors only (before any sheet; no real figure is fitted here), and how long a fit takes.
#   HYP=1|2 why2a.py -> why2a-{HYP}.out
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hybrid import *
HYP = firm.HYP; Wk = W2(list(EARLY_V), 7.0, HYP); Hm = Hy(Wk); lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
t0 = time.time(); [Hm.X(0.8, 1.0 + 0.01 * i, 2.0, 1.0) for i in range(20)]; out(f'one exact pull takes {(time.time() - t0) / 20 * 1000:.0f} ms')
# the check of the pieces: at Adams's printed planet, the sizes
ph = his_p(Wk, HYP); pa, pb, pc, pd = (Hm.pull(k, ph)[0] for k in 'ABCD'); pr = lambda v: v - Wk.B @ np.linalg.lstsq(Wk.B, v, rcond=None)[0]; chi = lambda v: float((pr(v)**2).sum())
out(f"hypothesis {HYP} (a' = {Wk.ap:.2f}), his 29 dates, errors 7 and 1.5 seconds. At Adams's printed planet, how far the models' pulls stand apart, as a chi-square (Uranus's corrections fitted out): A to D {chi(pa - pd):.1f}; A to B {chi(pa - pb):.1f}; B to D {chi(pb - pd):.1f}; C to D {chi(pc - pd):.1f}; A to C {chi(pa - pc):.1f}")
out('on figures with no errors: model, chi-square, the planet from Neptune, e, mass, (the chi-squares reached from the nine starts)')
for kind in 'ABCD':
    t0 = time.time(); c, place, e, mN, p, allc = Hm.fit(kind, Wk.y0, starts_near(Wk)); out(f'    {kind}: {c:7.2f}  {place:+7.2f}  {e:.3f}  {mN:5.2f}   {allc}   ({time.time() - t0:.0f} s)')
open(os.path.expanduser(f'~/series/why/why2a-{HYP}.out'), 'w').write('\n'.join(lines) + '\n')
