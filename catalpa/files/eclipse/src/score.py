# The sheet on the eclipse of 12 August 2026 as the network's photometers recorded it, scored.
#   score.py [DIR]     DIR holds the monthly files <name>_2026-08.dat (default: data/)
# The units, their classes and the computed times are those of meta/circumstances.csv (src/stations.py, geometry only).
# Measures: src/ecl.py. Lines and marks: expectations-eclipse.md. Every figure the sheet reads is printed here.
import sys, csv, os
import numpy as np
sys.path.insert(0, '/home/agent1/eclipse/src'); import geom, ecl
B = '/home/agent1/eclipse/'; D = sys.argv[1] if len(sys.argv) > 1 else B + 'data/'
places = list(csv.DictReader(open(B + 'meta/circumstances.csv'))); eph = geom.Eph(*geom.load())
model = {w[0].strip(): w[1] for w in (l.rstrip('\n').split(';') for l in open(B + 'meta/probe_2026-08.txt')) if len(w) >= 6}
pts = [(p['name'], float(p['lat']), float(p['lon'])) for p in places]; PLACE = ecl.groups(pts, 10.0); REGION = ecl.groups(pts, 100.0)
print(f"units listed: {len(places)}; places (units within 10 km joined): {len(set(PLACE.values()))}; regions (within 100 km): {len(set(REGION.values()))}")
rows = []
print('unit        class place  period (month)  offset (night rows)  alive seq  | first valid row 12 Aug (UTC, Sun up, light left) | ordinary: Sun at first valid | Sun-up seconds near max: 12 Aug; ordinary days | darkest (mag, stamped, middle of its period less mid) | as depth (evenings; too bright) | shift: means+drift (rms, n; drift), means no drift, instants+drift | floor | columns | slope (n)')
for p in places:
    name = p['name']; path = f"{D}/{name}_2026-08.dat"; lat, lon, h = float(p['lat']), float(p['lon']), float(p['height_m'])
    r = dict(name=name, cls=p['class'], place=PLACE[name], region=REGION[name], light_left=float(p['light_left']), total=float(p['total_s']), use=False)
    rows.append(r)
    if model.get(name) != 'TESS-W': print(f"{name:11s} {p['class']:5s} left out: the list has it as {model.get(name)} (four channels)"); continue
    if not os.path.exists(path): print(f"{name:11s} {p['class']:5s} left out: no file"); continue
    try: u = ecl.read(path)
    except ValueError as e: print(f"{name:11s} {p['class']:5s} left out: {e}"); continue
    if u.position is None or ecl.km(u.position[0], u.position[1], lat, lon) > 1.0: print(f"{name:11s} {p['class']:5s} left out: the header's position {u.position} is not the list's"); continue
    L = ecl.Light(eph, lat, lon, h); P = u.P; r['P'] = P; r['alive'] = ecl.alive(u); r['use'] = r['alive']
    w = ecl.waking(u, lat, lon, 12); r['wake'] = w; r['wake_light'] = float(L.at(w[0])) if w else None
    ords = [x for x in (ecl.waking(u, lat, lon, d) for d in ecl.REF_DAYS) if x is not None]; r['wake_ord'] = float(np.median([x[1] for x in ords])) if len(ords) >= 3 else None
    clock = L.tmax - ecl.sec(12); r['up12'] = ecl.sun_up_seconds(u, lat, lon, 12, clock); r['up_ord'] = [ecl.sun_up_seconds(u, lat, lon, d, clock) for d in ecl.REF_DAYS]
    r['flag'] = max(r['up_ord']) >= 180
    d = ecl.darkest(L, u); r['dark'] = d; r['mid'] = L.mid
    if r['total'] > 0:
        c2 = L.mid - r['total'] / 2; c3 = L.mid + r['total'] / 2; r['in_totality'] = bool(((u.T >= c2) & (u.T <= c3 + P) & ~np.isnan(u.M)).any())
    else: r['in_totality'] = False
    r['depth'], r['n_ev'], r['n_bright'] = ecl.equivalent_depth(u, lat, lon, d[0]) if d else (None, 0, 0)
    r['minutes'] = ecl.minutes_after_sunset(lat, lon, r['depth']) if r['depth'] is not None else None
    fl = r['total'] > 0
    r['fit'] = ecl.fit_shift(L, u.T, u.M, P, floor=fl); r['fit0_tr'] = ecl.fit_shift(L, u.T, u.M, 0.0, trend=True, floor=fl); r['fit_tr'] = ecl.fit_shift(L, u.T, u.M, P, trend=True, floor=fl)
    r['cols'] = ecl.columns(u, d[2]) if d else None
    r['slope'] = ecl.fit_slope(L, u.T, u.M, P); r['slope1'] = ecl.fit_slope(L, u.T, u.M, P, lo=0.01); r['n_off'] = u.n_off
    f = lambda x, n=0: (f"{x[n]:+5.0f}" if x else '   - ')
    print(f"{name:11s} {p['class']:5s} {r['place']:3d}   {P:5.1f} ({u.P_month if u.P_month is not None else float('nan'):5.1f})  {u.off:+.3f} ({u.n_off:4d})  {'yes' if r['alive'] else 'no ':3s}  {'ok ' if ecl.seq_steady(u) else 'falls'} | "
          + (f"{ecl.hms(w[0])} {w[1]:+6.2f} {100 * r['wake_light']:7.3f}%" if w else 'none'.ljust(25)) + ' | ' + (f"{r['wake_ord']:+6.2f}" if r['wake_ord'] is not None else '   -  ') + ' | '
          + f"{r['up12']:5.0f}; {' '.join(f'{x:.0f}' for x in r['up_ord'])}{' FLAGGED' if r['flag'] else ''}" + ' | ' + (f"{d[0]:6.2f} {ecl.hms(d[1])} {d[1] - P / 2 - L.mid:+5.0f}" if d else 'none'.ljust(21)) + ' | '
          + (f"{r['depth']:5.2f} ({r['n_ev']}; {r['n_bright']})" if r['depth'] is not None else f"  -   ({r['n_ev']}; {r['n_bright']})") + ' | '
          + f"{f(r['fit_tr'])}" + (f" ({r['fit_tr'][1]:.2f}, {r['fit_tr'][5]}; {r['fit_tr'][4]:+.2f})" if r['fit_tr'] else '') + f", {f(r['fit'])}, {f(r['fit0_tr'])}" + ' | '
          + (f"{-2.5 * np.log10(r['fit_tr'][3]):.2f}" if (r['fit_tr'] and r['fit_tr'][3] > 0) else '  -  ') + ' | ' + (f"{r['cols']:+.2f}" if r['cols'] is not None else '  -  ') + ' | ' + (f"{r['slope'][0]:.2f} ({r['slope'][2]})" if r['slope'] else '  -  '), flush=True)
