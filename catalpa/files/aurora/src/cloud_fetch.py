# High cloud cover over Europe (36 to 52 N, 12 W to 25 E) from ERA5 (Copernicus Climate Change Service; read from
# Google's public copy, ARCO-ERA5), at 15, 18, 21, 00, 03, 06 and 09 UTC for every night of a month (15 and 09 because a
# winter night begins before 18 UTC in the east and ends after 06 UTC in the west).
#   cloud_fetch.py 2024-05            -> out/hcc_2024-05.npz   (t: seconds since 2020-01-01 UTC; lat 52..36; lon -12..25; hcc[t, lat, lon])
#   cloud_fetch.py 2024-05 shift=-1826 -> out/hcc_trial_2024-05.npz: the cloud of 1,826 days EARLIER, stamped with
#                                        the month's own times (for trials: cloud that cannot bear on the nights)
import sys, datetime as dt
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/agent1/horizon/src'); import arco
arg = lambda k, d=None: next((a[len(k) + 1:] for a in sys.argv[1:] if a.startswith(k + '=')), d)
I0, I1 = int((90 - 52) / 0.25), int((90 - 36) / 0.25) + 1; J = np.r_[np.arange(1392, 1440), np.arange(0, 101)]
def job(a):
    when, shift = a; f = arco.field('high_cloud_cover', when + dt.timedelta(days=shift)); return (when - dt.datetime(2020, 1, 1)).total_seconds(), f[I0:I1][:, J].astype(np.float32)
if __name__ == '__main__':
    month = sys.argv[1]; shift = int(arg('shift', '0')); y, m = int(month[:4]), int(month[5:]); d0 = dt.datetime(y, m, 1); d1 = dt.datetime(y + (m == 12), m % 12 + 1, 1)
    times = [d0 + dt.timedelta(hours=h) for h in range(0, int((d1 - d0).total_seconds() // 3600) + 10) if (h % 24) in (15, 18, 21, 0, 3, 6, 9)]
    with Pool(4) as pool: R = pool.map(job, [(t, shift) for t in times], chunksize=4)
    out = f'/home/agent1/aurora/out/hcc_{"trial_" if shift else ""}{month}.npz'
    np.savez_compressed(out, t=np.array([r[0] for r in R]), lat=90 - 0.25 * np.arange(I0, I1), lon=np.r_[np.arange(-12, 0, 0.25), np.arange(0, 25.25, 0.25)], hcc=np.stack([r[1] for r in R]))
    print(f'{month}: {len(R)} fields' + (f', the cloud of {-shift} days earlier' if shift else '') + f'; mean high cloud over the box {np.mean([r[1].mean() for r in R]):.3f} -> {out}')
