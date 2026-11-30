"""The pull of the loudest length for the July rise, to first order, with the spectrum's own bin-to-bin slopes instead of one parabola.
For E(f,t) = S(f) a(t - c f) with a Gaussian of spread sigma, the hourly loudest length passes f at  c f - sigma^2 (ln S)'(f) / c.
S: the greatest smoothed density of each bin of the rise as my reader had it (ridge.out, buoy 51004); sigma 12.53 h and the storm's
8,566 km are the study's (why.out).  The parabola of est.py has (ln S)'' = -3640 per Hz^2 throughout."""
import numpy as np
f = np.array([0.0425, 0.0475, 0.0525, 0.0575, 0.0625, 0.0675, 0.0725, 0.0775, 0.0875]); S = np.array([2.23, 17.05, 22.64, 22.09, 13.86, 6.76, 3.70, 2.14, 1.06])
sig = 12.53; c = 4 * np.pi * 8566e3 / 9.81 / 3600
g = np.gradient(np.log(S), f)                     # centred slopes of ln S, per Hz
dt = -sig ** 2 * g / c
for a, b, s, d in zip(f, S, g, dt): print('f %.4f  density %5.2f  slope of ln S %+6.0f per Hz  the loudest passes %+5.1f h from the true hour' % (a, b, s, d))
n = 0
for lo, hi in ((0.0475, 0.0775), (0.0425, 0.0775), (0.0425, 0.0875), (0.0525, 0.0775)):
    m = (f >= lo - 1e-9) & (f <= hi + 1e-9); p = np.polyfit(f[m], c * f[m] + dt[m], 1); n += int(m.sum())
    print('bins %.4f to %.4f (%d): the line through the loudest reads x%.3f of the true distance' % (lo, hi, m.sum(), p[0] / c))
k2 = 3640.0; print('the parabola (k2 3640): x%.3f' % (1 + k2 * sig ** 2 / c ** 2)); print('bin values used:', n)
