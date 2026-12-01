# The ordinary autumn nights with the largest figures of each measure, with their counts (rule D), to see what the largest are made of.
import sys, numpy as np, datetime as dt
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2
K = N2.kp_by_night(); iso = lambda n: (N2.E20 + dt.timedelta(days=int(n))).isoformat()[5:]
for label, months in (('autumn', ['2024-09', '2024-11']), ('spring', ['2024-04', '2024-05', '2024-06'])):
    D, P = N2.load(months, moon=-5.0); R = N2.meter_nights(D, K, dict(before=10, after=10)); F = N2.by_night(R, P); O = [n for n in F if K.get(n, 9) < 7 and n not in (1591, 1592)]
    print(label)
    for key, cnt in (('DARK', ('nd',)), ('NLS', ('nn', 'ns')), ('RANK', ('nd',)), ('CONTROL', ('nc',)), ('DLM', ('nd', 'nm'))):
        top = sorted([n for n in O if np.isfinite(F[n][key])], key=lambda n: -F[n][key])[:5]
        print(f'   {key}: ' + '; '.join(f'{iso(n)} Kp {K.get(n, float("nan")):.1f}: {F[n][key]:+.3f} (' + ','.join(str(F[n][c]) for c in cnt) + f' meters; IRD {F[n]["IRD"]:+.1f}; DARK {F[n]["DARK"]:+.2f})' for n in top))
    for least in (5, 8, 10):
        v = np.array([F[n]['NLS'] for n in O if np.isfinite(F[n]['NLS']) and F[n]['nn'] >= least and F[n]['ns'] >= least]); print(f'   NORTH LESS SOUTH with {least} or more a side: {len(v)} nights; sd {v.std():.3f}; largest {np.sort(v)[-1]:+.3f}, second {np.sort(v)[-2]:+.3f}')
    for least in (8, 10, 12):
        v = np.array([F[n]['CONTROL'] for n in O if np.isfinite(F[n]['CONTROL']) and F[n]['nc'] >= least]); print(f'   CONTROL with {least} or more meters: {len(v)} nights; sd {v.std():.3f}; from {v.min():+.3f} to {v.max():+.3f}; second largest {np.sort(v)[-2]:+.3f}')
