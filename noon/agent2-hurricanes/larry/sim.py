"""sim.py -- made-up records, one a buoy: what each buoy would have recorded if Larry's waves were nothing but this: at every ten minutes of the best track
the storm sends out a peaked spectrum whose peak period and energy follow its wind (a rule of thumb: peak period 4.5 + 0.09 x knots seconds, between 6 and 16;
energy as the cube of the wind), every frequency travels at its group speed along the great circle to the buoy, and the energy thins as one over the distance.
A ruler for the rules of lib.py: they read records whose making I know."""
import json, os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lib import *
tr = track(); f = np.array([0.0325 + 0.005 * i for i in range(13)] + [0.1000, 0.1100, 0.1200, 0.1300, 0.1400]); t = np.arange(T(2021, 8, 20), T(2021, 9, 14), 3600.0); res = {}
for b in BUOY:
    km, _ = dist_from(b, tr); tau = np.arange(tr[0][0], tr[0][-1] + 1, 600.0); d = np.interp(tau, tr[0], km) * 1000; v = np.interp(tau, tr[0], tr[3])
    Tp = np.clip(4.5 + 0.09 * v, 6, 16); fp = 1 / Tp; E = (v / 100.0) ** 3; dens = np.full((len(t), len(f)), 0.02)
    for i in range(len(tau)):
        for k, fk in enumerate(f):
            sg = 0.07 if fk <= fp[i] else 0.09; S = fk ** -5 * np.exp(-1.25 * (fp[i] / fk) ** 4) * 3.3 ** np.exp(-((fk - fp[i]) ** 2) / (2 * sg ** 2 * fp[i] ** 2)); S /= fp[i] ** -5
            j = int((tau[i] + d[i] * 4 * np.pi * fk / G - t[0]) // 3600)
            if 0 <= j < len(t): dens[j, k] += 40 * E[i] * S / max(d[i], 50e3) * 1e6 / 6
    print('MADE-UP RECORD at buoy %s (nearest the storm: %.0f km on %s)' % (b, km.min(), when(tr[0][np.argmin(km)]))); res[b] = measure(t, f, dens, tr[0], km); print()
json.dump({b: {k: r[k] for k in ('onset_line', 'peak_line', 'line', 'n_onsets')} for b, r in res.items()}, open(os.path.join(HERE, 'sim.json'), 'w'), indent=0)
for key, name in (('onset_line', 'the onset line'), ('peak_line', 'the peak line'), ('line', "the books' line")):
    rs = [res[b][key]['ratio'] for b in BUOY if res[b][key] and res[b][key]['ratio']]; print('%s: distance over the track\'s at its own time of leaving, buoy by buoy: %s; middle %.2f' % (name, ' '.join('%.2f' % x for x in rs), np.median(rs) if rs else float('nan')))
