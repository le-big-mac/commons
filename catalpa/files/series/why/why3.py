# why3.py (AFTERWARDS; two expectations in sheet/before-why3.txt): what is odd in Adams's figures (his figures less the
# figures with no errors, Uranus's corrections fitted out) laid on the figures with no errors a part at a time, for the
# four models of hybrid.py: which ingredient turns the old sightings' pull round?   why3.py -> why3.out
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hybrid import *
lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
NAMES = {'A': 'his formulas', 'B': 'exact gravity to the first power', 'C': 'his formulas plus beyond the first power', 'D': 'exact gravity'}
for hyp in (1, 2):
    Wk = W2(list(EARLY_V), 7.0, hyp); Hm = Hy(Wk); S = Wk.S
    d = Wk.y8 - S.y; dm = d * Wk.fac; lt = (dm - (Wk.B / Wk.w[:, None]) @ np.linalg.lstsq(Wk.B, dm * Wk.w, rcond=None)[0]) / Wk.fac          # what is odd, seconds of true longitude (as in parts2.py)
    out(f"hypothesis {hyp} (a' = {Wk.ap:.2f}): the planet's place (degrees from Neptune) and, in brackets, how far it moved from the first row; e; for each model")
    out('    laid on the figures with no errors            | ' + ' | '.join(f'{k} {NAMES[k]}' for k in 'ABCD'))
    base = {}
    for name, mask in (('nothing', np.zeros(29)), ("the old sightings' part", np.r_[np.ones(8), np.zeros(21)]), ("Flamsteed's two (1712, 1715) alone", np.r_[np.ones(2), np.zeros(27)]), ("the three-year figures' part", np.r_[np.zeros(8), np.ones(21)]), ('both (his figures)', np.ones(29))):
        yy = (S.y + lt * mask) * Wk.fac; cells = []
        for k in 'ABCD':
            c, place, e, mN, p, allc = Hm.fit(k, yy, starts_near(Wk)); base.setdefault(k, place); cells.append(f'{place:+7.2f} ({place - base[k]:+6.2f}) e {e:.3f}')
        out(f'    {name:44s} | ' + ' | '.join(cells))
open(os.path.expanduser('~/series/why/why3.out'), 'w').write('\n'.join(lines) + '\n')
