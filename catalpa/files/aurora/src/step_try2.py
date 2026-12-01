# More of the dry run on the six months of 2024: what the NORTH group's largest ordinary steps are made of, the hour
# measure on meters of level 19 or darker, and a made-up light (the same at every meter) put into ordinary evenings.
import sys, datetime as dt, numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2, step as ST
K = ST.kp_by_night(); iso = lambda n: (ST.E20 + dt.timedelta(days=int(n))).isoformat()[5:]
for label, months, storm in (('spring 2024', ['2024-04', '2024-05', '2024-06'], 1591), ('autumn 2024', ['2024-09', '2024-10', '2024-11'], 1744)):
    D, P = N2.load(months, moon=-5.0); lev = ST.levels(D, K); nights = sorted({int(x) for un, A, C in D.values() for x in un}); O = [x for x in nights if K.get(x, 9) < 5 and K.get(x - 1, 9) < 5]
    F = {x: ST.group(ST.meter_steps(D, lev, x), lev, P) for x in nights}
    top = sorted([x for x in O if np.isfinite(F[x]['NORTH'])], key=lambda x: -F[x]['NORTH'])[:4]; print(f'{label}: the largest ordinary NORTH steps: ' + '; '.join(f'{iso(x)}: {F[x]["NORTH"]:+.3f} ({F[x]["nn"]} meters, {F[x]["nup"]} brighter)' for x in top))
    for least in (6, 8, 10):
        v = np.array([F[x]['NORTH'] for x in O if np.isfinite(F[x]['NORTH']) and F[x]['nn'] >= least]); print(f'   NORTH with {least} meters or more: {len(v)} ordinary pairs; sd {v.std():.3f}; 95th percentile {np.percentile(v, 95):+.3f}; largest {v.max():+.3f}')
    eu19 = lambda u: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25 and lev[u] >= 19
    def hourfig(x, h0):
        r = [q for q in ST.meter_steps(D, lev, x, 1, hour=h0) if eu19(q[0])]; return (float(np.median([q[1] for q in r])), len(r), sum(q[1] > 0 for q in r)) if len(r) >= 8 else (float('nan'), len(r), 0)
    for h0 in ((22.5, 23.0, 23.5, 24.0) if storm == 1591 else (23.0, 23.5, 24.0, 24.5)):
        s = hourfig(storm, h0); v = np.array([hourfig(x, h0)[0] for x in O]); v = v[np.isfinite(v)]
        print(f'   the hour from {h0 % 24:04.1f} h UTC, meters of level 19 or darker: the storm night {s[0]:+.3f} ({s[1]} meters, {s[2]} brighter); ordinary pairs {len(v)}: sd {v.std():.3f}, 95th percentile {np.percentile(v, 95):+.3f}, largest {v.max():+.3f}; above the storm night {int((v > s[0]).sum())}')
    # a made-up light, the same at every meter, on five ordinary evenings with many dark meters
    best = sorted([x for x in O if np.isfinite(F[x]['STEP'])], key=lambda x: -F[x]['nd'])[:5]; v0 = np.array([F[x]['STEP'] for x in O if np.isfinite(F[x]['STEP'])])
    for A_ in (0.1, 0.2, 0.3):
        res = []
        for x in best:
            D2 = {u: (un, A.copy(), C) for u, (un, A, C) in D.items()}
            for u, (un, A, C) in D2.items():
                i = np.nonzero(un == x)[0]
                if len(i): A[i[0]] = -2.5 * np.log10(10 ** (-0.4 * A[i[0]]) + A_ * 10 ** (-0.4 * 21.5))
            f = ST.group(ST.meter_steps(D2, lev, x), lev, P); res.append((f['STEP'], int((v0 > f['STEP']).sum()), F[x]['STEP']))
        print(f'   made-up light of {A_} of a sky of 21.5 on five ordinary evenings: STEP ' + ', '.join(f'{a:+.3f} (was {c:+.3f}; {b} of {len(v0)} ordinary pairs above)' for a, b, c in res))
