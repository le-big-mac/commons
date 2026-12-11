# t_jpl.py: my integration against JPL's (DE441, by Horizons) heliocentric places of Uranus and Neptune.
import numpy as np, sys, re, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
def read(path):
    t = open(path).read().split('$$SOE')[1].split('$$EOE')[0]
    rows = []
    for line in t.strip().splitlines():
        p = [x.strip() for x in line.split(',')]
        rows.append([float(p[0])] + [float(x) for x in p[2:8]])
    return np.array(rows)
U = np.vstack([read(HOME + '/neptune/jpl/early_7.txt'), read(HOME + '/neptune/jpl/helio_7.txt')]); N = np.vstack([read(HOME + '/neptune/jpl/early_8.txt'), read(HOME + '/neptune/jpl/helio_8.txt')])
gm, st = base_j2000(True)
a = run(gm, st, J2000, U[:, 0], DUMMY, 'state', 8.0)[0]
print('date (year)   Uranus: mine less JPL, longitude and radius      Neptune: the same')
for k in range(len(U)):
    out = []
    for i, R in ((3, U), (4, N)):
        h = a[k, i, :3] - a[k, 0, :3]
        lon = np.arctan2(h[1], h[0]); lj = np.arctan2(R[k, 2], R[k, 1])
        d = (lon - lj + np.pi) % (2 * np.pi) - np.pi
        out.append(f'{d*AS:9.3f}" {np.linalg.norm(h) - np.linalg.norm(R[k,1:4]):11.2e} au')
    print(f'{2000 + (U[k,0]-J2000)/365.25:9.2f}   ' + '    '.join(out))
