# Where each active sky meter stood, by its own dusks and dawns, set against the place in its files' headers.
#   audit.py [DIR]     DIR holds <unit>_2025-12.dat and <unit>_2026-08.dat (default: data/, and then every unit of
#                      meta/active.txt is in the table; with a DIR, the units found in it: a trial)
# Measures: src/wl.py. Lines and marks: expectations-where.md.
# Two outputs from one loop. What is printed, and units.csv, are fit to publish: header positions to a tenth of a
# degree, no found position at all, every offset of a single unit to the nearest 10 km whatever its size, and the
# Sun's depths to a tenth of a degree. (The headers are public at full precision, so beside a header an offset is
# a position: a fine offset would give the found place back.) The lines' own middles and shares are printed fine.
# units_full.csv has everything at full precision and is not for publishing.
#
# For a unit, month by month (December 2025, August 2026):
#   USABLE: 10 passages or more at dusk and 10 or more at dawn (wl.crossings at magnitude 12.0).
#   its LONGITUDE: found with the latitude held at that month's own header's; taken only if that fit's middle depth
#     lies between 2 and 9 degrees and its spread is 0.35 degree or less. Failing that, with the latitude held at
#     the pooled fit's, if there is one. Failing that, none.
#   its EAST-WEST OFFSET: that longitude less its own header's, in km at the header's latitude.
# From the two months together:
#   AGREE: the two longitudes are within 50 km of each other, east-west.
#   PLACED: both months usable with a longitude, agreeing; the pooled fit (one depth of the Sun for both months) has
#     a middle depth between 2 and 9 and a spread of 0.35 or less, and keeps half or more of each month's dusks and
#     of its dawns; a header position in both files.
#   NOT WHERE ITS FILE SAYS, by longitude: in every month that has a longitude and a header position, more than
#     100 km east or west of that month's own header; and where both months have a longitude, they agree.
#   THE CLOCK: an offset in longitude within half a degree of a whole number of hours or of half hours (15 degrees
#     to the hour), other than none. Tried on a stray's offset (the mean of its months), and, for a unit whose
#     months disagree, on each month's own offset and on the difference between the months.
import sys, csv, os, glob, math
import numpy as np
sys.path.insert(0, '/home/agent1/where/src'); import wl
B = '/home/agent1/where/'; TRIAL = len(sys.argv) > 1; D = sys.argv[1] if TRIAL else B + 'data/'
MONTHS = ('2025-12', '2026-08'); MN = ('Dec', 'Aug')
SEEN = set(open(B + 'meta/seen.txt').read().split())
if TRIAL: units = sorted(set(os.path.basename(p).split('_')[0] for p in glob.glob(D + '/*_20*.dat')), key=lambda n: int(n[5:]))
else: units = [l.split(';')[0].strip() for l in open(B + 'meta/active.txt') if l.strip()]
def dlon(a, b): return ((a - b + 180) % 360) - 180
def ew(lat, dl): return 111.195 * math.cos(math.radians(lat)) * dl                       # km east for a difference of longitude at a latitude
def ok_fit(f): return f is not None and f['pen'] == 0 and f['sd'] <= 0.35
def valid(pos): return pos is not None and abs(pos[0]) <= 90 and abs(pos[1]) <= 360 and not (pos[0] == 0 and pos[1] == 0)
def coarse(x):                                                                           # km to the nearest 10, with its sign; nothing finer of a single unit goes out
    if x is None: return ''
    v = int(10 * round(x / 10)); return '0' if v == 0 else f'{v:+d}'
def coarse0(x): return '' if x is None else str(int(10 * round(x / 10)))
def hours(dl):
    """'' or the whole or half number of hours that a difference of longitude (degrees) lies within half a degree of"""
    if dl is None: return ''
    q = dl / 15.0
    if round(q) != 0 and abs(q - round(q)) * 15 <= 0.5: return f'{round(q):+d} h'
    h = dl / 7.5
    if round(h) != 0 and abs(h - round(h)) * 7.5 <= 0.5: return f'{round(h) / 2:+.1f} h'
    return ''
