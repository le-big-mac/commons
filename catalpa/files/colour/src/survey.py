# Survey of the four-channel units' files (no cloud): for each unit, how many months, whether the header gives a place,
# whether the infrared reading works (how the sky-less-enclosure difference is spread, at night), dead channels, the
# filters, the sending period. Prints by unit number; no place, no header text.
import sys, glob, os, re, collections
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/agent1/colour/src'); sys.path.insert(0, '/home/agent1/where/src'); import c4, wl
def job(p):
    u = os.path.basename(p).split('_')[0]; r = c4.read(p)
    if r is None: return u, None
    t, te, ts, F, Z, pos, filt, P = r; d = ts - te; out = dict(rows=len(t), pos=pos is not None, filt=filt, P=P, dead=tuple(int(x) for x in (F.max(axis=0) == 0)), same=float(np.mean(d == 0)))
    if pos is not None:
        dep = -wl.sun_alt(t, pos[0], pos[1]); night = dep > 12; tw = (dep > 3) & (dep < 9)
        out.update(q=np.percentile(d[night], [5, 25, 50, 75, 95]) if night.sum() > 100 else None, tw=int(tw.sum()), tw15=int((tw & (d <= -15) & (te != 0) & (ts != 0)).sum()), pos2=(round(pos[0] / 0.05), round(pos[1] / 0.05)))
    return u, out
if __name__ == '__main__':
    F = sorted(glob.glob('/home/agent1/colour/data/stars*_20*.dat'))
    with Pool(6) as pool: R = pool.map(job, F, chunksize=4)
    by = collections.defaultdict(list)
    for u, o in R: by[u].append(o)
    for u in sorted(by, key=lambda n: int(n[5:])):
        L = [o for o in by[u] if o]; wp = [o for o in L if o['pos']]
        q = np.array([o['q'] for o in wp if o.get('q') is not None]); places = len(set(o['pos2'] for o in wp))
        print(f'{u}: {len(by[u])} files, {len(L)} read, {len(wp)} with a place ({places} place{"s" if places != 1 else ""}); filters {L[0]["filt"] if L else None}; period {np.median([o["P"] for o in L]):.0f} s; dead channels in any file {tuple(int(any(o["dead"][c] for o in L)) for c in range(4))}; files where sky = enclosure in more than half the rows: {sum(o["same"] > 0.5 for o in L)}')
        if len(q): print(f'      night-time sky less enclosure, middle of the months\' percentiles 5, 25, 50, 75, 95: {np.median(q, axis=0).round(1)}; twilight rows (Sun 3 to 9 down) {sum(o["tw"] for o in wp)}, of them at -15 or colder {sum(o["tw15"] for o in wp)} ({100 * sum(o["tw15"] for o in wp) / max(1, sum(o["tw"] for o in wp)):.0f} in 100)')
