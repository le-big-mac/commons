# AFTER THE SCORING (not a test): the dark European meters' excess half hour by half hour on the two storm nights,
# beside GFZ's half-hourly index Hp30 (Yamazaki and others 2024; data doi 10.5880/Hpo.0003, CC BY 4.0).
# May's night by May's sealed rule, October's by October's. Group figures only.
import sys, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2
K = N2.kp_by_night(); HP = {}
for l in open('/home/agent1/aurora/hp/Hp30_ap30_complete_series.txt'):
    if l[0] == '#' or l[:4] != '2024': continue
    w = l.split(); HP[(dt.date(int(w[0]), int(w[1]), int(w[2])), float(w[3]))] = (float(w[7]), float(w[8]))
for name, months, moon, rule, night in (('the evening of 10 May 2024 (May\'s rule)', ['2024-04', '2024-05', '2024-06'], 0.0, dict(before=7, after=7), 1591), ('the evening of 10 October 2024 (October\'s rule)', ['2024-09', '2024-10', '2024-11'], -5.0, dict(before=10, after=10, noref=(1745,)), 1744),
                                        ('the evening of 7 October 2024 (October\'s rule; Kp 7.00)', ['2024-09', '2024-10', '2024-11'], -5.0, dict(before=10, after=10, noref=(1745,)), 1741), ('the evening of 12 September 2024 (October\'s rule; Kp 7.00)', ['2024-09', '2024-10', '2024-11'], -5.0, dict(before=10, after=10, noref=(1745,)), 1716)):
    D, P = N2.load(months, moon=moon); R, S = N2.meter_nights(D, K, rule, series=True); lev = {u: l for u, x, me, nb, l, ird in R}
    dark = [u for (u, x) in S if x == night and 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25 and lev[u] >= 20.5]; d0 = N2.E20 + dt.timedelta(days=night)
    print(f'{name}: {len(dark)} dark meters\n   half hour from (UTC) | meters | excess, magnitudes (middle) | as light, in skies of 21.5 (middle) | Hp30 | ap30')
    for h in range(36, 60):          # half hours from 18 h UTC of the evening to 06 h
        v, w = [], []
        for u in dark:
            kb, ex = S[(u, night)]; q = (kb >= h * 6) & (kb < h * 6 + 6)
            if q.sum() >= 3:
                v.append(ex[q].mean()); i = int(np.nonzero(D[u][0] == night)[0][0]); m = D[u][1][i, kb[q] + N2.KOFF]; w.append(float(np.mean(10 ** (-0.4 * m) - 10 ** (-0.4 * (m + ex[q]))) / 10 ** (-0.4 * 21.5)))
        day = d0 + dt.timedelta(days=h // 48); hh = (h % 48) / 2.0; hp = HP.get((day, hh), (float('nan'), float('nan')))
        print(f'   {hh:04.1f} | {len(v):2d} | ' + (f'{np.median(v):+.3f} | {np.median(w):+.3f}' if len(v) >= 8 else '   -   |    -  ') + f' | {hp[0]:.2f} | {hp[1]:.0f}')