def halves(tc, k, latu, lon0):
    """km east from the longitude of the month's first half to that of its second, each half fitted alone; or None"""
    mid = np.median(tc); hv = []
    for sel in (tc < mid, tc >= mid):
        if (k[sel] > 0).sum() >= 5 and (k[sel] < 0).sum() >= 5:
            f2 = wl.locate(tc[sel], k[sel], fix_lat=latu, lon0=lon0); hv.append(f2['lon'] if ok_fit(f2) else None)
        else: hv.append(None)
    return ew(latu, dlon(hv[1], hv[0])) if (hv[0] is not None and hv[1] is not None) else None
rows = []; unread = []
for name in units:
    r = dict(unit=name, seen=name in SEEN, file=[False, False], unread=[False, False], info=[None, None], hdr=[None, None], use=[False, False], lon=[None, None], held=['', ''], halves=[None, None],
             found_n=[(0, 0), (0, 0)], kept_n=[(0, 0), (0, 0)], dep_h=[None, None], dd_h=[None, None], east=[None, None], pooled=None)
    TC, K = [None, None], [None, None]
    for i, mo in enumerate(MONTHS):
        p = f'{D}/{name}_{mo}.dat'
        if not os.path.exists(p): continue
        r['file'][i] = True
        try: t, m, P, pos, info = wl.read(p)
        except Exception as e: r['unread'][i] = True; unread.append(f'{name} {MN[i]} ({type(e).__name__})'); continue
        r['info'][i] = info; r['hdr'][i] = pos if valid(pos) else None
        tc, k = wl.crossings(t, m, 12.0) if len(t) >= 100 else (np.array([]), np.array([])); TC[i], K[i] = tc, k
        r['found_n'][i] = (int((k > 0).sum()), int((k < 0).sum())) if len(tc) else (0, 0)
        r['use'][i] = bool(len(tc) and (k > 0).sum() >= 10 and (k < 0).sum() >= 10)
    anyh = r['hdr'][1] or r['hdr'][0]
    if r['use'][0] and r['use'][1]:
        allk = np.concatenate(K); alltc = np.concatenate(TC); mon = np.concatenate([np.zeros(len(TC[0]), int), np.ones(len(TC[1]), int)])
        f = wl.locate(alltc, allk, lat0=anyh[0] if anyh else None, lon0=anyh[1] if anyh else None)
        if f is not None:
            r['pooled'] = f
            for i in range(2): r['kept_n'][i] = (int((f['keep'] & (mon == i) & (allk > 0)).sum()), int((f['keep'] & (mon == i) & (allk < 0)).sum()))
    pf = r['pooled'] if ok_fit(r['pooled']) else None
    for i in range(2):
        if not r['use'][i]: continue
        h = r['hdr'][i]
        if h is not None:
            f = wl.locate(TC[i], K[i], fix_lat=h[0], lon0=h[1])
            if ok_fit(f): r['lon'][i] = f['lon']; r['held'][i] = 'header'; latu = h[0]
            r['dep_h'][i], r['dd_h'][i] = wl.depths(TC[i], K[i], h[0], h[1])
        if r['lon'][i] is None and pf is not None:
            f = wl.locate(TC[i], K[i], fix_lat=pf['lat'], lon0=pf['lon'])
            if ok_fit(f): r['lon'][i] = f['lon']; r['held'][i] = 'found'; latu = pf['lat']
        if r['lon'][i] is not None:
            if h is not None: r['east'][i] = ew(h[0], dlon(r['lon'][i], h[1]))
            r['halves'][i] = halves(TC[i], K[i], latu, r['lon'][i])
        else:                                                                             # a usable month with no longitude: its halves each alone, in case the unit was moved within it
            g0 = h if h is not None else ((pf['lat'], pf['lon']) if pf is not None else None)
            if g0 is not None: r['halves'][i] = halves(TC[i], K[i], g0[0], g0[1])
    both = r['lon'][0] is not None and r['lon'][1] is not None
    latref = (r['hdr'][1] or r['hdr'][0] or ((pf['lat'], 0) if pf else (0, 0)))[0]
    r['apart'] = ew(latref, dlon(r['lon'][1], r['lon'][0])) if both else None                                                # km east from December's longitude to August's
    r['agree'] = '' if not both else ('yes' if abs(r['apart']) <= 50 else 'no')
    hd = (r['hdr'][0] is not None and r['hdr'][1] is not None); r['hd'] = hd
    r['same'] = '' if not hd else ('yes' if wl.km(r['hdr'][0][0], r['hdr'][0][1], r['hdr'][1][0], r['hdr'][1][1]) <= 1.0 else 'no')
    kept_ok = all(r['kept_n'][i][j] >= 0.5 * r['found_n'][i][j] for i in range(2) for j in range(2))
    placed = bool(pf is not None and both and r['agree'] == 'yes' and kept_ok and hd)
    if placed:
        h = r['hdr'][1]; r['off'] = wl.km(h[0], h[1], pf['lat'], pf['lon']); r['pe'] = ew(h[0], dlon(pf['lon'], h[1])); r['pn'] = 111.195 * (pf['lat'] - h[0])
    # which header each month's longitude fits, where the two headers differ
    r['fits'] = ['', '']
    if r['same'] == 'no':
        for i in range(2):
            if r['lon'][i] is None: continue
            own = abs(ew(r['hdr'][i][0], dlon(r['lon'][i], r['hdr'][i][1]))) <= 100; oth = abs(ew(r['hdr'][1 - i][0], dlon(r['lon'][i], r['hdr'][1 - i][1]))) <= 100
            r['fits'][i] = 'both' if (own and oth) else ('own' if own else ('other' if oth else 'neither'))
    e = [x for x in r['east'] if x is not None]                                           # the months that have a longitude and a header position
    r['stray'] = bool(e and all(abs(x) > 100 for x in e) and (r['agree'] != 'no'))
    r['followed'] = bool(r['agree'] == 'no' and r['same'] == 'no' and all(x in ('own', 'both') for x in r['fits']) and abs(ew(latref, dlon(r['hdr'][1][1], r['hdr'][0][1]))) > 50)
    # the offset in longitude beside whole and half hours of clock
    r['clock'] = ''
    dl = [dlon(r['lon'][i], r['hdr'][i][1]) if r['east'][i] is not None else None for i in range(2)]
    if r['stray']: r['clock'] = hours(float(np.mean([x for x in dl if x is not None])))
    elif r['agree'] == 'no' and not r['followed'] and hd:
        parts = [f'{MN[i]} {hours(dl[i])}' for i in range(2) if hours(dl[i])] + ([f"the difference {hours(dlon(r['lon'][1], r['lon'][0]))}"] if hours(dlon(r['lon'][1], r['lon'][0])) else [])
        r['clock'] = ', '.join(parts)
    nofile = not (r['file'][0] or r['file'][1]); inf = [x for x in r['info'] if x]
    if nofile: g = 'no file in either month'
    elif inf and all(x['rows'] == 0 and x['refused'] > 0 for x in inf): g = 'rows of another form'
    elif not (r['use'][0] or r['use'][1]): g = 'no usable month'
    elif not anyh: g = 'no header position'
    elif r['lon'][0] is None and r['lon'][1] is None: g = 'no longitude could be taken'
    elif placed: g = 'placed'
    elif both and not hd: g = 'a position in one file only'
    elif r['agree'] == 'no': g = 'months disagree'
    elif both: g = 'poor fit'
    elif r['use'][0] and r['use'][1]: g = 'a longitude in one month only'
    else: g = 'one month'
    r['group'] = g; r['placed'] = placed; rows.append(r)
