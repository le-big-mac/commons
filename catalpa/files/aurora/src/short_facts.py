# Two figures the short page needs (after the scoring; group figures): the largest ordinary steps of the ten months
# pooled, and the infrared change on the bright quiet evening of 22 March 2023 (and, for comparison, 9 May 2024).
import sys, datetime as dt, numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2, step as ST
K = ST.kp_by_night(); day = lambda s: (dt.date.fromisoformat(s) - ST.E20).days; iso = lambda n: (ST.E20 + dt.timedelta(days=int(n))).isoformat()
LOADS = {'spring 2023': ['2023-03', '2023-04'], 'November 2025': ['2025-11'], 'January 2026': ['2026-01'], 'spring 2024': ['2024-04', '2024-05', '2024-06'], 'autumn 2024': ['2024-09', '2024-10', '2024-11']}
EV = {day('2023-03-23'), day('2023-04-23'), day('2026-01-19'), day('2026-01-20'), day('2025-11-12')}
ordinary = lambda x, lag=1: all(K.get(x - d, 9) < 5 for d in range(lag + 1)) and not any((x - d) in EV for d in range(lag + 1)) and not any(K.get(x - d, 0) >= 7 for d in range(lag + 3))
rows = []
for name, months in LOADS.items():
    D, P = N2.load(months, moon=-5.0); lev = ST.levels(D, K)
    for x in sorted({int(x) for un, A, C in D.values() for x in un}):
        f = ST.group(ST.meter_steps(D, lev, x), lev, P)
        if ordinary(x) and np.isfinite(f['STEP']): rows.append((f['STEP'], iso(x), f['nd'], f['up'], f['IRSTEP']))
        if iso(x) in ('2023-03-22', '2024-05-07', '2024-10-09'): print(f'the evening of {iso(x)} against the evening before (largest Kp {K.get(x, float("nan")):.2f}): DARK STEP {f["STEP"]:+.3f} ({f["nd"]} meters, {f["up"]} brighter); the dark group\'s infrared change {f["IRSTEP"]:+.2f} degrees')
rows.sort(reverse=True); print(f'ordinary pairs with a DARK STEP: {len(rows)}; the five largest: ' + '; '.join(f'{d}: {s:+.3f} = {100 * (10 ** (0.4 * s) - 1):+.0f} per cent ({n} meters, {u} brighter; infrared {ir:+.1f})' for s, d, n, u, ir in rows[:5]))
