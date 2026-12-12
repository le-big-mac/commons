# why4.py (AFTERWARDS): the four models again with the planet's eccentricity allowed up to 0.40 (the sheet's run held it
# to 0.20), on Adams's figures and on figures with no errors; and with it held to 0.10.   why4.py -> why4.out
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hybrid import *
lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
for hyp in (1, 2):
    Wk = W2(list(EARLY_V), 7.0, hyp); Hm = Hy(Wk)
    for ecap in (2.0, 4.0, 8.0):
        st = starts_near(Wk, es=((1.0, 0.0), (min(2.5, ecap), 2.0), (min(2.5, ecap), 4.5), (min(5.0, ecap), 1.0), (min(5.0, ecap), 3.5)))
        out(f"hypothesis {hyp} (a' = {Wk.ap:.2f}), eccentricity up to {ecap / 20:.2f}: model: on his figures chi-square, place, e, mass | on figures with no errors chi-square, place, e, mass")
        for k in 'ABCD':
            c, place, e, mN, p, allc = Hm.fit(k, Wk.y9, st, ecap); c0, place0, e0, mN0, p0, allc0 = Hm.fit(k, Wk.y0, st, ecap)
            out(f'    {k}: {c:7.2f} {place:+7.2f} {e:.3f} {mN:5.2f} | {c0:6.2f} {place0:+7.2f} {e0:.3f} {mN0:5.2f}    (lowest chi-squares from the starts: {allc[:3]} | {allc0[:3]})')
open(os.path.expanduser('~/series/why/why4.out'), 'w').write('\n'.join(lines) + '\n')
