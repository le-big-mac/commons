# Does it matter that the storm night of October has its reference nights almost all on one side, five to ten days
# before it? On the ordinary nights in hand: DARK with reference nights only 5 to 10 days BEFORE, at the same UTC bin
# and at the same sidereal bin; and the same with reference nights only 5 to 10 days AFTER. (Moon 5 degrees down.)
import sys, numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2
K = N2.kp_by_night()
for label, months in (('autumn', ['2024-09', '2024-11']), ('spring', ['2024-04', '2024-05', '2024-06'])):
    D, P = N2.load(months, moon=-5.0)
    for name, rule in (('UTC bin, 5 to 10 days before', dict(before=10, after=-1, skip=4)), ('sidereal bin, 5 to 10 days before', dict(before=10, after=-1, skip=4, sidereal=True)),
                       ('UTC bin, 5 to 10 days after', dict(before=-1, after=10, skip=4)), ('sidereal bin, 5 to 10 days after', dict(before=-1, after=10, skip=4, sidereal=True))):
        F = N2.by_night(N2.meter_nights(D, K, rule), P); d = np.array([F[n]['DARK'] for n in F if K.get(n, 9) < 7 and n not in (1591, 1592) and np.isfinite(F[n]['DARK'])]); m = np.array([F[n]['MIDDLING'] for n in F if K.get(n, 9) < 7 and n not in (1591, 1592) and np.isfinite(F[n]['MIDDLING'])])
        print(f'{label}, {name}: DARK on {len(d)} ordinary nights: mean {d.mean():+.3f}, middle {np.median(d):+.3f}, sd {d.std():.3f}, largest {d.max():+.3f}; MIDDLING on {len(m)}: mean {m.mean():+.3f}, sd {m.std():.3f}')
