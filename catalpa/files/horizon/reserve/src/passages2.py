# The reserve: every twilight passage of the sky meters' files of 2016 to 2023 that are on this machine (fetched for
# earlier pieces, never set against any cloud), with its anomaly, in one private table (it holds the meters' places
# as their files give them: not for publishing). The method is that of the ozone piece (~/breath/src/tw.py), with one
# difference: a meter's place is taken file by file from that file's own header (meters were moved in these years);
# a file with no place is left out, and the anomaly's running middle is taken within one meter AT ONE PLACE (places
# 0.05 degree apart or more count as different).
#   passages2.py [WORKERS]   -> out/pass_reserve.csv: unit, t, kind, level, depth, anomaly, enclosure and sky temperature, lat, lon
import sys, glob, os, collections
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/agent1/breath/src'); import tw
DIRS = ['ida2016', 'ida2017', 'ida2018', 'ida2019', 'ida2020', 'ida2021', 'ida2022', 'ida2022p', 'ida2023', 'ida2023p', 'tw', 'tw2', 'tw3', 'tw4', 'tw5']
CUT = (2024 - 2020) * 365.25 * 86400.0          # passages before 2024 only (seconds since 2020: 2024-01-01 is day 1461)
CUT = 1461 * 86400.0
def files():
    seen = {}; out = []
    for d in DIRS:
        for p in sorted(glob.glob(f'/home/agent1/night/data/{d}/stars*_20*.dat')):
            b = os.path.basename(p); y = int(b.split('_')[1][:4])
            if y >= 2024 or b in seen: continue
            seen[b] = p; out.append((b.split('_')[0], p))
    return out
def job(a):
    u, p = a
    try:
        r = tw.bl.read(p)
        if r is None or r[5] is None or abs(r[5][0]) > 90 or (r[5][0] == 0 and r[5][1] == 0): return u, None, None
        return u, tw.passages(p), r[5]
    except Exception: return u, None, None
if __name__ == '__main__':
    F = files(); print(f'files of 2016 to 2023 on this machine: {len(F)} of {len(set(u for u, p in F))} meters', flush=True)
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 6) as pool: res = pool.map(job, F, chunksize=4)
    by = collections.defaultdict(list); unread = 0
    for u, q, ps in res:
        if q is None: unread += 1; continue
        if len(q): by[(u, round(ps[0] / 0.05), round(ps[1] / 0.05))].append((q, ps))
    n = 0; na = 0
    with open('/home/agent1/horizon2/out/pass_reserve.csv', 'w') as out:
        out.write('NOT FOR PUBLISHING (places),unit,t,kind,level,depth,anom,tenc,tsky,lat,lon\n')
        for key in sorted(by, key=lambda k: (int(k[0][5:]), k[1], k[2])):
            P = np.vstack([q for q, ps in by[key]]); P = P[np.argsort(P[:, 0])]; P = P[P[:, 0] < CUT]; la = float(np.median([ps[0] for q, ps in by[key]])); lo = float(np.median([ps[1] for q, ps in by[key]]))
            for lv in tw.LEVELS:
                q = P[P[:, 2] == lv]; lo_d, hi_d = (2, 9) if lv == 12.0 else (4, 11)
                ok = tw.clear(q[:, 4], q[:, 5]) & (q[:, 3] > lo_d) & (q[:, 3] < hi_d); a = tw.anomalies(q[:, 0], q[:, 1], q[:, 3], ok)
                for row, an in zip(q, a):
                    out.write(f",{key[0]},{row[0]:.0f},{int(row[1])},{lv:.0f},{row[3]:.4f},{'' if np.isnan(an) else f'{an:+.4f}'},{row[4]:.2f},{row[5]:.2f},{la:.5f},{lo:.5f}\n"); n += 1; na += 0 if np.isnan(an) else 1
    print(f'meters at one place each: {len(by)} (of {len(set(k[0] for k in by))} meters); files that could not be used (unreadable, too short or no place): {unread}; passages: {n}; clear, with an anomaly: {na}')
