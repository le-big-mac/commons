# After scoring: the same measures as src/score.py (the sealed program is not changed), written out unit by unit as a
# table for the pictures and the page: score_units.csv. Nothing here decides a line. No header text is copied except
# the firmware version; no name of a person, no address.
import sys, csv, os
import numpy as np
sys.path.insert(0, '/home/agent1/eclipse/src'); import geom, ecl
B = '/home/agent1/eclipse/'; D = B + 'data/'
places = list(csv.DictReader(open(B + 'meta/circumstances.csv'))); eph = geom.Eph(*geom.load())
model = {w[0].strip(): w[1] for w in (l.rstrip('\n').split(';') for l in open(B + 'meta/probe_2026-08.txt')) if len(w) >= 6}
pts = [(p['name'], float(p['lat']), float(p['lon'])) for p in places]; PLACE = ecl.groups(pts, 10.0); REGION = ecl.groups(pts, 100.0)
NOTE = {'stars17': 'not at its listed place: by its own dusks and dawns it stood about 440 km east, inside the path (found after scoring)', 'stars433': 'not at its listed place: its twilights fit a place far to the south-west (found after scoring)', 'stars4000': 'dimmed about 580 times until 15 August (found after scoring)', 'stars795': 'its zero-point column is 18 magnitudes off: its magnitudes mean nothing by themselves'}
out = csv.writer(open(B + 'score_units.csv', 'w', newline=''))
out.writerow(['unit', 'class', 'place', 'region', 'lat', 'lon', 'used', 'why_not', 'flagged', 'period_s', 'offset', 'light_left_at_max', 'totality_s', 'sun_alt_at_max', 't_max_utc', 'mid_utc',
              'first_valid_utc', 'first_valid_sun_alt', 'first_valid_light_left', 'ordinary_first_valid_sun_alt', 'darkest_mag', 'darkest_stamp_utc', 'darkest_mid_less_mid_s', 'darkest_light_left', 'depth_deg', 'evenings', 'minutes_after_sunset',
              'shift_s', 'shift_rms', 'shift_rows', 'drift_mag_per_min', 'shift_no_drift_s', 'shift_instants_s', 'floor_mag', 'sky_scale_mag', 'columns', 'slope', 'slope_rows', 'slope_1pc', 'limit_mag', 'note'])
for p in places:
    name = p['name']; path = f"{D}/{name}_2026-08.dat"; lat, lon, h = float(p['lat']), float(p['lon']), float(p['height_m'])
    base = [name, p['class'], PLACE[name], REGION[name], p['lat'], p['lon']]
    if model.get(name) != 'TESS-W': out.writerow(base + ['no', 'four channels']); continue
    if not os.path.exists(path): out.writerow(base + ['no', 'no file']); continue
    try: u = ecl.read(path)
    except ValueError: out.writerow(base + ['no', 'header']); continue
    if u.position is None or ecl.km(u.position[0], u.position[1], lat, lon) > 1.0: out.writerow(base + ['no', 'position']); continue
    if not ecl.alive(u): out.writerow(base + ['no', 'not alive on 12 August' if len(u.T) > 100 else 'no rows']); continue
    L = ecl.Light(eph, lat, lon, h); P = u.P; w = ecl.waking(u, lat, lon, 12)
    ords = [x for x in (ecl.waking(u, lat, lon, d) for d in ecl.REF_DAYS) if x is not None]; clock = L.tmax - ecl.sec(12)
    flag = max(ecl.sun_up_seconds(u, lat, lon, d, clock) for d in ecl.REF_DAYS) >= 180
    d = ecl.darkest(L, u); dep, nev, nb = ecl.equivalent_depth(u, lat, lon, d[0]) if d else (None, 0, 0); fl = float(p['total_s']) > 0
    f1 = ecl.fit_shift(L, u.T, u.M, P, trend=True, floor=fl); f0 = ecl.fit_shift(L, u.T, u.M, P, floor=fl); fi = ecl.fit_shift(L, u.T, u.M, 0.0, trend=True, floor=fl); sl = ecl.fit_slope(L, u.T, u.M, P); sl1 = ecl.fit_slope(L, u.T, u.M, P, lo=0.01)
    lim = float(np.nanmin(u.M[(u.T >= ecl.sec(8)) & (u.T < ecl.sec(17))])) if np.any(~np.isnan(u.M)) else None
    g = lambda x, fmt: (format(x, fmt) if x is not None else '')
    out.writerow(base + ['yes', '', int(flag), g(P, '.1f'), g(u.off, '+.3f'), p['light_left'], p['total_s'], p['sun_alt'], p['t_max'], ecl.hms(L.mid),
                         ecl.hms(w[0]) if w else '', g(w[1], '+.2f') if w else '', g(float(L.at(w[0])), '.5f') if w else '', g(float(np.median([x[1] for x in ords])), '+.2f') if len(ords) >= 3 else '',
                         g(d[0], '.2f') if d else '', ecl.hms(d[1]) if d else '', g(d[1] - P / 2 - L.mid, '+.0f') if d else '', g(float(L.mean(d[1], P)), '.6f') if d else '', g(dep, '.2f'), nev, g(ecl.minutes_after_sunset(lat, lon, dep), '.1f') if dep is not None else '',
                         g(f1[0], '+.0f') if f1 else '', g(f1[1], '.3f') if f1 else '', f1[5] if f1 else '', g(f1[4], '+.2f') if f1 else '', g(f0[0], '+.0f') if f0 else '', g(fi[0], '+.0f') if fi else '',
                         g(-2.5 * np.log10(f1[3]), '.2f') if (f1 and f1[3] > 0) else '', g(-2.5 * np.log10(f1[2]), '.2f') if f1 else '', g(ecl.columns(u, d[2]), '+.2f') if (d and ecl.columns(u, d[2]) is not None) else '',
                         g(sl[0], '.3f') if sl else '', sl[2] if sl else '', g(sl1[0], '.3f') if sl1 else '', g(lim, '.2f'), NOTE.get(name, '')])
print('written: score_units.csv')
