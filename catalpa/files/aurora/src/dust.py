# AFTER THE SCORING (a look, not a test): was the air over Spain dusty or hazy around 7 May 2024? AERONET sun
# photometers (Version 3, Level 2.0, direct Sun), sites between 35 and 44.5 N, 10 W and 4 E, 25 April to 20 May 2024:
# for each site and day the mean aerosol optical depth at 500 nm (or 440 nm where 500 is missing) and the Angstrom
# exponent 440-870 nm (small = coarse particles: dust). Reads the file as fetched; prints by site and by day.
import csv, sys, datetime as dt, collections
import numpy as np
rows = list(csv.reader(open('/home/agent1/aurora/aeronet/iberia_2024-05_aod20_daily.txt', encoding='utf-8', errors='replace')))
hi = next(i for i, r in enumerate(rows) if r and r[0] == 'AERONET_Site'); h = rows[hi]; ix = {c: i for i, c in enumerate(h)}
ae = next(c for c in h if 'Angstrom' in c and '440-870' in c); lat = next(c for c in h if 'Latitude' in c); lon = next(c for c in h if 'Longitude' in c)
D = collections.defaultdict(lambda: collections.defaultdict(list)); pos = {}
for r in rows[hi + 1:]:
    if len(r) < len(h) - 5: continue
    try: d = dt.datetime.strptime(r[ix['Date(dd:mm:yyyy)']], '%d:%m:%Y').date(); a5 = float(r[ix['AOD_500nm']]); a4 = float(r[ix['AOD_440nm']]); e = float(r[ix[ae]])
    except ValueError: continue
    a = a5 if a5 > -900 else a4
    la, lo = float(r[ix[lat]]), float(r[ix[lon]])
    if a > -900 and 35 <= la <= 44.5 and -10 <= lo <= 4: D[r[0]][d].append((a, e if e > -900 else np.nan)); pos[r[0]] = (la, lo)          # the service sent every site in the world; the box is cut here
print(f'sites with data: {len(D)}; rows a site-day (so the file is {"daily means" if max(len(v) for s in D.values() for v in s.values()) == 1 else "all points"})')
days = [dt.date(2024, 5, 1) + dt.timedelta(days=i) for i in range(-3, 15)]
print('site (latitude, longitude to a tenth) | optical depth at 500 nm by day, ' + ' '.join(d.strftime('%d') for d in days) + ' | the middle of 25 April to 20 May')
for s in sorted(D, key=lambda s: pos[s][0]):
    m = {d: np.mean([a for a, e in v]) for d, v in D[s].items()}; med = np.median(list(m.values()))
    print(f'{s} ({pos[s][0]:.1f}, {pos[s][1]:.1f}) | ' + ' '.join(f'{m[d]:.2f}' if d in m else '  - ' for d in days) + f' | {med:.2f} ({len(m)} days)')
print('\nby day, over sites: how many sites; the middle optical depth; the middle Angstrom exponent; sites at twice their own middle or more')
south = [s for s in D if pos[s][0] < 40]
for label, sites in (('all sites', list(D)), ('sites south of 40 N', south)):
    print(label)
    for d in days:
        v = [(np.mean([a for a, e in D[s][d]]), np.nanmean([e for a, e in D[s][d]]), np.median([np.mean([a for a, e in x]) for x in D[s].values()])) for s in sites if d in D[s]]
        if v: print(f'   {d.isoformat()}: {len(v)} sites; optical depth {np.median([a for a, e, m in v]):.2f}; Angstrom exponent {np.nanmedian([e for a, e, m in v]):.2f}; at twice their middle or more: {sum(a >= 2 * m for a, e, m in v)}')
