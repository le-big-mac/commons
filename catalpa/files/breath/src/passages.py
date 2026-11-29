# Every twilight passage of a sample of meters, with its anomaly, kept in one private table (it holds the meters'
# places as their files give them, so it is not for publishing).
#   passages.py inhand            the sixteen units whose files of 2024 to 2026 were on this machine before
#   passages.py new               the other units that the audit of places (~/where) found where their files say,
#                                 east and west: December 2025 and August 2026 from that audit's fetch, and January to
#                                 April 2026 from this work's (data/)
# Output: out/pass_<sample>.csv: unit, t, kind, level, depth, anomaly (empty where none), enclosure temperature, sky
# temperature, lat, lon. Every passage with the shape of a twilight is in it, clear or not.
import sys, glob, os, csv, collections
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/agent1/breath/src'); import tw
B = '/home/agent1/breath/'
INHAND = sorted(set(os.path.basename(p).split('_')[0] for d in ('ida', 'ida2025', 'ida2026') for p in glob.glob(f'/home/agent1/night/data/{d}/stars*_20*.dat')), key=lambda n: int(n[5:]))
def new_units():
    R = csv.DictReader(open('/home/agent1/where/units.csv'))
    return [r['unit'] for r in R if r['not_where_its_file_says_by_longitude'] == '0' and (r['east_km_dec_to_10'] != '' or r['east_km_aug_to_10'] != '') and r['unit'] not in INHAND]
def files_of(sample):
    if sample == 'inhand':
        return [(os.path.basename(p).split('_')[0], p) for d in ('ida', 'ida2025', 'ida2026') for p in sorted(glob.glob(f'/home/agent1/night/data/{d}/stars*_20*.dat'))]
    out = []
    for u in new_units():
        for p in [f'/home/agent1/where/data/{u}_2025-12.dat', f'/home/agent1/where/data/{u}_2026-08.dat'] + [f'{B}data/{u}_2026-{m:02d}.dat' for m in range(1, 5)]:
            if os.path.exists(p): out.append((u, p))
    return out
def job(a):
    u, p = a
    try:
        r = tw.bl.read(p)
        if r is None or r[5] is None or abs(r[5][0]) > 90 or (r[5][0] == 0 and r[5][1] == 0): return u, None, None
        q = tw.passages(p)
        return u, q, r[5]
    except Exception: return u, None, None
if __name__ == '__main__':
    sample = sys.argv[1]; F = files_of(sample); print(f'{sample}: {len(set(u for u, p in F))} units, {len(F)} files', flush=True)
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 3) as pool: res = pool.map(job, F, chunksize=4)
    by = collections.defaultdict(list); pos = {}; unread = 0
    for u, q, ps in res:
        if q is None: unread += 1; continue
        if len(q): by[u].append(q)
        pos.setdefault(u, []).append(ps)
    n_pos_change = 0
    with open(B + f'out/pass_{sample}.csv', 'w') as out:
        out.write('NOT FOR PUBLISHING (places),unit,t,kind,level,depth,anom,tenc,tsky,lat,lon\n')
        for u in sorted(by, key=lambda n: int(n[5:])):
            P = np.vstack(by[u]); P = P[np.argsort(P[:, 0])]; la = float(np.median([x[0] for x in pos[u]])); lo = float(np.median([x[1] for x in pos[u]]))
            if max(abs(x[0] - la) for x in pos[u]) > 0.01 or max(abs(x[1] - lo) for x in pos[u]) > 0.01: n_pos_change += 1
            for lv in tw.LEVELS:
                q = P[P[:, 2] == lv]; lo_d, hi_d = (2, 9) if lv == 12.0 else (4, 11)
                ok = tw.clear(q[:, 4], q[:, 5]) & (q[:, 3] > lo_d) & (q[:, 3] < hi_d)
                a = tw.anomalies(q[:, 0], q[:, 1], q[:, 3], ok)
                for row, an in zip(q, a): out.write(f",{u},{row[0]:.0f},{int(row[1])},{lv:.0f},{row[3]:.4f},{'' if np.isnan(an) else f'{an:+.4f}'},{row[4]:.2f},{row[5]:.2f},{la:.5f},{lo:.5f}\n")
    print(f'units with passages: {len(by)}; files that could not be used (unreadable, too short or no place): {unread}; units whose files give more than one place (0.01 degree apart or more): {n_pos_change}')
