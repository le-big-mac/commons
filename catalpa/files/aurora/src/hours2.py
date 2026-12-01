# AFTER THE SCORING (not a test), made after the fresh reader asked why the page's second picture and its "a fifth"
# did not agree: the dark European meters half hour by half hour on each storm night AND on the evening before it,
# each against the same quiet reference nights (May by May's sealed rule, October by October's), and the storm night
# less the evening before for the meters that have both in that half hour. Group figures only.
import sys, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2
K = N2.kp_by_night()
for name, months, moon, rule, night in (('May 2024 (May\'s rule)', ['2024-04', '2024-05', '2024-06'], 0.0, dict(before=7, after=7), 1591), ('October 2024 (October\'s rule)', ['2024-09', '2024-10', '2024-11'], -5.0, dict(before=10, after=10, noref=(1745,)), 1744)):
    D, P = N2.load(months, moon=moon); R, S = N2.meter_nights(D, K, rule, series=True); lev = {u: l for u, x, me, nb, l, ird in R}
    dark = lambda u: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25 and lev[u] >= 20.5
    def half(u, x, h):
        if (u, x) not in S: return None
        kb, ex = S[(u, x)]; q = (kb >= h * 6) & (kb < h * 6 + 6); return float(ex[q].mean()) if q.sum() >= 3 else None
    us = sorted({u for (u, x) in S if x in (night, night - 1) and dark(u)})
    print(f'{name}: the storm night (evening of {(N2.E20 + dt.timedelta(days=night)).isoformat()}) and the evening before; dark meters with a figure on the storm night {sum((u, night) in S for u in us)}, on the evening before {sum((u, night - 1) in S for u in us)}, on both {sum((u, night) in S and (u, night - 1) in S for u in us)}')
    print('   half hour from (UTC) | storm night: meters, excess (middle) | evening before: meters, excess (middle) | meters with both: how many, storm less before (middle), how many brighter on the storm night')
    for h in range(40, 58):
        a = {u: half(u, night, h) for u in us}; b = {u: half(u, night - 1, h) for u in us}; va = [v for v in a.values() if v is not None]; vb = [v for v in b.values() if v is not None]; both = [a[u] - b[u] for u in us if a[u] is not None and b[u] is not None]
        f = lambda v: f'{len(v):2d}, ' + (f'{np.median(v):+.3f}' if len(v) >= 8 else '  -   ')
        print(f'   {(h % 48) / 2.0:04.1f} | {f(va)} | {f(vb)} | {len(both):2d}, ' + (f'{np.median(both):+.3f}, {int(np.sum(np.array(both) > 0))}' if len(both) >= 8 else '  -'))
    ma = {u: next(me for uu, x, me, nb, l, ird in R if uu == u and x == night) for u in us if (u, night) in S}; mb = {u: next(me for uu, x, me, nb, l, ird in R if uu == u and x == night - 1) for u in us if (u, night - 1) in S}
    c = [ma[u] - mb[u] for u in ma if u in mb]; print(f'   over the night: storm night middle {np.median(list(ma.values())):+.3f} ({len(ma)}), evening before {np.median(list(mb.values())):+.3f} ({len(mb)}); meters with both {len(c)}: storm less before, middle {np.median(c):+.3f}')
