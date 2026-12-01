# AFTER THE SCORING (not a test): why does May's storm night read only +0.09 against the evening of 7 May, when the
# night-by-night table has 7 May at +0.18 above its quiet nights and the storm night at +0.43? For the dark meters
# that have both evenings: each one's figure above its quiet nights on each evening (May's sealed rule and the Moon
# 5 degrees down), the step by the hour, and which bins the two evenings share. Group figures only.
import sys, datetime as dt, numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2, step as ST
K = ST.kp_by_night(); S_, B_ = 1591, 1588
for moon, label in ((-5.0, 'the Moon 5 degrees down (the step\'s rule)'), (0.0, 'the Moon below the horizon (May\'s sealed rule)')):
    D, P = N2.load(['2024-04', '2024-05', '2024-06'], moon=moon); lev = ST.levels(D, K); eu = lambda u: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25
    R = {(u, x): me for u, x, me, nb, l, ird in N2.meter_nights(D, K, dict(before=7, after=7), nights={S_, B_})}
    rows = [r for r in ST.meter_steps(D, lev, S_, S_ - B_) if eu(r[0]) and lev[r[0]] >= 20.5]; us = [r[0] for r in rows]
    both = [u for u in us if (u, S_) in R and (u, B_) in R]
    print(f'{label}: dark meters with a step from 7 May to the storm night: {len(rows)}; middle step {np.median([r[1] for r in rows]):+.3f}; shared bins a meter, middle {np.median([r[2] for r in rows]):.0f}')
    print(f'   of them with a figure above quiet nights on both evenings: {len(both)}; middle on the storm night {np.median([R[(u, S_)] for u in both]):+.3f}, on 7 May {np.median([R[(u, B_)] for u in both]):+.3f}; middle of the differences {np.median([R[(u, S_)] - R[(u, B_)] for u in both]):+.3f}; middle step of the same meters {np.median([r[1] for r in rows if r[0] in both]):+.3f}')
    allS = [me for (u, x), me in R.items() if x == S_ and eu(u) and u in lev and lev[u] >= 20.5]; allB = [me for (u, x), me in R.items() if x == B_ and eu(u) and u in lev and lev[u] >= 20.5]
    print(f'   all dark meters scored above quiet nights: the storm night {np.median(allS):+.3f} ({len(allS)}), 7 May {np.median(allB):+.3f} ({len(allB)})')
    lat = np.array([P[u][0] for u in us]); st = np.array([r[1] for r in rows])
    for a, b in ((36, 40), (40, 44), (44, 52)):
        q = (lat >= a) & (lat < b); print(f'      {a} to {b} N: {int(q.sum())} meters' + (f', middle step {np.median(st[q]):+.3f}' if q.sum() >= 3 else ''), end=';')
    print()
    H = ST.halfhours(D, lev, P, S_, S_ - B_, least=6); print('   the step by half hour (start UTC: meters, step): ' + ' '.join(f'{h % 24:04.1f}:{n},{s:+.2f}' for h, (n, s) in H.items() if n >= 6))
    for x, nm in ((S_, 'the storm night'), (B_, '7 May'), (S_ - 1, '9 May')):
        n = [int(np.isfinite(A[np.nonzero(un == x)[0][0]]).sum()) for u, (un, A, C) in D.items() if u in us and (un == x).any()]; print(f'      kept bins a meter on {nm}: middle {np.median(n):.0f} ({len(n)} meters)')
