# The step from one evening to a later one, meter by meter, with no reference nights: for the follow-up sheet on
# three more storm nights. For a pair of evenings (x - lag, x) and a meter: at the five-minute bins that both
# evenings have (clear by the infrared rule, the Sun 18 degrees down, the Moon 5 degrees down), the earlier evening's
# magnitude less the later one's (positive = brighter on the later evening); the meter's STEP is the middle of those
# (12 bins or more). Beside it, over the same bins: the infrared sky-less-enclosure reading's change (IRSTEP, degrees,
# positive = warmer on the later evening) and the change as light (in units of a sky of 21.5 magnitudes).
# Groups: European meters 36 to 52 N, 12 W to 25 E. DARK = level 20.5 or darker; NORTH = level 19 or darker at 46 N
# and beyond. A meter's level is the middle of its kept bins on quiet nights (largest Kp 3.33 or less) of the months
# loaded together. Reads out/night2_MONTH.npz through net2.load. Prints nothing itself.
import datetime as dt
import numpy as np
import sys; sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2
E20 = N2.E20; KOFF = N2.KOFF
def kp_by_night(first=2016):
    K = {}
    for l in open('/home/agent1/aurora/out/Kp_ap_since_1932.txt'):
        if l[:1] == '#' or int(l[:4]) < first: continue
        w = l.split(); d = (dt.date(int(w[0]), int(w[1]), int(w[2])) - E20).days; h = int(float(w[3])); n = d if h >= 18 else (d - 1 if h < 6 else None)
        if n is not None: K[n] = max(K.get(n, 0.0), float(w[7]))
    return K
def hp30():
    """H[(date, hour)] = Hp30 of the half hour beginning then"""
    H = {}
    for l in open('/home/agent1/aurora/hp/Hp30_ap30_complete_series.txt'):
        if l[0] == '#' or int(l[:4]) < 2016: continue
        w = l.split(); H[(dt.date(int(w[0]), int(w[1]), int(w[2])), float(w[3]))] = float(w[7])
    return H
def levels(D, K):
    quiet = {n for n, k in K.items() if k <= 3.34}; lev = {}
    for u, (un, A, C) in D.items():
        isq = np.array([int(x) in quiet for x in un]); fin = np.isfinite(A)
        if fin.sum() >= 100 and fin[isq].sum() >= 100: lev[u] = float(np.nanmedian(A[isq]))
    return lev
def meter_steps(D, lev, x, lag=1, hour=None):
    """rows (unit, STEP, shared bins, IRSTEP, light) for the pair (x - lag, x); with hour=h0 (in hours from 00 UTC of the evening's date, e.g. 23.5 or 24.0) only the bins of the hour beginning then (6 bins or more)"""
    out = []
    for u, (un, A, C) in D.items():
        if u not in lev: continue
        i = np.nonzero(un == x)[0]; j = np.nonzero(un == x - lag)[0]
        if not len(i) or not len(j): continue
        a, b = A[i[0]], A[j[0]]; v = np.isfinite(a) & np.isfinite(b)
        if hour is not None:
            k0 = int(round(hour * 12)) + KOFF; w = np.zeros(len(v), bool); w[k0:k0 + 12] = True; v &= w
        if v.sum() < (12 if hour is None else 6): continue
        ir = C[i[0], v] - C[j[0], v]; ir = ir[np.isfinite(ir)]
        out.append((u, float(np.median(b[v] - a[v])), int(v.sum()), float(np.median(ir)) if len(ir) >= 6 else float('nan'), float(np.mean(10 ** (-0.4 * a[v]) - 10 ** (-0.4 * b[v])) / 10 ** (-0.4 * 21.5))))
    return out
def group(rows, lev, P):
    """the pair's figures by group: nan where a group is too small (8 dark meters; 6 northern; 6 with the infrared)"""
    eu = lambda u: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25; med = lambda v, least: float(np.median(v)) if len(v) >= least else float('nan')
    d = [r for r in rows if eu(r[0]) and lev[r[0]] >= 20.5]; n = [r for r in rows if eu(r[0]) and lev[r[0]] >= 19 and P[r[0]][0] >= 46]; ir = [r[3] for r in d if np.isfinite(r[3])]
    f = dict(STEP=med([r[1] for r in d], 8), nd=len(d), up=sum(r[1] > 0 for r in d), NORTH=med([r[1] for r in n], 6), nn=len(n), nup=sum(r[1] > 0 for r in n), IRSTEP=med(ir, 6), ni=len(ir))
    f['RANKL'] = float(np.corrcoef(N2.rank(np.array([r[4] for r in d])), N2.rank(np.array([P[r[0]][0] for r in d])))[0, 1]) if len(d) >= 8 else float('nan')
    return f
def halfhours(D, lev, P, x, lag=1, least=8):
    """for each half hour (start, in hours from 00 UTC of the evening's date): how many dark meters have 3 or more shared bins in it, and the middle of their steps there"""
    eu = lambda u: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25; out = {}
    for h in range(34, 62):
        v = []
        for u, (un, A, C) in D.items():
            if u not in lev or lev[u] < 20.5 or not eu(u): continue
            i = np.nonzero(un == x)[0]; j = np.nonzero(un == x - lag)[0]
            if not len(i) or not len(j): continue
            a, b = A[i[0], h * 6 + KOFF:h * 6 + 6 + KOFF], A[j[0], h * 6 + KOFF:h * 6 + 6 + KOFF]; q = np.isfinite(a) & np.isfinite(b)
            if q.sum() >= 3: v.append(float(np.median(b[q] - a[q])))
        out[h / 2.0] = (len(v), float(np.median(v)) if len(v) >= least else float('nan'))
    return out
