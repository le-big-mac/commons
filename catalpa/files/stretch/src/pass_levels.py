# Twilight passages at further brightness levels (10, 11, 13, 15, 16 magnitudes per square arcsecond) for the three sets
# of files already on this machine, made exactly as the tables of the ozone piece and of the reserve were made for
# levels 12 and 14 (~/breath/src/passages.py, ~/horizon2/src/passages2.py), with the depth window of level L set by the
# same rule that gives theirs: more than L - 10 and less than L - 3 degrees.
#   pass_levels.py inhand | new | reserve [WORKERS]   -> out/pass_<set>_levels.csv   (private: it holds the meters' places)
# Prints counts and the Sun's depth in the middle, level by level. No cloud is read here.
import sys, importlib.util, collections
import numpy as np
from multiprocessing import Pool
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
sys.path.insert(0, '/home/agent1/breath/src'); import tw
LEVELS = (10.0, 11.0, 13.0, 15.0, 16.0); CUT = 1461 * 86400.0
def job(a):
    u, p = a
    try:
        r = tw.bl.read(p)
        if r is None or r[5] is None or abs(r[5][0]) > 90 or (r[5][0] == 0 and r[5][1] == 0): return u, None, None
        return u, tw.passages(p, levels=LEVELS), r[5]
    except Exception: return u, None, None
if __name__ == '__main__':
    which = sys.argv[1]; W = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    if which == 'reserve': P2 = byp('hpass2', '/home/agent1/horizon2/src/passages2.py'); F = P2.files()
    else: P1 = byp('bpass', '/home/agent1/breath/src/passages.py'); F = P1.files_of(which)
    print(f'{which}: {len(F)} files of {len(set(u for u, p in F))} meters', flush=True)
    with Pool(W) as pool: res = pool.map(job, F, chunksize=4)
    by = collections.defaultdict(list); unread = 0
    for u, q, ps in res:
        if q is None: unread += 1; continue
        if len(q): by[(u, round(ps[0] / 0.05), round(ps[1] / 0.05)) if which == 'reserve' else (u, 0, 0)].append((q, ps))
    n = collections.Counter(); na = collections.Counter(); dm = collections.defaultdict(list)
    with open(f'/home/agent1/kernel/out/pass_{which}_levels.csv', 'w') as out:
        out.write('NOT FOR PUBLISHING (places),unit,t,kind,level,depth,anom,tenc,tsky,lat,lon\n')
        for key in sorted(by, key=lambda k: (int(k[0][5:]), k[1], k[2])):
            P = np.vstack([q for q, ps in by[key]]); P = P[np.argsort(P[:, 0])]
            if which == 'reserve': P = P[P[:, 0] < CUT]
            la = float(np.median([ps[0] for q, ps in by[key]])); lo = float(np.median([ps[1] for q, ps in by[key]]))
            for lv in LEVELS:
                q = P[P[:, 2] == lv]; ok = tw.clear(q[:, 4], q[:, 5]) & (q[:, 3] > lv - 10) & (q[:, 3] < lv - 3); a = tw.anomalies(q[:, 0], q[:, 1], q[:, 3], ok)
                for row, an in zip(q, a):
                    out.write(f",{key[0]},{row[0]:.0f},{int(row[1])},{lv:.0f},{row[3]:.4f},{'' if np.isnan(an) else f'{an:+.4f}'},{row[4]:.2f},{row[5]:.2f},{la:.5f},{lo:.5f}\n"); n[lv] += 1
                    if not np.isnan(an): na[lv] += 1; dm[lv].append(row[3])
    print(f'meters (at one place each): {len(by)}; files that could not be used: {unread}')
    for lv in LEVELS:
        d = np.array(dm[lv]); print(f'   level {lv:.0f}: passages {n[lv]}; clear, with an anomaly: {na[lv]}; the Sun\'s depth at them: middle {np.median(d):.2f}, middle half {np.percentile(d, 25):.2f} to {np.percentile(d, 75):.2f}' if len(d) else f'   level {lv:.0f}: none')
