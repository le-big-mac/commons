# Before sealing: the units whose August 2026 files were already on this machine from the twilight work, put through
# the sheet's own measures on their ORDINARY days only. Every row of 12 August is skipped as the file is read
# (ecl.read(path, drop_day=12)), before anything is computed, so nothing of the eclipse is seen here.
import sys, csv, glob, os
import numpy as np
sys.path.insert(0, '/home/agent1/eclipse/src'); import ecl
places = {p['name']: p for p in csv.DictReader(open('/home/agent1/eclipse/meta/circumstances.csv'))}
print('unit       class  firmware  rows (12 August skipped), valid   period s: 10 to 14 August, the month; row spacing   offset (night rows)   header position less list (km)   ordinary evenings: the Sun at the first valid row, that row   the depth of the Sun at which the unit reads 12.0, 13.0, 14.0 (evenings)   seconds of valid rows with the Sun more than 1 degree up, 10:00 to 21:00 UTC, by day (8, 9, 10, 11, 13, 14, 15, 16 August)')
for path in sorted(glob.glob('/home/agent1/night/data/ida2026/*_2026-08.dat')):
    name = os.path.basename(path).split('_')[0]
    if name not in places: continue
    p = places[name]; lat, lon = float(p['lat']), float(p['lon']); u = ecl.read(path, drop_day=12)
    ords = [x for x in (ecl.waking(u, lat, lon, d) for d in ecl.REF_DAYS) if x is not None]
    deps = [ecl.equivalent_depth(u, lat, lon, m) for m in (12.0, 13.0, 14.0)]
    up = []
    for d in ecl.REF_DAYS:
        k = (u.T >= ecl.sec(d, 10)) & (u.T <= ecl.sec(d, 21)) & ~np.isnan(u.M); up.append(int((ecl.sun_alt(u.T[k] - u.P / 2, lat, lon) > 1.0).sum() * u.P) if k.any() else 0)
    print(f"{name:10s} {p['class']:5s}  {u.info.get('firmware', '?'):7s}  {len(u.T):6d} {int((~np.isnan(u.M)).sum()):6d}   {u.P:5.1f} {u.P_month:5.1f}; {u.spacing:4.0f}   {u.off:+.3f} ({u.n_off})   {ecl.km(u.position[0], u.position[1], lat, lon) if u.position else float('nan'):.2f}   "
          + (f"{np.median([x[1] for x in ords]):+6.2f} {np.median([x[2] for x in ords]):6.2f} ({len(ords)})" if ords else 'none') + '   '
          + '  '.join((f'{d:5.2f} ({n})' if d is not None else f'  -   ({n})') for d, n, nb in deps) + '   ' + ' '.join(str(x) for x in up))
