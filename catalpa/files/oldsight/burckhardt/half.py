# half.py: how far an orbit of Uranus WITHOUT Neptune, drawn exactly through faultless places of four years, misses the
# true planet at the date of Flamsteed's sighting of 1690. Gravity otherwise exact (the Sun with the inner planets,
# Jupiter, Saturn, Uranus; Neptune in the true world only), heliocentric longitudes; Uranus's four corrections in its
# plane are found from the four places by its own partials (the study's machinery of the first Neptune piece).
#   half.py -> out/half.out      (made after the checker's report check-self-38, which has +34.0 for the first row)
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/leverrier/src')); sys.path.insert(0, os.path.expanduser('~/neptune/src'))
from machg import *
lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
set_truth_real(); clear_earth()
def miss(at, through, tepoch=None):
    yrs = np.array([at] + list(through)); S = setting_g(yrs, np.ones(len(yrs)), tepoch=tepoch) if tepoch else setting_g(yrs, np.ones(len(yrs)))
    J = mach.own_partials(S.gm4, S.st4, S.t0, S.times) * mach.AS; c = np.linalg.solve(J[1:], S.y[1:]); r = S.y - J @ c
    assert np.abs(r[1:]).max() < 1e-6; return float(r[0]), float(S.y[0])
out('An orbit of Uranus without Neptune drawn exactly through the true heliocentric longitudes of four dates: how far the true planet stands beyond it at 1690.98 (23 December 1690), seconds of arc')
for name, thr in (('1715.18, 1753.92, 1781.9, 1799.2 (the years Burckhardt\'s elements rest on)', (1715.18, 1753.92, 1781.9, 1799.2)), ('the same with 1781.2 for 1781.9', (1715.18, 1753.92, 1781.2, 1799.2)), ('the same with 1782.2', (1715.18, 1753.92, 1782.2, 1799.2))):
    m, y0 = miss(1690.98, thr); out(f'    through {name}: {m:+.1f}')
m2, _ = miss(1690.98, (1715.18, 1753.92, 1781.9, 1799.2), tepoch=1750.0); out(f'    the first again with the orbit started at 1750 and not 1800: {m2:+.1f}')
m3, _ = miss(1712.25, (1715.18, 1753.92, 1781.9, 1799.2)); out(f'    and at 1712.25 (Flamsteed\'s sighting of 2 April 1712), through the first four: {m3:+.1f}')
open(os.path.expanduser('~/bouvard/out/half.out'), 'w').write('\n'.join(lines) + '\n')
