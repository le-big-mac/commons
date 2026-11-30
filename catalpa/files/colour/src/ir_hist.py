# The infrared reading of the four units that have one and a place: how the sky-less-enclosure difference is spread at
# night (Sun more than 12 degrees down), all months together and by season, in bins of one degree. No cloud record.
import sys, glob, os
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/agent1/colour/src'); sys.path.insert(0, '/home/agent1/where/src'); import c4, wl
def job(p):
    r = c4.read(p)
    if r is None or r[5] is None: return None
    t, te, ts, F, Z, pos, filt, P = r; dep = -wl.sun_alt(t, pos[0], pos[1]); m = (dep > 12) & (te != 0) & (ts != 0)
    mon = int(os.path.basename(p).split('_')[1][5:7]); return mon, (ts - te)[m], te[m]
if __name__ == '__main__':
    edges = np.arange(-30, 3, 1.0)
    for u in ('stars707', 'stars855', 'stars856', 'stars857'):
        with Pool(6) as pool: R = [x for x in pool.map(job, sorted(glob.glob(f'/home/agent1/colour/data/{u}_20*.dat'))) if x]
        d = np.concatenate([x[1] for x in R]); h = np.histogram(d, edges)[0]; print(f'{u}: {len(d)} night rows; share in 100 by one-degree bin from -30:')
        print('   ' + ' '.join(f'{int(e):4d}' for e in edges[:-1])); print('   ' + ' '.join(f'{100 * x / len(d):4.1f}' for x in h))
        for nm, ms in (('Dec-Feb', (12, 1, 2)), ('Mar-May', (3, 4, 5)), ('Jun-Aug', (6, 7, 8)), ('Sep-Nov', (9, 10, 11))):
            dd = np.concatenate([x[1] for x in R if x[0] in ms] or [np.zeros(0)]); tt = np.concatenate([x[2] for x in R if x[0] in ms] or [np.zeros(0)])
            if len(dd): print(f'   {nm}: {len(dd):6d} rows; percentiles 5, 10, 25, 50, 75, 90 = {np.percentile(dd, [5, 10, 25, 50, 75, 90]).round(1)}; enclosure temperature in the middle {np.median(tt):.0f}')
