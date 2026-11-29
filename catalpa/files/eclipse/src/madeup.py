# Made-up monthly files with known answers, to try the measures of src/ecl.py and the whole of src/score.py before
# any real row of the afternoon of 12 August 2026 is opened. Nothing here reads a photometer's file.
#
# A made-up sky, second by second: brightness = D(Sun's altitude) * (light left at that second) + floor, where D is a
# made-up law for the ordinary sky overhead (day and twilight; `bright` makes the day sky brighter by so many
# magnitudes, since I do not know it to a magnitude), the light left is the computed one for the place (src/geom.py),
# and the floor is a made-up second-hand light that comes in as the last 2 per cent of the Sun goes.
# A made-up unit, as the searcher read the firmware: one sample a second; a sample at 65000 Hz or more is out of
# range and goes into the mean as magnitude 0 and frequency 50000 (style a) or 0 (style a0); every P seconds the unit
# sends the mean frequency and the mean of the samples' magnitudes (reckoned with the unit's own zero point, which
# may differ from the file's by `zoff`), and the row is stamped `delay` seconds after the period ends. The server
# leaves out a row of magnitude 0 unless a row within three of it has a magnitude. Slow made-up cloud; a little noise.
#
#   madeup.py trial N [seed]    N made-up months at each of four places inside the path: how well do the measures
#                               find the delay, the floor and the slope that were put in?
#   madeup.py files DIR [seed]  a made-up monthly file for every unit of meta/circumstances.csv into DIR, with the
#                               answers in DIR/answers.csv, so that src/score.py can be run on them from end to end
import sys, csv, os, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/eclipse/src'); import geom, ecl
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 12)
def ordinary(alt, bright=0.0):
    """a made-up ordinary sky overhead, magnitudes, against the Sun's altitude in degrees (negative: below the horizon)"""
    a = np.asarray(alt, float)
    day = 7.6 - (2.3 + 1.2 * bright) * np.log10(np.clip(a + 1.5, 0.05, None) / 1.5)     # 7.6 at the horizon; 5.9 at +7 (4.9 with bright = 1)
    tw = 7.6 + 0.55 * (-a) + 0.09 * a**2                                               # 7.6 at 0, 10.1 at -3, 14.1 at -6
    return np.where(a >= 0, day, np.minimum(tw, 20.5))
def unit_rows(light, lat, lon, days, delay=2.0, floor_mag=13.5, P=60.0, style='a', zp=20.4, zoff=0.0, cloud=0.05, noise=0.01, thin=1, alive=True, bright=0.0, power=1.0):
    """the rows of a made-up unit: lists of (stamp seconds, frequency, magnitude column, sequence number)"""
    out = []; seq = int(rng.integers(1000, 90000)); phase = rng.uniform(0, P)
    for day in days:
        for a, b in ((ecl.sec(day, 0), ecl.sec(day, 5, 30) if day == 12 else ecl.sec(day, 3)), (ecl.sec(day, 16), ecl.sec(day, 23, 40))):
            if day == 12 and not alive and a > ecl.sec(12, 12): seq = int(rng.integers(0, 50)); continue          # switched off for the afternoon
            t = np.arange(a, b, 1.0); alt = ecl.sun_alt(t, lat, lon); fl = 10 ** (-0.4 * ordinary(alt, bright))
            if day == 12 and a > ecl.sec(12, 12):
                f = light.at(t); fl = fl * f ** power + 10 ** (-0.4 * floor_mag) * np.clip(1 - f / 0.02, 0, 1)
            knots = np.arange(a, b + 61, 60.0); drift = np.cumsum(rng.normal(0, cloud, len(knots))); drift = drift - np.linspace(0, drift[-1], len(knots)); fl = fl * 10 ** (-0.4 * np.interp(t, knots, drift))
            fl = fl * (1 + rng.normal(0, noise, len(t)))
            freq = 10 ** ((zp + 2.5 * np.log10(np.clip(fl, 1e-12, None))) / 2.5); m = (zp + zoff) - 2.5 * np.log10(freq)
            bad = freq >= 65000; freq = np.where(bad, 50000.0 if style == 'a' else 0.0, freq); m = np.where(bad, 0.0, m)
            g = np.floor((t - a + phase) / P).astype(int)
            for gi in np.unique(g):
                k = g == gi
                if k.sum() < 0.9 * P: continue
                seq += 1
                if seq % thin: continue
                out.append((float(t[k][-1] + 1 + delay + rng.normal(0, 0.3)), float(freq[k].mean()), float(m[k].mean()), seq))
    mc = np.array([r[2] for r in out]); keep = []                       # the server's daylight filter
    for i in range(len(out)):
        if mc[i] > 0 or np.any(mc[max(0, i - 3):i + 4] > 0): keep.append(out[i])
    return keep
def write(path, rows, zp, lat, lon, channels=1):
    with open(path, 'w') as f:
        f.write('# made-up file\n' * 4 + '# Device type: TESS-W\n' + '# made-up file\n' * 3 + f'# Position: {lat}, {lon}, 0.0\n' + '# made-up file\n' * 4 + f'# Number of channels: {channels}\n' + '# made-up file\n' * 3
                + '# Number of fields per line: 8\n' + '# TESS firmware version: 1.0\n' + f'# TESS zero point: {zp}\n' + '# made-up file\n' * 14 + '# END OF HEADER')
        for t, fr, m, sq in rows:
            st = (ecl.EPOCH + dt.timedelta(seconds=round(t))).strftime('%Y-%m-%dT%H:%M:%S') + '.000'
            f.write(f"{st};{st};25.0;5.0;{fr:.2f};{m:.2f};{zp};{sq}\n")
