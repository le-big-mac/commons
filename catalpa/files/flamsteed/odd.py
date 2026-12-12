# odd.py (after the checker's report check-self-36, its R1): what is odd in Adams's figures at the sightings of 1712 and
# 1715 (his figure less the figure with no errors, Uranus's corrections as he has them fitted out), with the old
# sightings weighed differently in fitting those corrections, or not at all.   -> out/odd.out
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/series/src'))
os.environ['HYP'] = '1'
import fit2
from fit2 import *
lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
Wk = W2(list(EARLY_V), 7.0, 1); S = Wk.S; d = Wk.y8 - S.y; dm = d * Wk.fac; B4 = Wk.B / Wk.w[:, None]
out("What is odd in Adams's figures at Flamsteed's sightings (seconds of true longitude); before any correction his figures stand " + f'{d[0]:+.1f} and {d[1]:+.1f} from the figures with no errors at 1712 and 1715')
out('the old sightings weighed at (seconds) | odd at 1712 | odd at 1715 | 1712 less 1715')
R = {}
for name, sig_old in (('7 (my weights)', 7.0), ('14', 14.0), ('28', 28.0), ('not at all (the 21 later figures alone)', None)):
    w = 1.0 / (np.r_[np.full(8, sig_old if sig_old else 1e9), np.full(21, 1.5)] * Wk.fac); c = np.linalg.lstsq(B4 * w[:, None], dm * w, rcond=None)[0]; lt = (dm - B4 @ c) / Wk.fac; R[name] = (lt[0], lt[1])
    out(f'    {name:42s} | {lt[0]:+6.1f} | {lt[1]:+6.1f} | {lt[0] - lt[1]:+5.1f}')
flc = open(os.path.expanduser('~/flamsteed/out/compare.out')).read(); import re
g = lambda lab: float(re.search(r'^' + re.escape(lab) + r'\s+\|[^|]*\|\s+[+-][\d.]+ \|\s+[+-][\d.]+ \|\s+([+-][\d.]+)', flc, re.M).group(1))
s12, s15 = g('2 April 1712'), (g('4 March 1715 (astronomical day)') + g('10 March 1715 (astronomical day)')) / 2
out(f"the sightings themselves, as Le Verrier reduced them, less the ephemeris: 1712 {s12:+.1f}; March 1715 (the mean of the 4th and the 10th; Adams's figure for 1715 is of March) {s15:+.1f}; 1712 less 1715 {s12 - s15:+.1f}")
lo, hi = min(v[0] for v in R.values()), max(v[0] for v in R.values()); lo5, hi5 = min(v[1] for v in R.values()), max(v[1] for v in R.values())
out(f"so Adams's figure stands above the sighting by {lo - s12:.1f} to {hi - s12:.1f} seconds at 1712 and by {lo5 - s15:.1f} to {hi5 - s15:.1f} at 1715, as the old sightings are weighed; and from 1712 to 1715 his figures fall by {R['7 (my weights)'][0] - R['7 (my weights)'][1]:.1f} where the sightings rise by {s15 - s12:.1f}: {(R['7 (my weights)'][0] - R['7 (my weights)'][1]) + (s15 - s12):.1f} seconds in three years")
open(os.path.expanduser('~/flamsteed/out/odd.out'), 'w').write('\n'.join(lines) + '\n')
