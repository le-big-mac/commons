# The scoring of the sheet on the aurora of 10 to 11 May 2024 (and, with other arguments, of any other night).
# Measures (see net.py and common.py for how a meter's EXCESS and MEAN are made; reference nights are quiet nights only):
#   DARK      the middle MEAN of the European meters (36 to 52 N, 12 W to 25 E) whose quiet nights are 20.5 magnitudes or darker
#   MIDDLING  the same for those of 19 to 20.5 magnitudes
#   DARK LESS MIDDLING   an added light counts for more against a darker sky; weather does not behave so
#   NORTH LESS SOUTH     the middle MEAN of the meters at 42 N and beyond (level 19 or darker) less that of those at 36 to 42 N
#   SWING     how much the meters rise and fall together within the night (common.py)
#   CONTROL   the middle MEAN of the meters whose geomagnetic latitude is under 30 degrees either way (any longitude, level
#             19 or darker; a dipole with its pole at 80.7 N, 72.7 W): the aurora of a great storm reaches the southern
#             middle latitudes as it does the northern, so "south of 30 N" is not a place without one (the checker's)
#   score_storm.py NIGHT [NIGHT ...] months=2024-04,2024-05,2024-06 [mask=...] [profile]
# NIGHT is the evening's date (2024-05-10). Masked nights are never read. Prints by group only (no meter, no place).
import sys, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net, common
arg = lambda k, d=None: next((a[len(k) + 1:] for a in sys.argv[1:] if a.startswith(k + '=')), d)
nights = [(dt.date.fromisoformat(a) - net.E20).days for a in sys.argv[1:] if a[:2] == '20' and '=' not in a]; months = arg('months').split(','); mask = [int(x) for x in arg('mask', '').split(',') if x]
U, B, N, M, OK, P = net.load(months); K = net.kp_by_night(); R = net.meter_nights(U, B, N, M, OK, K, mask, nights=set(nights))
eu = lambda u: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25; keep = lambda u, lev: eu(u) and lev >= 19; gml = lambda u: abs(np.degrees(np.arcsin(np.sin(np.radians(P[u][0])) * np.sin(np.radians(80.7)) + np.cos(np.radians(P[u][0])) * np.cos(np.radians(80.7)) * np.cos(np.radians(P[u][1] + 72.7))))); S = common.series(U, B, N, M, OK, K, mask, keep)
med = lambda v: float(np.median(v)) if len(v) else float('nan')
for n in nights:
    r = [x for x in R if x[1] == n]; d = [me for u, x, me, nb, lev in r if eu(u) and lev >= 20.5]; m = [me for u, x, me, nb, lev in r if eu(u) and 19 <= lev < 20.5]
    no = [me for u, x, me, nb, lev in r if keep(u, lev) and P[u][0] >= 42]; so = [me for u, x, me, nb, lev in r if keep(u, lev) and P[u][0] < 42]; ct = [me for u, x, me, nb, lev in r if gml(u) < 30 and lev >= 19]; br = [me for u, x, me, nb, lev in r if eu(u) and lev < 19]
    pr = common.profile({k: v for k, v in S.items() if k[1] == n}, n)
    print(f'THE NIGHT OF THE EVENING OF {(net.E20 + dt.timedelta(days=n)).isoformat()} (largest Kp {K.get(n, float("nan")):.2f})')
    print(f'   DARK: {med(d):+.3f} ({len(d)} meters; quartiles {np.percentile(d, 25) if d else float("nan"):+.3f} to {np.percentile(d, 75) if d else float("nan"):+.3f}; share at +0.10 or more {100 * np.mean(np.array(d) >= 0.10) if d else float("nan"):.0f} in 100)')
    print(f'   MIDDLING: {med(m):+.3f} ({len(m)} meters); bright (under 19): {med(br):+.3f} ({len(br)} meters)')
    print(f'   DARK LESS MIDDLING: {med(d) - med(m):+.3f}' + ('' if len(d) >= 8 and len(m) >= 8 else '   (FEWER THAN 8 METERS IN A GROUP: void)'))
    print(f'   NORTH LESS SOUTH: {med(no) - med(so):+.3f} (north {med(no):+.3f}, {len(no)} meters; south {med(so):+.3f}, {len(so)} meters)')
    print(f'   SWING: ' + (f'{pr[1].max() - pr[1].min():.3f} ({pr[3]} meters; the profile is highest at {(pr[0][int(np.argmax(pr[1]))] * 5 / 60.0) % 24:.2f} h UTC and lowest at {(pr[0][int(np.argmin(pr[1]))] * 5 / 60.0) % 24:.2f} h)' if pr else 'no profile (fewer than 8 meters)'))
    print(f'   CONTROL (geomagnetic latitude under 30 degrees either way): {med(ct):+.3f} ({len(ct)} meters)' + ('' if len(ct) >= 8 else '   (FEWER THAN 8 METERS: void)'))
    for a in range(36, 52, 4):
        v = [me for u, x, me, nb, lev in r if eu(u) and lev >= 20.5 and a <= P[u][0] < a + 4]; print(f'      dark meters at {a} to {a + 4} N: {med(v):+.3f} ({len(v)})', end=';')
    print()
    if 'profile' in sys.argv and pr: print('   the profile (UTC hour: change from the night\'s own mean, magnitudes, + brighter; meters in the bin): ' + ' '.join(f'{(x * 5 / 60.0) % 24:05.2f}:{y:+.3f}({int(c)})' for x, y, c in list(zip(pr[0], pr[1], pr[2]))[::3]))
