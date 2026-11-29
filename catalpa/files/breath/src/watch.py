# Cloud where the sunlight grazes: does a clear twilight come out fainter when another meter, standing near the place
# TOWARD the Sun, had cloud over it at its own twilight? (The checker found this before the sheet was sealed, on the
# in-hand twilights with no ozone; this is my own reckoning of it.)
#   watch.py SAMPLE [KM]
# For each clear passage at a level with an anomaly: the nearest OTHER meter with an infrared temperature within KM
# (300) of the passage's TOWARD, that has a passage of the same level and kind within three hours; its flag is 1 if
# its sky was less than 15 degrees colder than its enclosure at that passage. The same with AWAY.
import sys, csv
import numpy as np
sys.path.insert(0, '/home/agent1/breath/src'); import tw
B = '/home/agent1/breath/'
def table(sample):
    R = list(csv.reader(open(B + f'out/pass_{sample}.csv')))[1:]
    f = lambda i: np.array([float(r[i]) for r in R])
    return dict(u=np.array([r[1] for r in R]), t=f(2), k=np.array([int(r[3]) for r in R]), lv=f(4), d=f(5), a=np.array([float(r[6]) if r[6] != '' else np.nan for r in R]), te=f(7), ts=f(8), la=f(9), lo=f(10))
def gc_km(la1, lo1, la2, lo2):
    R = np.pi / 180; return 6371.0 * np.arccos(np.clip(np.sin(la1 * R) * np.sin(la2 * R) + np.cos(la1 * R) * np.cos(la2 * R) * np.cos((lo1 - lo2) * R), -1, 1))
def watchers(T, W, level, km=300.0, side=+1):
    """for the passages of table T at a level that have an anomaly: (index into T, flag) for those that have a watcher
    among the meters of table W: the nearest other meter with an infrared temperature within km of the place (side +1:
    TOWARD; -1: AWAY) that has a passage of the same level and kind within three hours; flag 1 = cloud there"""
    s = np.where((T['lv'] == level) & ~np.isnan(T['a']))[0]
    if len(s) == 0: return np.zeros((0, 2), int)
    alt, az = tw.sun_altaz(T['t'][s], T['la'][s], T['lo'][s]); pla, plo = tw.along(T['la'][s], T['lo'][s], az + (0.0 if side > 0 else 180.0), T['d'][s])
    wq = (W['lv'] == level) & (W['te'] != 0) & (W['ts'] != 0)                         # passages of meters that give an infrared temperature
    units = sorted(set(W['u'][wq]))
    if not units: return np.zeros((0, 2), int)
    ula = np.array([float(W['la'][wq & (W['u'] == x)][0]) for x in units]); ulo = np.array([float(W['lo'][wq & (W['u'] == x)][0]) for x in units]); per = []
    for x in units:
        q = np.where(wq & (W['u'] == x))[0]; o = np.argsort(W['t'][q]); per.append((W['t'][q][o], W['k'][q][o], (W['ts'][q][o] - W['te'][q][o] > tw.CLEAR_DT).astype(int)))
    out = []
    for n, i in enumerate(s):
        dkm = gc_km(pla[n], plo[n], ula, ulo)
        for j in np.argsort(dkm):
            if dkm[j] > km: break
            if units[j] == T['u'][i]: continue
            tt, kk, fl = per[j]; z = np.searchsorted(tt, T['t'][i]); c = [zz for zz in (z - 1, z) if 0 <= zz < len(tt) and kk[zz] == T['k'][i] and abs(tt[zz] - T['t'][i]) <= 3 * 3600]
            if c: zz = min(c, key=lambda q: abs(tt[q] - T['t'][i])); out.append((i, int(fl[zz]))); break
    return np.array(out, int).reshape(-1, 2)
def diff_iv(a, flag, blocks, nboot=1000, seed=3):
    ub, inv = np.unique(blocks, return_inverse=True); nb = len(ub)
    S = np.zeros((nb, 4)); np.add.at(S, inv, np.column_stack([flag, flag * a, 1 - flag, (1 - flag) * a]))
    d = lambda w: (S[:, 1] * w).sum() / (S[:, 0] * w).sum() - (S[:, 3] * w).sum() / (S[:, 2] * w).sum()
    rng = np.random.default_rng(seed); dr = [d(np.bincount(rng.integers(0, nb, nb), minlength=nb)) for _ in range(nboot)]
    return d(np.ones(nb)), np.nanpercentile(dr, 2.5), np.nanpercentile(dr, 97.5)
if __name__ == '__main__':
    sample = sys.argv[1]; km = float(sys.argv[2]) if len(sys.argv) > 2 else 300.0; T = table(sample)
    print(f"sample '{sample}', no ozone in this: clear passages with an anomaly, and another meter within {km:.0f} km of TOWARD or of AWAY at its own twilight within three hours")
    for level in (12.0, 14.0):
        for side, nm in ((+1, 'TOWARD'), (-1, 'AWAY')):
            w = watchers(T, T, level, km, side)
            if len(w) < 50: print(f'  level {level:.0f}, {nm}: too few ({len(w)})'); continue
            i, fl = w[:, 0], w[:, 1]; a = np.clip(T['a'][i], -0.3, 0.3); bl = np.floor(T['t'][i] / 86400.0 / 5).astype(int)
            for sub, q in (('all', np.ones(len(i), bool)), ('dusks', T['k'][i] > 0), ('dawns', T['k'][i] < 0)):
                if q.sum() < 50 or fl[q].sum() < 20 or (1 - fl[q]).sum() < 20: continue
                dd, lo, hi = diff_iv(a[q], fl[q], bl[q])
                print(f"  level {level:.0f}, a meter near {nm:6s}, {sub:5s}: clear there {int((1 - fl[q]).sum()):5d}, cloud there {int(fl[q].sum()):5d}; cloud less clear {dd:+.3f} degree ({lo:+.3f} to {hi:+.3f}); units with such a pair {len(set(T['u'][i][q]))}")