# ---- the two tables
FULL = B + ('units_full_trial.csv' if TRIAL else 'units_full.csv'); PUB = B + ('units_trial.csv' if TRIAL else 'units.csv')
fm = lambda x, s: (format(x, s) if x is not None else '')
with open(FULL, 'w', newline='') as ff, open(PUB, 'w', newline='') as fp:
    wf, wp = csv.writer(ff), csv.writer(fp)
    wf.writerow(['NOT FOR PUBLISHING: full precision', 'unit', 'seen', 'group', 'hdr_lat_dec', 'hdr_lon_dec', 'hdr_lat_aug', 'hdr_lon_aug', 'lon_dec', 'lon_aug', 'found_lat', 'found_lon', 'off_km', 'east_km', 'north_km', 'dusk_less_dawn_at_header_dec', 'dusk_less_dawn_at_header_aug'])
    wp.writerow(['unit', 'seen_before', 'group', 'header_lat_to_0.1', 'header_lon_to_0.1', 'headers_same', 'model', 'stamp', 'usable_dec', 'usable_aug', 'passages_dec_dusk_dawn_found', 'passages_dec_kept', 'passages_aug_dusk_dawn_found',
                 'passages_aug_kept', 'latitude_held_dec', 'latitude_held_aug', 'east_km_dec_to_10', 'east_km_aug_to_10', 'months_apart_east_km_to_10', 'months_agree', 'fits_header_dec', 'fits_header_aug', 'second_half_less_first_east_km_dec_to_10',
                 'second_half_less_first_east_km_aug_to_10', 'placed_off_km_to_10', 'placed_east_km_to_10', 'placed_north_km_to_10', 'depth_to_0.1', 'spread', 'depth_at_header_dec_to_0.1', 'depth_at_header_aug_to_0.1',
                 'constant_dec', 'constant_aug', 'rows_dec', 'rows_aug', 'rows_refused', 'files_not_read', 'first_last_day_dec', 'first_last_day_aug', 'not_where_its_file_says_by_longitude', 'whole_or_half_hours'])
    for r in rows:
        h = r['hdr'][1] or r['hdr'][0]; pf = r['pooled'] if r['placed'] else None; nohdr = h is None; I = r['info']; hd = r['hd']
        wf.writerow(['', r['unit'], int(r['seen']), r['group']] + [fm(x, '.5f') for hh in r['hdr'] for x in (hh if hh else (None, None))] + ([fm(r['lon'][0], '.3f'), fm(r['lon'][1], '.3f')] if not nohdr else ['', ''])      # nothing of the place of a unit whose files give none
                    + ([fm(pf['lat'], '.3f'), fm(pf['lon'], '.3f'), fm(r['off'], '.1f'), fm(r['pe'], '+.1f'), fm(r['pn'], '+.1f')] if pf else [''] * 5) + ([fm(r['dd_h'][0], '+.3f'), fm(r['dd_h'][1], '+.3f')] if not nohdr else ['', '']))
        wp.writerow([r['unit'], int(r['seen']), r['group'], fm(h[0], '.1f') if h else '', fm(h[1], '.1f') if h else '', r['same'], (I[1] or I[0] or {}).get('model', ''), (I[1] or I[0] or {}).get('stamp', ''), int(r['use'][0]), int(r['use'][1]),
                     '%d %d' % r['found_n'][0], '%d %d' % r['kept_n'][0], '%d %d' % r['found_n'][1], '%d %d' % r['kept_n'][1], r['held'][0], r['held'][1], coarse(r['east'][0]), coarse(r['east'][1]),
                     coarse(r['apart']) if hd else '', r['agree'] if hd else '',                   # the months are set side by side only where both files give a position
                     r['fits'][0], r['fits'][1], coarse(r['halves'][0]), coarse(r['halves'][1]), coarse0(r.get('off')) if pf else '', coarse(r.get('pe')) if pf else '', coarse(r.get('pn')) if pf else '', fm(pf['depth'], '.1f') if pf else '', fm(pf['sd'], '.2f') if pf else '',
                     fm(r['dep_h'][0], '.1f'), fm(r['dep_h'][1], '.1f'),
                     fm(I[0]['zp'], '.2f') if I[0] and I[0]['zp'] is not None else '', fm(I[1]['zp'], '.2f') if I[1] and I[1]['zp'] is not None else '', I[0]['rows'] if I[0] else '', I[1]['rows'] if I[1] else '', sum(x['refused'] for x in I if x),
                     ' '.join(MN[i] for i in range(2) if r['unread'][i]), f"{I[0]['first']}-{I[0]['last']}" if I[0] and I[0]['first'] else '', f"{I[1]['first']}-{I[1]['last']}" if I[1] and I[1]['first'] else '', int(r['stray']), r['clock']])
