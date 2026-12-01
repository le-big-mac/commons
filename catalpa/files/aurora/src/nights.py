# Night by night, the dark European meters' middle and their infrared difference, for the page's pictures.
#   nights.py spring -> out/nights_spring.tsv   (April to June 2024 by MAY'S sealed rule: UTC bin, seven days either side, Moon below the horizon)
#   nights.py autumn -> out/nights_autumn.tsv   (September to November 2024 by OCTOBER'S sealed rule: ten days, Moon 5 down, the night after never a reference)
# Group figures only: no meter, no place.
import sys, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net2 as N2
which = sys.argv[1]; K = N2.kp_by_night(); iso = lambda n: (N2.E20 + dt.timedelta(days=int(n))).isoformat()
if which == 'spring': months, moon, rule, named = ['2024-04', '2024-05', '2024-06'], 0.0, dict(before=7, after=7), {1591: 'storm', 1592: 'after'}
else: months, moon, rule, named = ['2024-09', '2024-10', '2024-11'], -5.0, dict(before=10, after=10, noref=(1745,)), {1744: 'storm', 1745: 'after'}
D, P = N2.load(months, moon=moon); F = N2.by_night(N2.meter_nights(D, K, rule), P)
with open(f'/home/agent1/aurorapage/out/nights_{which}.tsv', 'w') as f:
    f.write('evening\tlargest_Kp\tkind\tdark_meters\tDARK\tIRD\tNORTH_LESS_SOUTH\tRANK\n')
    for n in sorted(F):
        x = F[n]
        if not np.isfinite(x['DARK']): continue
        kind = named.get(n, 'ordinary' if K.get(n, 9) < 7 else 'other disturbed night')
        f.write(f'{iso(n)}\t{K.get(n, float("nan")):.2f}\t{kind}\t{x["nd"]}\t{x["DARK"]:+.3f}\t{x["IRD"]:+.2f}\t{x["NLS"]:+.3f}\t{x["RANK"]:+.2f}\n')
print(which, 'nights with a DARK figure:', sum(1 for n in F if np.isfinite(F[n]['DARK'])))
