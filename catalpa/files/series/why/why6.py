# why6.py (AFTERWARDS; exploring): how far three seconds of arc laid on ONE old sighting of the figures with no errors
# moves the answer of A (his formulas), C (formulas + all beyond the first power) and D (exact gravity): degrees a second.
#   why6.py -> why6.out
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hybrid import *
lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
for hyp in (1, 2):
    Wk = W2(list(EARLY_V), 7.0, hyp); Hm = Hy(Wk); S = Wk.S; st = starts_near(Wk, offs=(-8.0, 0.0), es=((2.0, 2.0), (2.0, 4.5)))
    d = Wk.y8 - S.y; dm = d * Wk.fac; lt = (dm - (Wk.B / Wk.w[:, None]) @ np.linalg.lstsq(Wk.B, dm * Wk.w, rcond=None)[0]) / Wk.fac
    out(f"hypothesis {hyp} (a' = {Wk.ap:.2f}): degrees the answer moves for one second of arc laid on one old sighting (from +3 and -3 seconds on the figures with no errors); what is odd at that sighting; their product")
    out('    year   odd      A: a second, product |  C: a second, product |  D: a second, product')
    tot = {'A': 0.0, 'C': 0.0, 'D': 0.0}
    for i, lab in enumerate(EARLY_V):
        cells = []
        for k in 'ACD':
            e = np.zeros(29); e[i] = 3.0; up = Hm.fit(k, (S.y + e) * Wk.fac, st)[1]; dn = Hm.fit(k, (S.y - e) * Wk.fac, st)[1]; g = (up - dn) / 6.0; tot[k] += g * lt[i]; cells.append(f'{g:+7.3f}  {g * lt[i]:+6.2f}')
        out(f'    {lab}  {lt[i]:+6.1f}   ' + ' | '.join(cells))
    out('    the products summed: ' + ', '.join(f'{k} {tot[k]:+.2f}' for k in 'ACD') + '  (the old sightings\' part laid on whole moved A, C, D by: see why3.out)')
open(os.path.expanduser('~/series/why/why6.out'), 'w').write('\n'.join(lines) + '\n')