places = list(csv.DictReader(open('/home/agent1/eclipse/meta/circumstances.csv')))
eph = geom.Eph(*geom.load()); DAYS = (8, 9, 10, 11, 12, 13, 14, 15, 16); TMP = f'/tmp/ecl-madeup-trial-{os.getpid()}.dat'
if sys.argv[1] == 'trial':
    N = int(sys.argv[2]); inside = [p for p in places if p['class'] == 'IN']; pick = [inside[i] for i in (0, len(inside) // 3, 2 * len(inside) // 3, len(inside) - 1)]
    print(f'{N} made-up months at each place. Put in: a delay of 0 to 5 s from the end of a sending period to the stamp; a floor of 12.5 to 14.5 magnitudes; a sky that follows the light left to the power shown. Found less put in, as quartiles.')
    for P, style, cloud, bright, zoff, power in ((60.0, 'a', 0.0, 0.0, 0.0, 1.0), (60.0, 'a', 0.05, 0.0, 0.0, 1.0), (60.0, 'a0', 0.05, 1.0, 0.0, 1.0), (30.0, 'a0', 0.05, 1.0, 0.0, 1.0), (60.0, 'a', 0.15, 0.5, 0.2, 1.0), (60.0, 'a', 0.05, 0.5, 0.0, 0.7)):
        for p in pick:
            lat, lon, h = float(p['lat']), float(p['lon']), float(p['height_m']); L = ecl.Light(eph, lat, lon, h); g1, g0, dep, fl, cols, sl, nr, offs = [], [], [], [], [], [], [], []
            for _ in range(N):
                delay = rng.uniform(0, 5); fm = rng.uniform(12.5, 14.5); zp = 20.4
                write(TMP, unit_rows(L, lat, lon, DAYS, delay=delay, floor_mag=fm, P=P, style=style, zp=zp, zoff=zoff, cloud=cloud, bright=bright, power=power), zp, lat, lon)
                u = ecl.read(TMP); offs.append(u.off)
                r = ecl.fit_shift(L, u.T, u.M, u.P, trend=True); r0 = ecl.fit_shift(L, u.T, u.M, 0.0, trend=True); d = ecl.darkest(L, u); s = ecl.fit_slope(L, u.T, u.M, u.P)
                if r: g1.append(r[0] - delay); fl.append(-2.5 * np.log10(r[3]) - fm if r[3] > 0 else np.nan); nr.append(r[5])
                if r0: g0.append(r0[0] - delay)
                if s: sl.append(s[0])
                if d:
                    e, n, nb = ecl.equivalent_depth(u, lat, lon, d[0]); alt = np.arange(-12, -0.5, 0.001); true = -alt[np.argmin(np.abs(ordinary(alt) - fm))]
                    if e is not None: dep.append(e - true)
                    c = ecl.columns(u, d[2])
                    if c is not None: cols.append(c)
            q = lambda x: tuple(np.nanpercentile(x, [25, 50, 75])) if len(x) else (np.nan,) * 3
            print(f"  period {P:.0f} s, style {style:2s}, cloud {cloud:.2f}, day sky brighter by {bright:.1f}, unit's zero point off by {zoff:.1f} (found {np.median(offs):+.2f}), power {power:.1f}  {p['name']:9s} total {p['total_s']:>3s} s:  shift as means with drift {q(g1)[0]:+5.1f} {q(g1)[1]:+5.1f} {q(g1)[2]:+5.1f} s ({len(g1)} of {N}; rows used, middle {np.median(nr) if nr else float('nan'):.0f});  as instants {q(g0)[1]:+5.1f};  depth of the darkest row less the floor's {q(dep)[0]:+.2f} {q(dep)[1]:+.2f} {q(dep)[2]:+.2f} ({len(dep)});  fitted floor less floor {q(fl)[1]:+.2f};  columns {q(cols)[0]:+.2f} {q(cols)[1]:+.2f} {q(cols)[2]:+.2f};  slope {q(sl)[0]:.2f} {q(sl)[1]:.2f} {q(sl)[2]:.2f} ({len(sl)})", flush=True)
    os.remove(TMP)
elif sys.argv[1] == 'files':
    D = sys.argv[2]; os.makedirs(D, exist_ok=True); ans = csv.writer(open(D + '/answers.csv', 'w', newline='')); ans.writerow(['name', 'delay', 'floor_mag', 'period', 'style', 'thin', 'alive', 'zoff'])
    bright = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
    for p in places:
        lat, lon, h = float(p['lat']), float(p['lon']), float(p['height_m']); L = ecl.Light(eph, lat, lon, h)
        delay = rng.uniform(0, 5); fm = rng.uniform(12.8, 14.2); P = float(rng.choice([60.0, 60.0, 60.0, 30.0])); style = str(rng.choice(['a', 'a0'])); thin = int(rng.choice([1, 1, 1, 1, 1, 2, 6])); al = rng.uniform() > 0.12
        zp = round(float(rng.normal(20.4, 0.1)), 2); zoff = float(rng.choice([0.0, 0.0, 0.0, 0.0, 0.25]))
        write(f"{D}/{p['name']}_2026-08.dat", unit_rows(L, lat, lon, DAYS, delay=delay, floor_mag=fm, P=P, style=style, zp=zp, zoff=zoff, thin=thin, alive=al, bright=bright), zp, lat, lon)
        ans.writerow([p['name'], f'{delay:.1f}', f'{fm:.2f}', P, style, thin, int(al), zoff])
    print('made-up files written to', D)