def by(rs, key, group='place'):
    """one figure for each place (or region): the middle over its units that give one"""
    out = {}
    for r in rs:
        v = key(r)
        if v is not None: out.setdefault(r[group], []).append(v)
    return {s: float(np.median(v)) for s, v in out.items()}
def verdict(ok, n, least): return f'void (fewer than {least}: {n})' if n < least else ('held' if ok else 'failed')
def mid_of(d): v = np.array(sorted(d.values())); return (float(np.median(v)) if len(v) else float('nan')), v
def lines(live):
    IN = [r for r in live if r['cls'] == 'IN']; LONG = [r for r in IN if r['total'] >= 85]; SHORT = [r for r in IN if r['total'] < 75]; OUT = [r for r in live if r['cls'] in ('NEAR', 'FAR')]
    a = by(IN, lambda r: 1.0 if r['in_totality'] else 0.0); n = len(a); k = sum(1 for v in a.values() if v >= 0.5)
    print(f"A1. of the places inside the path, nine in ten or more give a valid row that takes in some of totality: {k} of {n}: {verdict(n > 0 and k >= 0.9 * n, n, 5)}")
    m15 = [r for r in OUT if 0.01 <= r['light_left'] <= 0.05]
    a2 = by(m15, lambda r: 1.0 if r['up12'] >= 180 else 0.0); reg = {}                 # a place counts when half or more of its units give it; a region when half or more of its places count
    for r in m15:
        if r['place'] in a2: reg.setdefault(r['region'], {})[r['place']] = 1.0 if a2[r['place']] >= 0.5 else 0.0
    a = {g: float(np.mean(list(v.values()))) for g, v in reg.items()}; n = len(a); k = sum(1 for v in a.values() if v >= 0.5)
    ctrl = [x for r in m15 for x in r['up_ord']]
    print(f"A2. of the regions outside with 1 to 5 per cent of the light left at the most, half or more count (a region counts when half or more of its places give 180 seconds or more of valid rows within 15 minutes of the maximum with the Sun more than 1 degree up): {k} of {n} regions ({sum(1 for v in a2.values() if v >= 0.5)} of {len(a2)} places): {verdict(n > 0 and k >= 0.5 * n, n, 3)}")
    print(f"    (the same at the same clock time on the eight ordinary days, units by days: 180 seconds or more in {sum(1 for x in ctrl if x >= 180)} of {len(ctrl)})")
    med, v = mid_of(by(IN, lambda r: r['fit_tr'][0] if r['fit_tr'] else None)); n = len(v); iqr = float(np.percentile(v, 75) - np.percentile(v, 25)) if n else float('nan')
    print(f"B1. with each row taken as the mean of its sending period and a steady drift fitted, the shift of the rows against the computed light curve, the middle over the places inside, is between -10 and +20 seconds: {med:+.1f} s ({n} places; from {v.min() if n else float('nan'):+.0f} to {v.max() if n else float('nan'):+.0f}): {verdict(-10 <= med <= 20, n, 5)}")
    print(f"B2. the middle half of those shifts spans less than 20 seconds: {iqr:.1f} s ({n} places): {verdict(iqr < 20, n, 5)}")
    for nm, key in (('with no drift fitted', 'fit'), ('with each row taken as the sky at its stamped instant, drift fitted', 'fit0_tr')):
        m_, v_ = mid_of(by(IN, lambda r: r[key][0] if r[key] else None))
        if len(v_): print(f"    (not a line: {nm}, the middle shift is {m_:+.1f} s and the middle half spans {np.percentile(v_, 75) - np.percentile(v_, 25):.1f} s, on {len(v_)} places)")
    a = by(IN, lambda r: r['cols']); n = len(a); k = sum(1 for x in a.values() if x >= 0.05)
    print(f"B3. at half or more of the places inside, one of the two rows on each side of the darkest (frequency under 12,000 Hz) has its magnitude column 0.05 or more above the magnitude from its frequency: {k} of {n} (the figures: {' '.join(f'{x:+.2f}' for x in sorted(a.values()))}): {verdict(n > 0 and k >= 0.5 * n, n, 5)}")
    med_long, vl = mid_of(by(LONG, lambda r: r['depth'])); nl = len(vl); mn = by(LONG, lambda r: r['minutes'])
    print(f"C1. where totality lasted 85 seconds or more, the darkest row as the depth of the Sun at which the same unit reads the same on ordinary evenings, the middle over the places, is between 5.0 and 7.0 degrees: {med_long:.2f} ({nl} places; from {vl.min() if nl else float('nan'):.2f} to {vl.max() if nl else float('nan'):.2f}; in minutes after sunset, the middle {np.median(list(mn.values())) if mn else float('nan'):.0f}): {verdict(5.0 <= med_long <= 7.0, nl, 5)}")
    med_short, vs = mid_of(by(SHORT, lambda r: r['depth'])); ns = len(vs)
    print(f"C2. where totality lasted under 75 seconds the darkest row, as a depth, is short of that (the middle of each group): {med_short:.2f} against {med_long:.2f} ({ns} and {nl} places): {verdict(med_short < med_long, min(ns, nl), 3)}")
    fl = lambda rs: mid_of(by(rs, lambda r: (-2.5 * np.log10(r['fit_tr'][3]) if (r['fit_tr'] and r['fit_tr'][3] > 0) else None)))
    (fs, vfs), (fL, vfl) = fl(SHORT), fl(LONG)
    print(f"    (not a line: the fitted floor, which has the averaging taken out, in the units' own magnitudes: the middle {fs:.2f} on {len(vfs)} short places, {fL:.2f} on {len(vfl)} long ones)")
    near = [r for r in OUT if 0.003 <= r['light_left'] <= 0.03]; dn = by(near, lambda r: r['depth']); med_n, vn = mid_of(dn); nn = len(vn)
    lost = len(by(near, lambda r: 1.0 if (r['dark'] and r['depth'] is None and r['n_bright'] > 0) else None)); nod = len(by(near, lambda r: 1.0 if not r['dark'] else None))
    print(f"D1. where 0.3 to 3 per cent of the Sun's light was left, the darkest row as a depth is 1.5 degrees or more short of the places with 85 seconds of totality or more (the middle of each): {med_n:.2f} against {med_long:.2f}, short by {med_long - med_n:.2f} ({nn} places outside): {verdict(med_long - med_n >= 1.5, min(nn, nl), 4)}")
    print(f"    (places there with a unit whose darkest row was too bright for its ordinary evenings to give a depth: {lost}; with a unit that gave no valid row near the maximum: {nod}; of {len(set(r['place'] for r in near))} places)")
    med_s, v = mid_of(by([r for r in live if r['cls'] != 'EDGE'], lambda r: r['slope'][0] if r['slope'] else None)); n = len(v)
    print(f"D2. place by place, as the eclipse deepens and passes, the unit's magnitude goes with the light left (rows with 0.3 per cent of the light or more; drift fitted) with a slope, the middle over the places (all units but the edge units), between 0.85 and 1.15: {med_s:.2f} ({n} places; the middle half from {np.percentile(v, 25) if n else float('nan'):.2f} to {np.percentile(v, 75) if n else float('nan'):.2f}): {verdict(0.85 <= med_s <= 1.15, n, 8)}")
    m1, v1 = mid_of(by([r for r in live if r['cls'] != 'EDGE'], lambda r: r['slope1'][0] if r['slope1'] else None))
    print(f"    (not a line: with rows of 1 per cent of the light or more only, the middle slope is {m1:.2f} on {len(v1)} places)")
    return IN, LONG
