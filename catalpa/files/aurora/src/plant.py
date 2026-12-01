# A made-up aurora on an ordinary night, to learn how large a real one must be for the two measures to see it.
# On one quiet night (the evening of 8 May 2024) every European meter gets an added light overhead that is the same
# for all (as an aurora's would be, whatever the meter's own sky): A times the light of a sky of 21.5 magnitudes,
# rising in a straight line from half of A at 21 UTC to one and a half times A at 03 UTC. Then the network's middle
# MEAN (net.py) and its SWING (common.py) for that night. The storm's nights stay masked and unread.
import sys, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net, common
MASK = [1591, 1592]; NIGHT = 1589; U, B, N, M0, OK, P = net.load(['2024-04', '2024-05', '2024-06']); K = net.kp_by_night()
eur = np.array([36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25 if u in P else False for u in U]); hrs = ((B * 300.0 / 3600.0 + 3) % 24) / 6.0          # 0 at 21 UTC ... 1 at 03 UTC
keep = lambda u, lev: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25 and lev >= 19
for A in (0.0, 0.15, 0.3, 0.6, 1.0):
    M = M0.copy(); s = eur & (N == NIGHT); M[s] = -2.5 * np.log10(10 ** (-0.4 * M0[s]) + A * (0.5 + np.clip(hrs[s], 0, 1)) * 10 ** (-0.4 * 21.5))
    R = net.meter_nights(U, B, N, M, OK, K, MASK, nights={NIGHT}); v = np.array([me for u, n, me, nb, lev in R if keep(u, lev)]); vd = np.array([me for u, n, me, nb, lev in R if keep(u, lev) and lev >= 20.5]); vm = np.array([me for u, n, me, nb, lev in R if keep(u, lev) and lev < 20.5])
    S = {k: v_ for k, v_ in common.series(U, B, N, M, OK, K, MASK, keep).items() if k[1] == NIGHT}; pr = common.profile(S, NIGHT)
    print(f'A = {A:.2f} (a sky of 21.5 magnitudes made brighter by {2.5 * np.log10(1 + 0.5 * A):.2f} to {2.5 * np.log10(1 + 1.5 * A):.2f} magnitude through the night): middle MEAN {np.median(v):+.3f} ({len(v)} meters); dark {np.median(vd):+.3f} ({len(vd)}), middling {np.median(vm):+.3f} ({len(vm)}); SWING {pr[1].max() - pr[1].min():.3f}', flush=True)
