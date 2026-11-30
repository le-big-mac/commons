"""D: a RULER. Made-up ridges from a source at a KNOWN distance, read by the same A1 and A2 programs.
 E(f,t) = A(f) * shape((t - t0 - 4 pi d f/g)) * chi2_12/12 + background 0.3 m^2/Hz * chi2_12/12
 A(f) = 25 exp(-((f-0.055)/0.014)^2).  shape: 'gauss' sigma 12 h; 'tail' = rise sigma 6 h, exponential decay 30 h;
 'grow' = gauss with sigma growing with frequency (8 h at 0.04 to 30 h at 0.09)."""
import sys, numpy as np
sys.path.insert(0, '/home/agent2/swell-referee')
from lib import *
from ridge import *
f = np.array([0.02] + list(0.0325 + 0.005 * np.arange(13)) + list(0.10 + 0.01 * np.arange(26)) + [0.365, 0.385, 0.405, 0.425, 0.445, 0.465, 0.485])
rng = np.random.default_rng(7)
n = 600
t = np.arange(n, dtype=float)
for shape in ['gauss', 'tail', 'grow']:
    for d in [4000.0, 8500.0]:
        r1 = []; r2 = []; r2c = []; nf = 0; dt1 = []; dt2 = []
        for rep in range(40):
            t0 = 100.0
            E = np.zeros((n, len(f)))
            for k in range(len(f)):
                x = t - t0 - 4 * np.pi * d * 1000 * f[k] / G / 3600
                if shape == 'gauss':
                    s = np.exp(-0.5 * (x / 12.0) ** 2)
                elif shape == 'tail':
                    s = np.where(x < 0, np.exp(-0.5 * (x / 6.0) ** 2), np.exp(-x / 30.0))
                else:
                    sg = 8.0 + (f[k] - 0.04) / 0.05 * 22.0; sg = max(sg, 6.0)
                    s = np.exp(-0.5 * (x / sg) ** 2)
                A = 25 * np.exp(-((f[k] - 0.055) / 0.014) ** 2)
                E[:, k] = A * s * rng.chisquare(12, n) / 12 + 0.3 * rng.chisquare(12, n) / 12
            S = smooth(E)
            chs = chains(S, f)
            if not chs:
                nf += 1; continue
            ch = max(chs, key=len)
            a1 = read_classical(E, f, ch); a2 = read_bins(S, f, ch, 'peak'); a2c = read_bins(S, f, ch, 'cent')
            if a1 is None:
                nf += 1; continue
            r1.append(a1['d'] / d); r2.append(a2['d'] / d); r2c.append(a2c['d'] / d); dt1.append(a1['t0'] - t0); dt2.append(a2['t0'] - t0)
        print('shape %-5s true d %5.0f: read ridges %d of 40 | A1/true median %.3f (q %.3f..%.3f), t0 error median %+.1f h | A2(max)/true %.3f (q %.3f..%.3f), t0 error %+.1f h | A2(centre)/true %.3f (q %.3f..%.3f)'
              % (shape, d, len(r1), np.median(r1), np.percentile(r1, 25), np.percentile(r1, 75), np.median(dt1), np.median(r2), np.percentile(r2, 25), np.percentile(r2, 75), np.median(dt2),
                 np.median(r2c), np.percentile(r2c, 25), np.percentile(r2c, 75)))
