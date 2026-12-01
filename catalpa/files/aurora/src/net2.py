# The night measures in their second form, for the sheet on the storm of 10 to 11 October 2024.
# What is new against net.py: the Moon must be a set depth below the horizon (not merely below it); the infrared
# sky-less-enclosure reading is carried beside the brightness; the reference nights can be taken in a window that is
# not the same on both sides, at the same UTC bin or at the same sidereal bin; named nights are never used as
# references. Everything is by arrays (one row a night, one column a five-minute bin counted from 00 UTC of the
# evening's date), so a night is put through the same function whatever it is.
#   EXCESS at a bin = the middle of the same bin on the QUIET reference nights (at least `least` of them) less the
#                     night's own brightness (magnitudes; positive = brighter)
#   MEAN   = the mean EXCESS over the night's bins that have a reference (at least 24 bins, two hours)
#   IRD    = the mean over those same bins of the night's infrared difference less the middle of the reference
#            nights' (degrees; positive = a warmer sky than on the quiet nights: cloud, haze, damp)
#   LEVEL  = the middle of the meter's kept bins on quiet nights
# Reads out/night2_MONTH.npz and out/units2_MONTH.private.csv (places: not for publishing). Prints nothing itself.
import csv, datetime as dt
import numpy as np
E20 = dt.date(2020, 1, 1); KOFF = 250; W = 1100; SID = 3.9426 / 5.0          # sidereal gain in bins a day
def kp_by_night():
    K = {}
    for l in open('/home/agent1/aurora/out/Kp_ap_since_1932.txt'):
        if l[:1] == '#' or int(l[:4]) < 2024: continue
        w = l.split(); d = (dt.date(int(w[0]), int(w[1]), int(w[2])) - E20).days; h = int(float(w[3])); n = d if h >= 18 else (d - 1 if h < 6 else None)
        if n is not None: K[n] = max(K.get(n, 0.0), float(w[7]))
    return K
def load(months, moon=-5.0, mask=()):
    """D[unit] = (nights, MAG, IR): arrays [night, bin] of the kept bins (clear by the infrared rule in 8 rows of 10, the Moon's greatest altitude in the bin below `moon` degrees); P[unit] = (lat, lon). Masked nights are dropped unread."""
    U, B, N, M, I = [], [], [], [], []; P = {}
    for mo in months:
        Z = np.load(f'/home/agent1/aurora/out/night2_{mo}.npz'); ok = (Z['clear'] >= 0.8) & (Z['moonmax'] < moon) & ~np.isin(Z['night'], list(mask))
        U.append(Z['unit'][ok]); B.append(Z['bin'][ok]); N.append(Z['night'][ok]); M.append(Z['mag'][ok]); I.append(Z['ir'][ok])
        for r in csv.DictReader(open(f'/home/agent1/aurora/out/units2_{mo}.private.csv')): P[r['unit']] = (float(r['lat']), float(r['lon']))
    U, B, N, M, I = (np.concatenate(v) for v in (U, B, N, M, I)); D = {}; o = np.argsort(U, kind='stable'); U, B, N, M, I = U[o], B[o], N[o], M[o], I[o]
    names, start = np.unique(U, return_index=True); end = list(start[1:]) + [len(U)]
    for u, a, b in zip(names, start, end):
        n = N[a:b]; key = B[a:b] - n * 288 + KOFF
        assert key.min() >= 30 and key.max() < W - 30, (u, key.min(), key.max())
        un = np.unique(n); i = np.searchsorted(un, n); A = np.full((len(un), W), np.nan); C = np.full((len(un), W), np.nan); A[i, key] = M[a:b]; C[i, key] = I[a:b]; D[str(u)] = (un, A, C)
    return D, P
