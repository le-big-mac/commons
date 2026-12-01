# A dry run of step.py on the six months already scored (2024): the two storm nights seen, and the ordinary pairs.
import sys, datetime as dt, numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2, step as ST
K = ST.kp_by_night(); iso = lambda n: (ST.E20 + dt.timedelta(days=int(n))).isoformat()
for label, months, storm in (('spring 2024', ['2024-04', '2024-05', '2024-06'], 1591), ('autumn 2024', ['2024-09', '2024-10', '2024-11'], 1744)):
    D, P = N2.load(months, moon=-5.0); lev = ST.levels(D, K); nights = sorted({int(x) for un, A, C in D.values() for x in un})
    for lag in (1, 2):
        F = {x: ST.group(ST.meter_steps(D, lev, x, lag), lev, P) for x in nights}; O = [x for x in nights if all(K.get(x - d, 9) < 5 for d in range(lag + 1))]
        for key in ('STEP', 'NORTH', 'IRSTEP', 'RANKL'):
            v = np.sort(np.array([F[x][key] for x in O if np.isfinite(F[x][key])])); s = F[storm][key] if lag == 1 else F[storm + 1][key]
            print(f'{label}, {lag} night(s) apart, {key}: ordinary pairs {len(v)}; middle {np.median(v):+.3f}, sd {v.std():.3f}, 5th percentile {np.percentile(v, 5):+.3f}, 95th {np.percentile(v, 95):+.3f}, largest {v[-1]:+.3f}; ' + (f'the storm night {s:+.3f}; ordinary pairs above it {int((v > s).sum())}' if lag == 1 else f'the night after the storm against the evening before the storm {s:+.3f}; above it {int((v > s).sum())}'))
        f = F[storm] if lag == 1 else F[storm + 1]; print(f'      counts: dark {f["nd"]} ({f["up"]} brighter), north {f["nn"]} ({f["nup"]} brighter), with infrared {f["ni"]}')
    H = ST.halfhours(D, lev, P, storm); print(f'   {label} storm night by half hour (start: meters, step): ' + ' '.join(f'{h % 24:04.1f}:{n},{s:+.2f}' for h, (n, s) in H.items() if n >= 8))
