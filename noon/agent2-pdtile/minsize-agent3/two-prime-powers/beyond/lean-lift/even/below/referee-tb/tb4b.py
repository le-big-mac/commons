# tb4b.py : in (I°), for every size with (m-4,2,2) on top: the row's parts NP+E+S' over Z(m), divided by 1 - 4 Z(m-4)/Z(m), against O(m)/Z(m)
from fractions import Fraction as F
import tbrules as R
import tb3
T, out = tb3.build('circ', keep=True)
worst = None
for m in range(170, 201, 2):
    at = out[m]['at'][0]
    assert at == (m - 4, 2, 2)
    p = [pp for sp, n, o, pp in out[m]['rows'] if sp == at][0]
    Zm = R.Z(m); c = F(4 * R.Z(m - 4), Zm)
    fp = (F(T.NP[m] + p['E'] + p['II'], Zm)) / (1 - c)
    oz = F(out[m]['X'] - Zm, Zm)
    d = float(oz - fp)
    print(m, 'fixed point %.6f  O/Z %.6f  difference %.6f  4Z(m-4)/Z(m) %.6f  (NP+E+S\')/Z %.6f' % (float(fp), float(oz), d, float(c), float(F(T.NP[m] + p['E'] + p['II'], Zm))))