# ---- what is printed (fit to publish)
print(f"units in the table: {len(rows)}" + ('' if TRIAL else ' (every unit folder of the listing that changed on or after 1 September 2026 and is named stars and a number)'))
print('Every offset of a single unit is to the nearest 10 km, and depths to a tenth of a degree. A unit shown at 100 may stand either side of the mark of 100 km, and one shown at 50 either side of 50; the flags and groups are reckoned on the fine figures.')
print('unit       seen  group                           east km Dec, Aug (apart)   placed: off km (east, north)  depth spread   passages kept/found Dec, Aug   flags')
for r in rows:
    if r['group'] in ('no file in either month',): continue
    flags = []; hd = r['hd']
    if r['same'] == 'no': flags.append('headers differ (fits: ' + '/'.join(x or '-' for x in r['fits']) + ')')
    if r['stray']: flags.append('NOT WHERE ITS FILE SAYS' + (f" (or its clock: {r['clock']})" if r['clock'] else ''))
    if r['followed']: flags.append('moved and the record followed')
    if r['clock'] and not r['stray']: flags.append(f"its place or its clock: {r['clock']}")
    I = r['info']
    if I[0] and I[1] and I[0]['zp'] is not None and I[1]['zp'] is not None and abs(I[0]['zp'] - I[1]['zp']) > 0.005: flags.append(f"constant changed {I[0]['zp']:.2f} to {I[1]['zp']:.2f}")
    if any(x and x['stamp'] != 'server' for x in I): flags.append('the header does not say the server stamped the time')
    if any(r['unread']): flags.append('a file could not be read (' + ' '.join(MN[i] for i in range(2) if r['unread'][i]) + ')')
    if any(x is not None and abs(x) > 50 for x in r['halves']): flags.append('moved within a month?')
    if 'found' in r['held']: flags.append('latitude held at the found one')
    pk = ' '.join(f"{r['kept_n'][i][0]}+{r['kept_n'][i][1]}/{r['found_n'][i][0]}+{r['found_n'][i][1]}" for i in range(2))
    print(f"{r['unit']:10s} {'yes' if r['seen'] else 'no ':3s}   {r['group'][:30]:30s}  {coarse(r['east'][0]):>6s} {coarse(r['east'][1]):>6s} ({(coarse(r['apart']) if hd else ''):>5s})   "
          + (f"{coarse0(r['off']):>6s} ({coarse(r['pe']):>5s}, {coarse(r['pn']):>5s})   {r['pooled']['depth']:.1f}  {r['pooled']['sd']:.2f}" if r['placed'] else ' ' * 36) + f"   {pk:26s}  " + '; '.join(flags), flush=True)
