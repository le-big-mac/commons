# The step from one evening to the next with the high cloud over each meter allowed for.
# For a meter and a pair of evenings: STEP (step.py's: brightness on the later evening less the earlier one at the
# bins both have) and DHC, the change in ERA5 high cloud cover over the meter (the mean of the 3 x 3 grid cells round
# it, read at each shared bin's time by a straight line between the three-hourly fields, later evening less earlier).
# The slope B is fitted by least squares, STEP = A + B x DHC, over the DARK European meters of the ORDINARY pairs of
# all the months loaded; a meter's ADJUSTED STEP is its STEP less B x DHC, and a group's figure is the middle over
# its meters (8 or more). B's range: the middle 95 in 100 of 1,000 refits on evenings drawn again, seed 20261202.
import sys, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2, step as ST
SEED = 20261202
def load_cloud(months, trial=False):
    T, H = [], []
    for mo in months:
        Z = np.load(f'/home/agent1/aurora/out/hcc_{"trial_" if trial else ""}{mo}.npz'); T.append(Z['t']); H.append(Z['hcc']); lat, lon = Z['lat'], Z['lon']
    t = np.concatenate(T); h = np.concatenate(H); o = np.argsort(t); t, h = t[o], h[o]; keep = np.r_[True, np.diff(t) > 0]; return t[keep], lat, lon, h[keep]
def over_meter(cloud, la, lo):
    """the series of high cloud over a place: the mean of the 3 x 3 cells round it"""
    t, lat, lon, h = cloud; i = int(np.clip(round((lat[0] - la) / 0.25), 1, len(lat) - 2)); j = int(np.clip(round((lo - lon[0]) / 0.25), 1, len(lon) - 2)); return h[:, i - 1:i + 2, j - 1:j + 2].mean((1, 2))
def pair_rows(D, P, lev, cloud, x, lag=1):
    """rows (unit, STEP, shared bins, DHC, cloud on the later evening, cloud on the earlier) for the meters with both evenings and cloud for both"""
    t = cloud[0]; out = []
    for u, (un, A, C) in D.items():
        if u not in lev: continue
        i = np.nonzero(un == x)[0]; j = np.nonzero(un == x - lag)[0]
        if not len(i) or not len(j): continue
        a, b = A[i[0]], A[j[0]]; v = np.isfinite(a) & np.isfinite(b)
        if v.sum() < 12: continue
        tb = (x * 288 + (np.nonzero(v)[0] - N2.KOFF)) * 300.0 + 150.0; te = tb - lag * 86400.0
        if tb.max() > t[-1] or te.min() < t[0] or np.max(np.diff(t)[np.clip(np.searchsorted(t, [te.min(), te.max(), tb.min(), tb.max()], side='right') - 1, 0, len(t) - 2)]) > 4 * 3600: continue          # a first or last shared bin of either evening with no two cloud fields within 4 hours round it (a month's edge; a missing field)
        s = over_meter(cloud, *P[u]); hx, hb = float(np.interp(tb, t, s).mean()), float(np.interp(te, t, s).mean())
        out.append((u, float(np.median(b[v] - a[v])), int(v.sum()), hx - hb, hx, hb))
    return out
def dark(P, lev, u): return 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25 and lev[u] >= 20.5
def fit(rows_by_night):
    """A, B over all the rows of the nights given; and B's range from nights drawn again"""
    nights = sorted(rows_by_night); X = {n: np.array([(r[3], r[1]) for r in rows_by_night[n]]) for n in nights}; allr = np.vstack([X[n] for n in nights if len(X[n])]); b, a = np.polyfit(allr[:, 0], allr[:, 1], 1)
    rng = np.random.default_rng(SEED); bs = []
    for _ in range(1000):
        pick = rng.integers(0, len(nights), len(nights)); r = np.vstack([X[nights[k]] for k in pick if len(X[nights[k]])]); bs.append(np.polyfit(r[:, 0], r[:, 1], 1)[0])
    return float(a), float(b), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), len(allr)
