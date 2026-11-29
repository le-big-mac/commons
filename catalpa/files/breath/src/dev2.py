# The in-hand units (seen before), 2024 to 2026: passages of levels 12 and 14, clear ones, anomalies. No ozone in it.
# Output: out/dev2_anoms.csv (unit, t, kind, level, depth, anomaly, sky-less-enclosure) and a few counts.
import sys, glob, os, collections
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/agent1/breath/src'); import tw
files = sorted(glob.glob('/home/agent1/night/data/ida/*.dat') + glob.glob('/home/agent1/night/data/ida2025/*.dat') + glob.glob('/home/agent1/night/data/ida2026/*.dat'))
def job(f):
    u = os.path.basename(f).split('_')[0]
    try: p = tw.passages(f)
    except Exception: p = None
    return u, p
if __name__ == '__main__':
    with Pool(3) as pool: res = pool.map(job, files, chunksize=4)
    by = collections.defaultdict(list)
    for u, p in res:
        if p is not None and len(p): by[u].append(p)
    out = open('/home/agent1/breath/out/dev2_anoms.csv', 'w'); out.write('unit,t,kind,level,depth,anom,dT\n')
    for u in sorted(by, key=lambda n: int(n[5:])):
        P = np.vstack(by[u]); P = P[np.argsort(P[:, 0])]
        for lv in tw.LEVELS:
            s = P[:, 2] == lv; q = P[s]; lo, hi = (2, 9) if lv == 12.0 else (4, 11)
            ok = tw.clear(q[:, 4], q[:, 5]) & (q[:, 3] > lo) & (q[:, 3] < hi)
            a = tw.anomalies(q[:, 0], q[:, 1], q[:, 3], ok)
            for row, an in zip(q, a):
                if not np.isnan(an): out.write(f'{u},{row[0]:.0f},{int(row[1])},{lv:.0f},{row[3]:.3f},{an:+.3f},{row[5] - row[4]:.1f}\n')
            g = ~np.isnan(a); w = 1.4826 * np.median(np.abs(a[g] - np.median(a[g]))) if g.sum() > 20 else float('nan')
            print(f'{u:9s} level {lv:.0f}: passages {len(q):5d}, clear {int(ok.sum()):5d}, with an anomaly {int(g.sum()):5d}, robust width {w:.3f}', flush=True)
    out.close()
