"""agent3, 4 Dec 2026.  Made-up checklists with a planted answer, in the form extract.py writes, to test fit.py.
Planted: a bird that is on 10 points more checklists with snow on the ground (any depth; 4 more still in the two
deeper classes), 3 points more in the upper effort half, whose own winter effect steps by 2 points on the ODD foot
to 2007 and on the EVEN foot from 2011, while snow is commoner in even-year winters to 2011.  Sites differ: the
more snow a site has, the scarcer the bird there.     usage: make_synth.py OUT.npz OUT_TRUTH.json"""
import sys, json
import numpy as np
rng = np.random.default_rng(20261204); W = list(range(1994, 2024)); rows = []
ns = 4000; north = rng.random(ns); level = 0.75 - 0.5 * north + rng.normal(0, 0.05, ns); start = rng.integers(1990, 2022, ns); length = rng.geometric(0.25, ns)
truth = {w: (0.02 * (1 if w % 2 else -1) if w <= 2007 else 0.02 * (-1 if w % 2 else 1) if w >= 2011 else 0.0) for w in W}
site, winter, month, snow, eff, half, birds = [], [], [], [], [], [], []
for s in range(ns):
    for w in range(max(1994, start[s]), min(2023, start[s] + length[s]) + 1):
        k = rng.integers(3, 12)
        psnow = np.clip(0.15 + 0.6 * north[s] + (0.15 if (w % 2 == 0 and w <= 2011) else -0.15 if w <= 2011 else rng.normal(0, 0.1)), 0.02, 0.98)
        for _ in range(k):
            m = int(rng.choice([12, 1, 2])); sn = 0.0
            if rng.random() < psnow + (0.1 if m == 1 else 0): sn = float(rng.choice([0.001, 5.0, 15.001], p=[0.4, 0.35, 0.25]))
            e = float(rng.choice([0.001, 1.001, 4.001, 8.001], p=[0.2, 0.4, 0.3, 0.1])); h = int(rng.choice([1, 2, 3, 4]))
            p = level[s] + truth[w] + (0.10 if sn > 0 else 0) + (0.04 if sn >= 5 else 0) + (0.03 if e >= 4 else 0)
            site.append(s); winter.append(w); month.append(m); snow.append(sn); eff.append(e); half.append(h); birds.append(int(rng.random() < np.clip(p, 0, 1)))
np.savez_compressed(sys.argv[1], names=np.array(['planted bird']), site=np.array(site, dtype=np.int32), winter=np.array(winter, dtype=np.int16), month=np.array(month, dtype=np.int8),
                    snow=np.array(snow, dtype=np.float32), effort=np.array(eff, dtype=np.float32), half=np.array(half, dtype=np.int8), birds=np.array(birds, dtype=np.int32))
json.dump({'winter_effect': truth, 'snow_any': 0.10, 'snow_deeper': 0.04, 'effort_upper': 0.03}, open(sys.argv[2], 'w'), indent=1); print('rows', len(site))
