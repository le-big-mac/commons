"""sim.py -- a made-up record: what a buoy at 51004's place would have recorded if Darby's waves were nothing but this: at every hour of the best track the
storm sends out a peaked spectrum whose peak period and energy follow its wind (a rule of thumb, stated below, not a wave model), every frequency travels at
its group speed along the line to the buoy, and the energy thins as one over the distance.  Used as a ruler for measure.py: the rules read a record whose
making I know.   python -I sim.py [steady]     (steady: the storm keeps its strongest wind all the way, to part the weakening from the moving)"""
import json, os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from measure import measure, G, T, when
HERE = HERE; tr = json.load(open(os.path.join(HERE, 'track.json'))); steady = len(sys.argv) > 1 and sys.argv[1] == 'steady'
tt = np.array([r['unix'] for r in tr], float); km = np.array([r['km'] for r in tr]); kt = np.array([r['kt'] for r in tr], float)
tau = np.arange(tt[0], T(2022, 7, 16, 12) + 1, 600.0); d = np.interp(tau, tt, km) * 1000; v = np.interp(tau, tt, kt)
if steady: v = np.where(tau >= T(2022, 7, 11, 18), 120.0, v)
f = np.array([0.0325 + 0.005 * i for i in range(13)] + [0.1000, 0.1100, 0.1200, 0.1300, 0.1400]); t = np.arange(T(2022, 7, 3), T(2022, 7, 18), 3600.0)
Tp = np.clip(4.5 + 0.09 * v, 6, 16); fp = 1 / Tp; E = (v / 100.0) ** 3            # the rule of thumb: 120 kt -> 15.3 s; 65 kt -> 10.4 s; 40 kt -> 8.1 s; energy as the cube of the wind
dens = np.full((len(t), len(f)), 0.02)                                               # a floor, so that a background exists
for i in range(len(tau)):
    for k, fk in enumerate(f):
        sg = 0.07 if fk <= fp[i] else 0.09; S = fk ** -5 * np.exp(-1.25 * (fp[i] / fk) ** 4) * 3.3 ** np.exp(-((fk - fp[i]) ** 2) / (2 * sg ** 2 * fp[i] ** 2)); S /= fp[i] ** -5
        arr = tau[i] + d[i] * 4 * np.pi * fk / G; j = int((arr - t[0]) // 3600)
        if 0 <= j < len(t): dens[j, k] += 40 * E[i] * S / max(d[i], 50e3) * 1e6 / 6        # six steps to the hour
direc = np.full(dens.shape, 90.0)
print('MADE-UP RECORD' + (' (the storm kept at 120 kt from 11 July 18:00)' if steady else ' (winds as in the best track)'))
r = measure(t, f, dens, direc)
print('for comparison, the track: 11 July 12:00 %.0f km; 11 July 18:00 %.0f km; 12 July 12:00 %.0f km; 13 July 18:00 %.0f km' % tuple(np.interp([T(2022, 7, 11, 12), T(2022, 7, 11, 18), T(2022, 7, 12, 12), T(2022, 7, 13, 18)], tt, km)))
