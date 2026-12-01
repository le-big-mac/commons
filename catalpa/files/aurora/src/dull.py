# The dullest data first: ordinary nights only. The storm's two nights (the evenings of 10 and 11 May 2024) are masked
# out here and never read. For each meter and each ordinary night N (3 to 9 and 12 to 17 May, evenings), the same
# measure that will be asked of the storm night:
#   EXCESS at a five-minute bin = the middle of the other ordinary nights' brightness at that same UTC bin (clear,
#   Moon down; at least 3 such nights) less night N's brightness there (magnitudes; positive = night N is BRIGHTER);
#   then 15-minute running means of it; PEAK = the largest 15-minute mean between 21:00 and 03:00 UTC; MEAN = the mean
#   over all bins of that window that have a reference. A night counts for a meter if it is clear in at least 24 such bins.
# Prints counts and spreads only; meters are grouped by how dark their ordinary nights are and by latitude band.
import sys, csv
import numpy as np
MONTH = sys.argv[1] if len(sys.argv) > 1 else '2024-05'; D0 = {'2024-05': 1591, '2024-10': 1744}[MONTH]          # days since 2020-01-01 of the storm's evening (10 May 2024; 10 Oct 2024)
Z = np.load(f'/home/agent1/aurora/out/night_{MONTH}.npz'); U = Z['unit']; B = Z['bin']; N = Z['night']; M = Z['mag']; ok = (Z['clear'] >= 0.8) & (Z['moondown'] >= 0.999)
P = {r['unit']: (float(r['lat']), float(r['lon'])) for r in csv.DictReader(open(f'/home/agent1/aurora/out/units_{MONTH}.private.csv'))}
STORM = (D0, D0 + 1); ORD = [d for d in range(D0 - 7, D0 + 8) if d not in STORM]
def measures(unit, night, ref_nights):
    """for one meter: night's excess over the middle of ref_nights, 15-minute means; returns (peak, mean, bins used, peak's hour UTC) or None"""
    q = (U == unit) & ok; qb, qn, qm = B[q], N[q], M[q]; s = qn == night
    if s.sum() < 24: return None
    tb = qb[s]; hours = (tb * 300.0 / 3600.0) % 24; win = (hours >= 21) | (hours < 3); tb = tb[win]; mm = qm[s][win]
    if len(tb) < 24: return None
    ex = np.full(len(tb), np.nan); bday = 288
    for i, b in enumerate(tb):
        vals = [qm[(qn == d) & (qb == b + (d - night) * bday)] for d in ref_nights]; vals = [v[0] for v in vals if len(v)]
        if len(vals) >= 3: ex[i] = np.median(vals) - mm[i]
    g = ~np.isnan(ex)
    if g.sum() < 24: return None
    tb, ex = tb[g], ex[g]; r3 = np.array([ex[(tb >= b - 1) & (tb <= b + 1)].mean() if ((tb >= b - 1) & (tb <= b + 1)).sum() == 3 else np.nan for b in tb])
    if np.all(np.isnan(r3)): return None
    k = int(np.nanargmax(r3)); return float(np.nanmax(r3)), float(ex.mean()), int(g.sum()), float((tb[k] * 300.0 / 3600.0) % 24)
if __name__ == '__main__':
    units = sorted(set(U), key=lambda n: int(n[5:])); lev = {}; rows = []
    for u in units:
        q = (U == u) & ok & np.isin(N, ORD)
        if q.sum() >= 100: lev[u] = float(np.median(M[q]))
    print(f'{MONTH}: meters with a place and night rows: {len(units)}; with 100 or more clear moonless five-minute bins on ordinary nights: {len(lev)}')
    print('   how dark their ordinary nights are (middle magnitude): under 19: %d; 19 to 20.5: %d; 20.5 and darker: %d' % (sum(v < 19 for v in lev.values()), sum(19 <= v < 20.5 for v in lev.values()), sum(v >= 20.5 for v in lev.values())))
    print('   by latitude band (degrees north; all meters with a level): ' + ', '.join(f'{a} to {a + 4}: {sum(a <= P[u][0] < a + 4 for u in lev)}' for a in range(24, 64, 4)) + f'; south of 24 N: {sum(P[u][0] < 24 for u in lev)}')
    for u in lev:
        for d in ORD:
            r = measures(u, d, [x for x in ORD if x != d])
            if r: rows.append((u, d, lev[u]) + r)
    rows = np.array([(r[2], r[3], r[4], r[5], r[6]) for r in rows]); print(f'meter-nights (ordinary, clear in the window): {len(rows)}')
    for nm, sel in (('dark (20.5 and darker)', rows[:, 0] >= 20.5), ('middling (19 to 20.5)', (rows[:, 0] >= 19) & (rows[:, 0] < 20.5)), ('bright (under 19)', rows[:, 0] < 19)):
        x = rows[sel]
        if len(x) < 5: print(f'   {nm}: too few ({len(x)})'); continue
        print(f'   {nm}: {len(x)} meter-nights; PEAK: middle {np.median(x[:, 1]):+.3f}, 90th percentile {np.percentile(x[:, 1], 90):+.3f}, 97.5th {np.percentile(x[:, 1], 97.5):+.3f}; share at 0.15 or more: {100 * np.mean(x[:, 1] >= 0.15):.0f} in 100, at 0.30 or more: {100 * np.mean(x[:, 1] >= 0.30):.0f}; MEAN: middle {np.median(x[:, 2]):+.3f}, spread (sd) {np.std(x[:, 2]):.3f}, 97.5th {np.percentile(x[:, 2], 97.5):+.3f}')