print('files that could not be read: ' + (f"{len(unread)}: " + '; '.join(unread) if unread else 'none'))
def verdict(ok, n, least): return f'void (fewer than {least}: {n})' if n < least else ('held' if ok else 'failed')
GROUPS = ('placed', 'a position in one file only', 'months disagree', 'poor fit', 'a longitude in one month only', 'one month', 'no longitude could be taken', 'no header position', 'no usable month', 'rows of another form', 'no file in either month')
NAME_NS = 1000.0                                                                          # km north or south beyond which a placed unit may be named as a place (a changed meter reached 550 in the checker's trials)
for tag, sel in (('UNITS NOT SEEN BEFORE (the lines)', lambda r: not r['seen']), ('UNITS SEEN BEFORE (for the eye; not lines)', lambda r: r['seen'])):
    R = [r for r in rows if sel(r)]; A = [r for r in R if r['placed'] and r['same'] == 'yes']
    print(f'\n{tag}: {len(R)} units; by group: ' + ', '.join(f"{g} {sum(r['group'] == g for r in R)}" for g in GROUPS) + f"; placed with the same header in both files: {len(A)}")
    off = np.array([r['off'] for r in A]); n = len(off); pe = np.array([r['pe'] for r in A]); pn = np.array([r['pn'] for r in A])
    print(f"L1. among placed units, the middle distance from the header's place to the found place is under 15 km: " + (f"{np.median(off):.1f} km ({n} units; the middle half {np.percentile(off, 25):.1f} to {np.percentile(off, 75):.1f}): " if n else '') + verdict(n > 0 and np.median(off) < 15, n, 30))
    if n: print(f"    (not lines: the middle offset without its sign, east-west {np.median(np.abs(pe)):.1f} km, north-south {np.median(np.abs(pn)):.1f} km; with its sign, east {np.median(pe):+.1f}, north {np.median(pn):+.1f})")
    print(f"L2. 85 per cent or more of placed units lie within 50 km: " + (f"{100 * (off <= 50).mean():.1f} per cent ({(off <= 50).sum()} of {n}): " if n else '') + verdict(n > 0 and (off <= 50).mean() >= 0.85, n, 30))
    L = [r for r in R if any(x is not None for x in r['east'])]; S = [r for r in L if r['stray']]
    print(f"L3. by longitude, between 1 and 8 per cent of the units with a longitude and a header position stand more than 100 km east or west of where their files say (a unit whose offset is a whole number of hours or half hours is counted with them): " + (f"{100 * len(S) / len(L):.1f} per cent ({len(S)} of {len(L)}): " if L else '') + verdict(bool(L) and 0.01 <= len(S) / len(L) <= 0.08, len(L), 30))
    Bm = [r for r in R if r['agree'] in ('yes', 'no')]; mv = [r for r in Bm if r['agree'] == 'no' and not r['followed']]; fo = [r for r in Bm if r['followed']]
    print(f"L4. of the units with a longitude in both months, under 4 per cent have the two more than 50 km apart east-west (those whose headers changed with them are among the units counted over, and are not counted as apart; a unit whose months differ by whole hours is counted as apart): " + (f"{100 * len(mv) / len(Bm):.1f} per cent ({len(mv)} of {len(Bm)}; moved and the record followed: {len(fo)}): " if Bm else '') + verdict(bool(Bm) and len(mv) / len(Bm) < 0.04, len(Bm), 30))
    print('    not where their files say, by longitude (unit: km east in Dec, Aug; whole or half hours of clock if the offset is so many): ' + ('; '.join(f"{r['unit']}: {coarse(r['east'][0]) or '-'}, {coarse(r['east'][1]) or '-'}" + (f" [its place or its clock: {r['clock']}]" if r['clock'] else '') for r in S) if S else 'none'))
    mvn = [r for r in mv if r['hd']]; mvu = len(mv) - len(mvn)
    print('    months more than 50 km apart (unit: km east from December to August; whole or half hours of clock if a month\'s offset or the difference is so many): ' + ('; '.join(f"{r['unit']}: {coarse(r['apart'])}" + (f" [its place or its clock: {r['clock']}]" if r['clock'] else '') for r in mvn) if mvn else 'none')
          + (f'; and {mvu} whose files do not both give a position, not named' if mvu else '') + ('; moved and the record followed: ' + ', '.join(r['unit'] for r in fo) if fo else ''))
    lonright = lambda r: all(abs(x) <= 100 for x in r['east'] if x is not None)
    ns = [r for r in A if 200 < abs(r['pn']) <= NAME_NS and lonright(r)]; far = [r for r in A if abs(r['pn']) > NAME_NS and lonright(r)]
    print(f"    (not a line: placed units found between 200 and {NAME_NS:.0f} km north or south with the longitude right: {len(ns)}; not named, since a change in the meter between the two months does the same. Beyond {NAME_NS:.0f} km: {len(far)}" + (': ' + '; '.join(f"{r['unit']} {coarse0(abs(r['pn']))} km {'north' if r['pn'] > 0 else 'south'}" for r in far) if far else '') + '.)')
    mid = [r for r in A if 50 < r['off'] <= 200 and not r['stray']]; print(f"    (not a line: placed units between 50 and 200 km from the header's place that are not in the list by longitude above: {len(mid)}; not named.)")
    nl = [r for r in R if r['group'] == 'no longitude could be taken']; print(f"    (units with a header position and a usable month from which no longitude could be taken: {len(nl)}; they are in no line and may stand far from their headers' places.)")
    nh = [r for r in R if r['group'] == 'no header position']; print(f"    (units whose files give no position: {len(nh)}; of them with both months usable and a good pooled fit: {sum(1 for r in nh if ok_fit(r['pooled']))}. Nothing of where they stand is written anywhere.)")
    dd = [x for r in R for x in r['dd_h'] if x is not None and r['group'] == 'placed' and r.get('off', 999) <= 50]
    if dd: print(f"    (not a line: dusk less dawn, the Sun's depth at the level, at the header's place, placed units within 50 km: the middle {round(float(np.median(dd)), 3) + 0.0:+.3f} degree, the middle half {np.percentile(dd, 25):+.3f} to {np.percentile(dd, 75):+.3f}, {len(dd)} unit-months)")
