# FOUND AFTER the scoring; not part of the sealed sheet. Two reckonings that the checker made while reading the page
# and asked me to make again with a program of my own:
#  (1) single maps, with no joining in time: the slope of the twilight anomaly (level 12) against the ozone anomaly
#      TOWARD on the last map made before the twilight and on the first map made after it, fitted together;
#  (2) the slope against the ozone at the twilight's own hour (maps joined in time, as in the sealed measure) at
#      places so many degrees of longitude WEST of TOWARD (negative: east), for dusks and dawns apart.
#   west.py STORE
import sys
import numpy as np
sys.path.insert(0, '/home/agent1/breath/src'); import score, tw, ozone
store = ozone.Store(sys.argv[1]); SHIFTS = (-8, -4, 0, 4, 8, 12, 16)
def single_maps(lat, lon, t):
    """the ozone anomaly on the last map before and the first map after each instant, cell by cell"""
    lat = np.asarray(lat, float); lon = np.asarray(lon, float); before = np.full(len(t), np.nan); after = np.full(len(t), np.nan)
    ci = np.clip(np.floor(lat + 90.0), 0, 179).astype(int); cj = np.floor((lon + 180.0) % 360.0).astype(int) % 360; key = ci * 360 + cj
    for kk in np.unique(key):
        s = np.where(key == kk)[0]; clon = float(cj[s[0]] - 179.5); v, a = store.series(float(np.median(lat[s])), clon)
        x = (t[s] - (13.5 - clon / 15.0) * 3600.0) / 86400.0 - store.d0; k = np.floor(x).astype(int); ok = (k >= 0) & (k + 1 < len(a)); k = np.clip(k, 0, len(a) - 2)
        before[s] = np.where(ok, a[k], np.nan); after[s] = np.where(ok, a[k + 1], np.nan)
    return before, after
f2 = lambda t: f'{t[0]:+.3f} to {t[1]:+.3f}'
for sample in ('new', 'inhand', 'inhand_late'):
    T, W = score.tables(sample); keep = ~np.isnan(T['a']) & (T['lv'] == 12.0)
    if sample == 'inhand': keep &= T['t'] < score.CUT
    if sample == 'inhand_late': keep &= T['t'] >= score.CUT
    i = np.where(keep)[0]; t, k, d, la, lo = (T[z][i] for z in ('t', 'k', 'd', 'la', 'lo')); a = np.clip(T['a'][i], -0.3, 0.3)
    alt, az = tw.sun_altaz(t, la, lo); tla, tlo = tw.along(la, lo, az, d); bl = np.floor(t / 86400.0 / 5).astype(int)
    print(f"sample '{sample}', level 12")
    ob, oa = single_maps(tla, tlo, t)
    for nm, q in (('all', np.ones(len(t), bool)), ('dusks', k > 0), ('dawns', k < 0)):
        s = q & ~np.isnan(ob) & ~np.isnan(oa); b, dr = score.fit([ob[s] / 100.0, oa[s] / 100.0], a[s], bl[s], nboot=1000); dd = dr[:, 1] - dr[:, 0]
        hrs_b = np.median(((t[s] - (13.5 - tlo[s] / 15.0) * 3600.0) / 86400.0 % 1.0) * 24.0)
        print(f"  (1) {nm:5s} {int(s.sum()):6d} passages; the last map before (made {hrs_b:.0f} hours before, at the middle) {b[0]:+.3f}; the first map after ({24 - hrs_b:.0f} hours after) {b[1]:+.3f}; after less before {b[1] - b[0]:+.3f} ({np.nanpercentile(dd, 2.5):+.3f} to {np.nanpercentile(dd, 97.5):+.3f})")
    O = {S: score.at_points(store, tla, ((tlo - S + 180) % 360) - 180, t)[1] for S in SHIFTS}; ok = np.all([~np.isnan(O[S]) for S in SHIFTS], axis=0)
    for nm, q in (('dusks', ok & (k > 0)), ('dawns', ok & (k < 0))):
        row = []
        for S in SHIFTS:
            b, dr = score.fit([O[S][q] / 100.0], a[q], bl[q], nboot=600); lo_, hi_ = score.iv(dr); row.append(f"{S:+d}: {b[0]:+.3f}{'*' if (hi_ < 0 or lo_ > 0) else ' '}")
        print(f"  (2) {nm:5s} {int(q.sum()):6d} passages with a value at every place; degrees of longitude west of TOWARD: " + '  '.join(row))
    dl = ((tlo - lo + 180) % 360) - 180
    print(f"      TOWARD lies, at the middle, {np.median(dl[k > 0]):+.1f} degrees of longitude from the meter at dusk and {np.median(dl[k < 0]):+.1f} at dawn (east positive)")
print('(* marks a slope whose interval, from 600 draws of five-day blocks, does not hold nought)')
