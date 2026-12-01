# AFTER THE SCORING (not a test): the three storm nights of the follow-up against other baselines (the evening
# before, two before, three before), by the sealed step measure, each ranked among ordinary pairs the same number
# of nights apart (pooled over the ten months; the sheet's rule for ordinary pairs). Mine, made after the checker's
# report said that March 2023's own evening before was already bright. Group figures only.
import sys, datetime as dt, numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2, step as ST
K = ST.kp_by_night(); day = lambda s: (dt.date.fromisoformat(s) - ST.E20).days; iso = lambda n: (ST.E20 + dt.timedelta(days=int(n))).isoformat()
LOADS = {'spring 2023': ['2023-03', '2023-04'], 'November 2025': ['2025-11'], 'January 2026': ['2026-01'], 'spring 2024': ['2024-04', '2024-05', '2024-06'], 'autumn 2024': ['2024-09', '2024-10', '2024-11']}
EV = {day('2023-03-23'), day('2023-04-23'), day('2026-01-19'), day('2026-01-20'), day('2025-11-12')}
L = {}
for name, months in LOADS.items():
    D, P = N2.load(months, moon=-5.0); lev = ST.levels(D, K); L[name] = (D, P, lev, sorted({int(x) for un, A, C in D.values() for x in un}))
ordinary = lambda x, lag: all(K.get(x - d, 9) < 5 for d in range(lag + 1)) and not any((x - d) in EV for d in range(lag + 1)) and not any(K.get(x - d, 0) >= 7 for d in range(lag + 3))
for lag in (1, 2, 3):
    nl = np.sort(np.array([f['STEP'] for name, (D, P, lev, nights) in L.items() for x in nights if ordinary(x, lag) for f in [ST.group(ST.meter_steps(D, lev, x, lag), lev, P)] if np.isfinite(f['STEP'])]))
    print(f'{lag} night(s) apart: ordinary pairs {len(nl)}; sd {nl.std():.3f}; 95th percentile {np.percentile(nl, 95):+.3f}')
    for tag, d, name in (('A', '2023-03-23', 'spring 2023'), ('B', '2023-04-23', 'spring 2023'), ('C', '2026-01-19', 'January 2026'), ('October 2024', '2024-10-10', 'autumn 2024'), ('May 2024', '2024-05-10', 'spring 2024')):
        D, P, lev, nights = L[name]; x = day(d); f = ST.group(ST.meter_steps(D, lev, x, lag), lev, P)
        print(f'   {tag}, the evening of {d} against that of {iso(x - lag)} (largest Kp {K.get(x - lag, float("nan")):.2f}): DARK STEP {f["STEP"]:+.3f} ({f["nd"]} meters, {f["up"]} brighter); ordinary pairs above it: ' + (f'{int((nl > f["STEP"]).sum())} of {len(nl)}' if np.isfinite(f['STEP']) else 'no figure'))
