"""My own dying storm on the REAL winds of July 2022 (NCEP2), for buoy 51004.  Not the study's program; my readers (ridge.py).
Sources: ocean cells within 2,500 km of the study's scored centre (59.24 S, 160.41 W), fields of 9 July 18:00 to 12 July 18:00
(the study's kind B), wind component towards the buoy U >= UMIN.  Each cell-time sends a Pierson-Moskowitz shape whose peak is
fp = K g / U, with energy as U^P, weight cos(lat) / sin(distance); each frequency travels alone and arrives spread over six hours.
K = 0.13 is a sea grown for ever; the buoy itself had nothing below 0.04 Hz and its loudest bins were 0.0525-0.0575 Hz, which for
36 m/s asks K of about 0.18 to 0.20.  Compared with: the study's storm (8,566 km) and the centre of what is sent in 0.045-0.10 Hz."""
import sys, numpy as np
sys.path.insert(0, '/home/agent2/swell-referee')
from lib import *
from ridge import *
W = Wind(); st = '51004'; r, brg, beta = W.geom(st)
f = np.array([0.02] + list(0.0325 + 0.005 * np.arange(13)) + list(0.10 + 0.01 * np.arange(26)) + [0.365, 0.385, 0.405, 0.425, 0.445, 0.465, 0.485])
def pm(ff, fp): return (fp / ff) ** 5 * np.exp(-1.25 * (fp / ff) ** 4) / np.exp(-1.25)
dc, _ = gc_dist_bearing(-59.24, -160.41, W.LAT, W.LON)
near = (W.land < 0.5) & (dc <= 2500)
h0 = (np.datetime64('2022-07-09T18:00') - T0) / np.timedelta64(1, 'h'); h1 = (np.datetime64('2022-07-12T18:00') - T0) / np.timedelta64(1, 'h')
sb = np.sin(np.radians(beta)); cb = np.cos(np.radians(beta))
RS = 8566.0; nsrc = {}; nread = 0
def sources(umin):
    out = []
    for it in np.where((W.th >= float(h0)) & (W.th <= float(h1)))[0]:
        U = W.u[it] * sb + W.v[it] * cb; ok = near & (U >= umin)
        for j, i in zip(*np.nonzero(ok)):
            out.append((W.th[it], r[j, i], U[j, i], np.cos(np.radians(W.LAT[j, i])) / max(0.05, np.sin(r[j, i] / RE))))
    return out
n = 8760
print('%-34s | sources | centre sent km (h after 10 Jul 00) | line km  /storm /centre | centre-in-time km /storm /centre | time-of-max /storm' % 'case')
for umin in (15, 20):
    src = sources(umin); nsrc[umin] = len(src)
    for K in (0.13, 0.17, 0.20):
        for P in (2, 4):
            E = np.zeros((n, len(f))); wsum = 0; rsum = 0; tsum = 0; band = (f >= 0.045) & (f <= 0.10)
            for (th, rr, U, w) in src:
                S = pm(f[1:15], K * G / U) * w * (U / 30.0) ** P
                arr = th + 4 * np.pi * rr * 1000 * f[1:15] / G / 3600
                e = S[band[1:15]].sum(); wsum += e; rsum += e * rr; tsum += e * th
                for q in range(6):
                    k = np.floor(arr - 3 + q + 0.5).astype(int)
                    E[k, np.arange(1, 15)] += S / 6
            E *= 25.0 / E.max(); rcen = rsum / wsum; tcen = tsum / wsum - float((np.datetime64('2022-07-10T00:00') - T0) / np.timedelta64(1, 'h'))
            res = []
            for seed in range(8):
                En = (E + 0.3) * np.random.default_rng(seed).chisquare(12, E.shape) / 12
                S7 = smooth(En); chs = [c for c in chains(S7, f) if 4650 <= c[0][1] <= 4900]
                if not chs: continue
                ch = max(chs, key=len); a1 = read_classical(En, f, ch)
                if a1 is None: continue
                a2 = read_bins(S7, f, ch, 'peak'); a2c = read_bins(S7, f, ch, 'cent'); res.append((a1['d'], a2c['d'], a2['d'])); nread += 1
            if not res: print('K %.2f U^%d U>=%d: no ridge read' % (K, P, umin)); continue
            d1 = np.median([x[0] for x in res]); d2 = np.median([x[1] for x in res]); d3 = np.median([x[2] for x in res])
            print('K %.2f, energy as U^%d, U >= %2d m/s  | %5d   | %6.0f (%+5.1f h)                    | %6.0f  x%.3f x%.3f  | %6.0f  x%.3f x%.3f           | x%.3f   (read %d of 8)'
                  % (K, P, umin, len(src), rcen, tcen, d1, d1 / RS, d1 / rcen, d2, d2 / RS, d2 / rcen, d3 / RS, len(res)))
print('the buoy itself (the study\'s readings): line x1.295, second reading x1.185 of the storm\'s 8,566 km; made-up records read:', nread)
