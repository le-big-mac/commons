# why5.py (AFTERWARDS, after the checker's report check-self-34): two more models by my own program.
#   E  = his formulas with the circle's pull made exact (his own first-power terms kept): the checker's model E, made again
#   C2 = C with the circle's pull made exact too: only his first-power waves still short
# why5.py -> why5.out
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hybrid import *
lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
class Hy2(Hy):
    def pull(self, kind, p):
        if kind not in ('C2', 'E'): return super().pull(kind, p)
        Wk = self.W; mp, L0, ex, ey = p; c, pred = super().pull('C' if kind == 'C2' else 'A', p); x0 = self.first(mp, L0)[0]
        return c + (x0 - Wk.w * series(Wk.M, L0 + Wk.npl * Wk.t, mp, 0.0, 0.0, Wk.hyp)), pred
for hyp in (1, 2):
    Wk = W2(list(EARLY_V), 7.0, hyp); Hm = Hy2(Wk); S = Wk.S; st = starts_near(Wk)
    out(f"hypothesis {hyp} (a' = {Wk.ap:.2f}), eccentricity up to 0.20: model: on his figures chi-square, place, e, mass | on figures with no errors chi-square, place, e, mass")
    for k in ('A', 'E', 'C', 'C2', 'D'):
        c, place, e, mN, p, allc = Hm.fit(k, Wk.y9, st); c0, place0, e0, mN0, p0, allc0 = Hm.fit(k, Wk.y0, st)
        out(f'    {k:2s}: {c:7.2f} {place:+7.2f} {e:.3f} {mN:5.2f} | {c0:6.2f} {place0:+7.2f} {e0:.3f} {mN0:5.2f}')
    c, place, e, mN, p, allc = Hm.fit('E', Wk.y9, st, 8.0); out(f'    E with the eccentricity up to 0.40, on his figures: {place:+7.2f} e {e:.3f}')
open(os.path.expanduser('~/series/why/why5.out'), 'w').write('\n'.join(lines) + '\n')