RULE = dict(before=7, after=7, least=3, sidereal=False, noref=(), kpq=3.34, skip=0)          # skip: reference nights must be more than so many days away (for trials only)
def meter_nights(D, K, rule=RULE, nights=None, series=False):
    """rows (unit, night, MEAN, bins, LEVEL, IRD) for every meter and night that can be scored; with series=True also S[(unit, night)] = (bins from 00 UTC of the evening's date, EXCESS)"""
    r = dict(RULE); r.update(rule); quiet = {n for n, k in K.items() if k <= r['kpq']} - set(r['noref']); out = []; S = {}
    for u in sorted(D, key=lambda n: int(n[5:])):
        un, A, C = D[u]; fin = np.isfinite(A)
        if fin.sum() < 100: continue
        isq = np.array([int(x) in quiet for x in un])
        if fin[isq].sum() < 100: continue
        lev = float(np.nanmedian(A[isq]))
        for i, x in enumerate(un):
            x = int(x)
            if nights is not None and x not in nights: continue
            if fin[i].sum() < 24: continue
            js = [j for j in range(len(un)) if j != i and isq[j] and -r['before'] <= int(un[j]) - x <= r['after'] and abs(int(un[j]) - x) > r['skip']]
            if len(js) < r['least']: continue
            if r['sidereal']:
                sh = [int(round((int(un[j]) - x) * SID)) for j in js]; R = np.stack([np.roll(A[j], s) for j, s in zip(js, sh)]); RI = np.stack([np.roll(C[j], s) for j, s in zip(js, sh)])
            else: R = A[js]; RI = C[js]
            v = (np.isfinite(R).sum(0) >= r['least']) & fin[i]
            if v.sum() < 24: continue
            ex = np.nanmedian(R[:, v], axis=0) - A[i, v]
            with np.errstate(all='ignore'):
                import warnings
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore'); di = C[i, v] - np.nanmedian(RI[:, v], axis=0)
            ird = float(np.nanmean(di)) if np.isfinite(di).sum() >= 12 else float('nan')
            out.append((u, x, float(ex.mean()), int(v.sum()), lev, ird))
            if series: S[(u, x)] = (np.nonzero(v)[0] - KOFF, ex)
    return (out, S) if series else out
def gml(lat, lon):
    """geomagnetic latitude (absolute, degrees) by a dipole with its pole at 80.7 N, 72.7 W"""
    return abs(np.degrees(np.arcsin(np.sin(np.radians(lat)) * np.sin(np.radians(80.7)) + np.cos(np.radians(lat)) * np.cos(np.radians(80.7)) * np.cos(np.radians(lon + 72.7)))))
def rank(v): return np.argsort(np.argsort(v)).astype(float)
def figures(rows, P):
    """one night's figures by group from its rows; a figure is nan when its group is too small (8 meters; 8 a side for NORTH LESS SOUTH; 10 for CONTROL; 6 for the infrared)"""
    eu = lambda u: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25; med = lambda v, least: float(np.median(v)) if len(v) >= least else float('nan')
    d = [(me, P[u][0], ird) for u, x, me, nb, lev, ird in rows if eu(u) and lev >= 20.5]; m = [me for u, x, me, nb, lev, ird in rows if eu(u) and 19 <= lev < 20.5]
    no = [me for u, x, me, nb, lev, ird in rows if eu(u) and lev >= 19 and P[u][0] >= 42]; so = [me for u, x, me, nb, lev, ird in rows if eu(u) and lev >= 19 and P[u][0] < 42]
    ct = [me for u, x, me, nb, lev, ird in rows if lev >= 19 and gml(*P[u]) < 30]; dm = [a for a, b, c in d]; di = [c for a, b, c in d if np.isfinite(c)]
    f = dict(DARK=med(dm, 8), nd=len(dm), MIDDLING=med(m, 8), nm=len(m), NORTH=med(no, 8), nn=len(no), SOUTH=med(so, 8), ns=len(so), CONTROL=med(ct, 10), nc=len(ct), IRD=med(di, 6), ni=len(di))
    f['DLM'] = f['DARK'] - f['MIDDLING']; f['NLS'] = f['NORTH'] - f['SOUTH']
    f['RANK'] = float(np.corrcoef(rank(np.array(dm)), rank(np.array([b for a, b, c in d])))[0, 1]) if len(d) >= 8 else float('nan')
    f['q1'], f['q3'] = (float(np.percentile(dm, 25)), float(np.percentile(dm, 75))) if dm else (float('nan'), float('nan')); f['up'] = float(np.mean(np.array(dm) >= 0.10)) if dm else float('nan')
    return f
def by_night(R, P):
    N = {}
    for row in R: N.setdefault(row[1], []).append(row)
    return {n: figures(v, P) for n, v in sorted(N.items())}