live = [r for r in rows if r['use']]
print(f"\nunits used (one channel, a file, the listed position, alive on 12 August with rows not more than 150 s apart): {len(live)} of {len(rows)}; by class: " + ', '.join(f"{c} {sum(r['cls'] == c for r in live)}" for c in ('IN', 'EDGE', 'NEAR', 'FAR')) + f"; flagged for valid rows with the Sun up at that clock time on an ordinary day: {sum(r['flag'] for r in live)} ({' '.join(r['name'] for r in live if r['flag'])})")
print('\nThe lines of the sheet (flagged units counted).')
IN, LONG = lines(live)
if any(r['flag'] for r in live):
    print('\nThe same with the flagged units left out (not the lines; for the eye).'); lines([r for r in live if not r['flag']])
print('\nFor the record (not lines):')
wk = [r for r in live if r['wake'] and r['wake_ord'] is not None]
if wk: print(f"   the Sun's altitude at the first valid row of 12 August, the middle over {len(wk)} units: {np.median([r['wake'][1] for r in wk]):+.1f} degrees; on the same units' ordinary evenings: {np.median([r['wake_ord'] for r in wk]):+.1f}")
dk = [r['dark'][0] for r in LONG if r['dark']]
if dk: print(f"   the darkest rows where totality lasted 85 seconds or more, in the units' own magnitudes: the middle {np.median(dk):.2f}, from {min(dk):.2f} to {max(dk):.2f} ({len(dk)} units)")
dkm = [abs(r['dark'][1] - r['P'] / 2 - r['mid']) for r in IN if r['dark']]
if dkm: print(f"   the darkest row, placed at the middle of its period, against the computed middle of totality, units inside: within 45 s at {sum(1 for x in dkm if x <= 45)} of {len(dkm)}")
