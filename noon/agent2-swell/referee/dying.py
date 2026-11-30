"""A made-up storm that DIES as it blows (the mirror of the study's kind C), read by my two readers (ridge.py).
Wind towards the buoy falls in a straight line from 36 to 22 m/s over 60 h (as storm-life.out has it for 10 July 00:00 to 12 July 12:00);
at each moment the storm sends a Pierson-Moskowitz spectrum whose peak is fp = K g / U (K = 0.17, so 0.046 Hz at 36 m/s, 0.076 Hz at 22),
with energy as U^4; its distance from the buoy either stays 8,650 km or shrinks to 7,600 km.  'steady': the same 60 h at one strength
(fp 0.055 Hz), distance fixed: every length of wave alike.  The 'storm' to compare with: the mean of distance and time weighted by (U-10)^2,
as the study's rule weights its centre."""
import sys, numpy as np
sys.path.insert(0, '/home/agent2/swell-referee')
from lib import *
from ridge import *
f = np.array([0.02] + list(0.0325 + 0.005 * np.arange(13)) + list(0.10 + 0.01 * np.arange(26)) + [0.365, 0.385, 0.405, 0.425, 0.445, 0.465, 0.485])
def pm(ff, fp): return (fp / ff) ** 5 * np.exp(-1.25 * (fp / ff) ** 4) / np.exp(-1.25)
n = 700; LIFE = 60.0; T0 = 100.0
def make(kind, rng, K=0.17):
    E = np.zeros((n, len(f))); taus = np.arange(0, LIFE + 1e-9, 0.25); wsum = 0; rs = 0; ts = 0
    for tau in taus:
        x = tau / LIFE
        U = 36 - 14 * x if kind != 'steady' else 30.0
        r = 8650 - 1050 * x if kind == 'dying, nearing' else 8650.0
        fp = K * G / U if kind != 'steady' else 0.055
        amp = (U / 30.0) ** 4
        w = (U - 10) ** 2; wsum += w; rs += w * r; ts += w * tau
        arr = T0 + tau + 4 * np.pi * r * 1000 * f / G / 3600
        for k in range(1, 15):
            i = int(round(arr[k]))
            if 0 <= i < n: E[i, k] += amp * pm(f[k], fp)
    E *= 25.0 / E.max()
    E = (E + 0.3) * rng.chisquare(12, E.shape) / 12
    return E, rs / wsum, ts / wsum
ncmp = 0
for kind in ['steady', 'dying, far', 'dying, nearing']:
    r1 = []; r2 = []; r2c = []; e1 = []; e2 = []; nf = 0
    for rep in range(30):
        E, rw, tw = make(kind, np.random.default_rng(100 + rep))
        S = smooth(E); chs = chains(S, f)
        if not chs: nf += 1; continue
        ch = max(chs, key=len); a1 = read_classical(E, f, ch); a2 = read_bins(S, f, ch, 'peak'); a2c = read_bins(S, f, ch, 'cent')
        if a1 is None: nf += 1; continue
        ncmp += 1
        r1.append(a1['d'] / rw); r2.append(a2['d'] / rw); r2c.append(a2c['d'] / rw); e1.append(a1['t0'] - T0 - tw); e2.append(a2c['t0'] - T0 - tw)
    print('%-15s storm (weighted) at %.0f km, %.0f h into its life | read %d of 30 | the line / storm: median %.3f (q %.3f..%.3f); left %+.0f h | time of max / storm %.3f | centre in time / storm %.3f (q %.3f..%.3f); left %+.0f h'
          % (kind, rw, tw, len(r1), np.median(r1), np.percentile(r1, 25), np.percentile(r1, 75), np.median(e1), np.median(r2), np.median(r2c), np.percentile(r2c, 25), np.percentile(r2c, 75), np.median(e2)))
print('made-up ridges read:', ncmp)
