# A LOOK (not a test): the bright quiet evening of 7 May 2024 in the meters. By May's sealed rule (UTC bin, quiet
# nights within seven days either side, Moon below the horizon): the groups' figures in magnitudes and as light, by
# latitude, and half hour by half hour; beside it the evenings of 6 and 8 May. Group figures only.
import sys, datetime as dt, numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2
K = N2.kp_by_night(); D, P = N2.load(['2024-04', '2024-05', '2024-06'], moon=0.0); R, S = N2.meter_nights(D, K, dict(before=7, after=7), series=True); lev = {u: l for u, x, me, nb, l, ird in R}
eu = lambda u: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25
def light(u, x):
    kb, ex = S[(u, x)]; i = int(np.nonzero(D[u][0] == x)[0][0]); m = D[u][1][i, kb + N2.KOFF]; return float(np.mean(10 ** (-0.4 * m) - 10 ** (-0.4 * (m + ex))) / 10 ** (-0.4 * 21.5))
for x, nm in ((1587, '6 May'), (1588, '7 May'), (1589, '8 May'), (1591, '10 May (the storm night)')):
    rows = [r for r in R if r[1] == x and eu(r[0])]; print(f'THE EVENING OF {nm} 2024 (largest Kp {K.get(x, float("nan")):.2f})')
    for label, sel in (('dark (20.5 or darker)', lambda l: l >= 20.5), ('middling (19 to 20.5)', lambda l: 19 <= l < 20.5), ('bright (under 19)', lambda l: l < 19)):
        g = [r for r in rows if sel(r[4])]
        if len(g) >= 5: print(f'   {label}: {len(g)} meters; middle excess {np.median([r[2] for r in g]):+.3f} mag ({sum(r[2] > 0 for r in g)} brighter); as light {np.median([light(r[0], x) for r in g]):+.3f} of a sky of 21.5; infrared difference {np.nanmedian([r[5] for r in g]):+.1f} degrees')
    d = [r for r in rows if r[4] >= 20.5]
    for a, b in ((36, 40), (40, 44), (44, 52)):
        g = [r for r in d if a <= P[r[0]][0] < b]
        if len(g) >= 3: print(f'      dark meters at {a} to {b} N: {len(g)}; middle excess {np.median([r[2] for r in g]):+.3f}; as light {np.median([light(r[0], x) for r in g]):+.3f}')
    for a, b, nm2 in ((-12, -4, '12 W to 4 W'), (-4, 4, '4 W to 4 E'), (4, 25, 'east of 4 E')):
        g = [r for r in d if a <= P[r[0]][1] < b]
        if len(g) >= 3: print(f'      dark meters at {nm2}: {len(g)}; middle excess {np.median([r[2] for r in g]):+.3f}')
    hh = []
    for h in range(40, 58):
        v = []
        for r in d:
            kb, ex = S[(r[0], x)]; q = (kb >= h * 6) & (kb < h * 6 + 6)
            if q.sum() >= 3: v.append(ex[q].mean())
        if len(v) >= 8: hh.append(f'{(h % 48) / 2.0:04.1f}:{np.median(v):+.2f}({len(v)})')
    print('   dark meters half hour by half hour (start UTC: middle excess (meters)): ' + ' '.join(hh))
