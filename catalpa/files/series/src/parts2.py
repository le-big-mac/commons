# parts2.py (AFTERWARDS, with the two tied terms in): what is in Adams's figures besides the faultless ones (his figures
# less the figures with no errors, date by date), laid back on the figures with no errors a part at a time: the eight old
# sightings' part, the 21 three-year figures' part, both. By his formulas and by exact gravity (e up to 0.20 for both).
# Twice: with Uranus's corrections fitted out of the difference before it is cut into parts (the second piece's way), and raw.
#   HYP=1|2 parts2.py -> out/parts2-{HYP}.out
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fit2
from fit2 import *
HYP = firm.HYP; Wk = W2(list(EARLY_V), 7.0, HYP); S = Wk.S; lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
mach.FAMILIES['a2'] = (Wk.ap, Wk.ap, 0.20); S.load(grid([Wk.ap], [0, 0.05, 0.10, 0.15, 0.20], 12, 120)); prepare(S)
d = Wk.y8 - S.y          # seconds of true longitude: what his figures hold besides the faultless ones
B4 = Wk.B / Wk.w[:, None]; dm = d * Wk.fac; left = dm - B4 @ np.linalg.lstsq(Wk.B, dm * Wk.w, rcond=None)[0]; lt = left / Wk.fac
out(f"hypothesis {HYP} (a' = {Wk.ap:.2f}): his figures less the figures with no errors: rms {np.sqrt((d[:8]**2).mean()):.1f} seconds on the old sightings and {np.sqrt((d[8:]**2).mean()):.1f} on the three-year figures; after Uranus's corrections (as he has them) are fitted out: {np.sqrt((lt[:8]**2).mean()):.1f} and {np.sqrt((lt[8:]**2).mean()):.2f}")
out('    the three-year part after that fit, 1780 to 1840: ' + ' '.join(f'{x:+.1f}' for x in lt[8:]))
out('    the old sightings\' part after that fit: ' + ' '.join(f'{x:+.1f}' for x in lt[:8]))
ROWS = (('nothing', np.zeros(29)), ("the old sightings' part", np.r_[np.ones(8), np.zeros(21)]), ("Flamsteed's two (1712, 1715) alone", np.r_[np.ones(2), np.zeros(27)]), ('the six of 1750 to 1771 alone', np.r_[np.zeros(2), np.ones(6), np.zeros(21)]),
        ("the three-year figures' part", np.r_[np.zeros(8), np.ones(21)]), ('both (his figures)', np.ones(29)))
for title, dd in (("(1) what is odd in his figures: the difference with Uranus's corrections fitted out of it first (as in the second piece's look D1), laid on a part at a time", lt), ('(2) the difference as it stands, laid on a part at a time (a part then carries half of a change of Uranus\'s orbit with it)', d)):
    out(title); out('    what is laid on the figures with no errors | his formulas: the planet, e, mass | exact gravity: the planet, e, mass')
    for name, mask in ROWS:
        yt = S.y + dd * mask; c, p = Wk.fit(yt * Wk.fac); lon, e, mN = Wk.place(p); x = search(S, S.proj(S.w * yt), 'a2', 12)
        out(f'    {name:42s} | {Wk.off(p):+7.2f}  {e:.3f}  {mN:5.2f} | {angdiff(x["pred"], S.true_pred):+7.2f}  {x["x"][1]:.3f}  {x["x"][4]:5.2f}')
open(os.path.expanduser(f'~/series/out/parts2-{HYP}.out'), 'w').write('\n'.join(lines) + '\n')
