#!/usr/bin/env python3
# When do the great fireballs fall, by the local clock?  A sheet on the table of fireballs recorded by United States Government sensors (CNEOS, JPL), 7 December 2026.
# THIS IS score_fire2.py: score_fire.py as sealed at 15:56:43 UTC with ONE thing changed, the falls of the test of the clock (KNOWN, and the two lines that print a fall with no window); see amendment-1.md.
#   score_fire.py dry [N]        the reckoning on made-up tables (N sets in each of four worlds)
#   score_fire.py sealed FILE    the table as the interface for programs returns it (JSON: fields, data)
# For each event with a place: the local apparent solar time (UTC, the longitude, and the equation of time), and whether the Sun was above the horizon there.
import sys, json, math, io, collections, datetime
import numpy as np
KNOWN = (('Chelyabinsk', datetime.datetime(2013, 2, 15, 3, 20, 33), (6.5, 8.0), (-3.0, 3.0)), ('2019 MO, off the south coast of Puerto Rico', datetime.datetime(2019, 6, 22, 21, 25, 30), (16.4, 17.5), (10.0, 30.0)), ('2008 TC3, northern Sudan', datetime.datetime(2008, 10, 7, 2, 45, 40), (4.6, 5.6), (-20.0, -8.0)),
         ('the Bering Sea (a record only: sources outside the table disagree on its longitude)', datetime.datetime(2018, 12, 18, 23, 48, 20), None, None))          # falls known from outside the table: the hour by the local Sun and the Sun's height they must show
SEED = 20261216; NDRAW = 2000; BAND = (0.46, 0.54); HIGH = 0.54; LATBAND = (0.47, 0.56); QUART = (0.21, 0.29); MINN = 400
def sun(dt, lat, lon):
    """local apparent solar time in hours, and the Sun's height in degrees, for a UTC datetime and a place (degrees; east positive).  Good to two minutes and a degree and a half (the checker, against a better formula): enough to tell morning from afternoon and day from night."""
    n = dt.timetuple().tm_yday; b = 2 * math.pi * (n - 81) / 364.0; eot = 9.87 * math.sin(2 * b) - 7.53 * math.cos(b) - 1.5 * math.sin(b)          # minutes
    ut = dt.hour + dt.minute / 60.0 + dt.second / 3600.0; t = (ut + lon / 15.0 + eot / 60.0) % 24.0
    dec = math.radians(23.44) * math.sin(2 * math.pi * (n - 81) / 365.0); h = math.radians(15.0 * (t - 12.0)); ph = math.radians(lat)
    return t, math.degrees(math.asin(math.sin(ph) * math.sin(dec) + math.cos(ph) * math.cos(dec) * math.cos(h)))
def parse(obj):
    """rows: (datetime, radiated energy, latitude or None, longitude east or None)"""
    f = {k: i for i, k in enumerate(obj['fields'])}; rows = []
    for r in obj['data']:
        dt = datetime.datetime.strptime(r[f['date']], '%Y-%m-%d %H:%M:%S'); lat = lon = None
        if r[f['lat']] not in (None, '') and r[f['lon']] not in (None, '') and r[f['lat-dir']] in ('N', 'S') and r[f['lon-dir']] in ('E', 'W'):
            lat = float(r[f['lat']]) * (1 if r[f['lat-dir']] == 'N' else -1); lon = float(r[f['lon']]) * (1 if r[f['lon-dir']] == 'E' else -1)
        rows.append((dt, float(r[f['energy']]), lat, lon))
    return rows
def score(rows, out=sys.stdout, ndraw=NDRAW):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'
    pl = [r for r in rows if r[2] is not None]; n = len(pl); yrs = sorted(set(r[0].year for r in rows))
    P(f'events in the table: {len(rows)}, from {min(r[0] for r in rows):%Y-%m-%d} to {max(r[0] for r in rows):%Y-%m-%d}; with a place: {n}; without: {len(rows) - n}')
    if n < MINN:
        for g in 'G1 G2 G3 G4 G5 G6 G7 G8'.split(): P(f'{g}: NOT FED  ({n} events with a place; the lines ask for {MINN})')
        return
    wrong = []; found = set()
    for nm, when, hb, ab in KNOWN:
        hit = [r for r in pl if abs((r[0] - when).total_seconds()) <= 60]
        if not hit: P(f'the test of the clock: no event with a place within a minute of {when:%Y-%m-%d %H:%M:%S} ({nm}) is in the table'); continue
        found.add(nm); t, a = sun(hit[0][0], hit[0][2], hit[0][3])
        if hb is None: P(f'the test of the clock: {nm}, {hit[0][0]:%Y-%m-%d %H:%M:%S} at {abs(hit[0][2]):.1f} {"north" if hit[0][2] > 0 else "south"} {abs(hit[0][3]):.1f} {"east" if hit[0][3] > 0 else "west"}: {t:.2f} hours by the local Sun, the Sun {a:+.1f} degrees from the horizon; nothing asked'); continue
        good = hb[0] <= t <= hb[1] and ab[0] <= a <= ab[1]
        P(f'the test of the clock: {nm}, {hit[0][0]:%Y-%m-%d %H:%M:%S} at {abs(hit[0][2]):.1f} {"north" if hit[0][2] > 0 else "south"} {abs(hit[0][3]):.1f} {"east" if hit[0][3] > 0 else "west"}: {t:.2f} hours by the local Sun, the Sun {a:+.1f} degrees from the horizon; asked: {hb[0]} to {hb[1]} hours and {ab[0]:+.0f} to {ab[1]:+.0f} degrees: {"right" if good else "WRONG"}')
        if not good: wrong.append(nm)
    if wrong:
        P('NOTHING IS SCORED: the clock or the longitude is not what the program takes it for (' + '; '.join(wrong) + ')'); return
    if not any(q.startswith('2019 MO') for q in found):
        P('NOTHING IS SCORED: 2019 MO, the one fall of the western half of the globe, is not in the table, so the sign of a west longitude is untested'); return
    yr = np.array([r[0].year for r in pl]); en = np.array([r[1] for r in pl]); lat = np.array([r[2] for r in pl]); lon = np.array([r[3] for r in pl]); ut = np.array([r[0].hour + r[0].minute / 60.0 + r[0].second / 3600.0 for r in pl])
    st = np.array([sun(r[0], r[2], r[3]) for r in pl]); lt = st[:, 0]; alt = st[:, 1]; pm = lt >= 12.0; night = alt < 0.0; uid = yr - yr.min(); m = int(uid.max()) + 1
    def rng(x, sel=None):
        """the range of the share of x (a true/false array) among the events of sel: the wider of the binomial range (Wilson) and the range when whole years are drawn again"""
        sel = np.ones(n, bool) if sel is None else sel; k = int(sel.sum()); p = float(x[sel].mean()); z = 1.959964; c = (p + z * z / (2 * k)) / (1 + z * z / k); hw = z * math.sqrt(p * (1 - p) / k + z * z / (4 * k * k)) / (1 + z * z / k)
        g = np.random.default_rng(SEED); xs = (x & sel).astype(float); ss = sel.astype(float); ds = []
        for _ in range(ndraw):
            w = np.bincount(g.integers(0, m, m), minlength=m)[uid].astype(float); d = (w * ss).sum()
            if d > 0: ds.append((w * xs).sum() / d)
        b = np.percentile(ds, [2.5, 97.5]); return p, min(c - hw, float(b[0])), max(c + hw, float(b[1]))
    sh = lambda r: f'{r[0]:.3f} (range {r[1]:.3f} to {r[2]:.3f})'
    r1 = rng(ut >= 12.0); qg = [float(((ut >= 6 * i) & (ut < 6 * i + 6)).mean()) for i in range(4)]; utall = np.array([r[0].hour + r[0].minute / 60.0 for r in rows])
    P(f'G1: {V(BAND[0] <= r1[0] <= BAND[1] and all(QUART[0] <= v <= QUART[1] for v in qg))}  (the control: by the clock of Greenwich, {int((ut >= 12).sum())} of {n} events fall in the second half of the day: {sh(r1)}; the four quarters of the Greenwich day {" ".join(f"{v:.3f}" for v in qg)}; the line asks for {BAND[0]:.2f} to {BAND[1]:.2f} and for each quarter between {QUART[0]:.2f} and {QUART[1]:.2f}.  All {len(rows)} events, with a place or not: {float((utall >= 12).mean()):.3f} in the second half)')
    r2 = rng(pm); P(f'G2: {V(BAND[0] <= r2[0] <= BAND[1])}  (by the local Sun, {int(pm.sum())} of {n} events fall after noon: {sh(r2)}; the line asks for {BAND[0]:.2f} to {BAND[1]:.2f})')
    P(f'G3: {V(r2[0] > HIGH)}  (the same share {r2[0]:.3f}; the line asks for more than {HIGH:.2f}: an afternoon excess)')
    r4 = rng(night); P(f'G4: {V(r4[0] > 0.5 and r4[1] > 0.5)}  (with the Sun below the horizon at the place: {int(night.sum())} of {n}: {sh(r4)}; the line asks for more than a half and a low end above a half)')
    q = np.percentile(en, [100 / 3, 200 / 3]); lo3 = en <= q[0]; hi3 = en > q[1]; a = rng(night, lo3); b = rng(night, hi3)
    d5 = a[0] - b[0]; hw5 = 1.959964 * math.sqrt(a[0] * (1 - a[0]) / lo3.sum() + b[0] * (1 - b[0]) / hi3.sum()); g5 = np.random.default_rng(SEED + 1); ds5 = []
    for _ in range(ndraw):
        w = np.bincount(g5.integers(0, m, m), minlength=m)[uid].astype(float); x1 = (w * lo3).sum(); x2 = (w * hi3).sum()
        if x1 > 0 and x2 > 0: ds5.append((w * lo3 * night).sum() / x1 - (w * hi3 * night).sum() / x2)
    b5 = np.percentile(ds5, [2.5, 97.5]); lo5 = min(d5 - hw5, float(b5[0])); hi5 = max(d5 + hw5, float(b5[1]))
    P(f'G5: {V(d5 > 0 and lo5 > 0)}  (in the dark: of the faintest third (radiated energy up to {q[0]:.1f} in units of ten thousand million joules; {int(lo3.sum())} events) {sh(a)}; of the brightest third (above {q[1]:.1f}; {int(hi3.sum())} events) {sh(b)}; faintest less brightest {d5:+.3f}, range {lo5:+.3f} to {hi5:+.3f}; the line asks for more than 0 and a low end above 0)')
    r6 = rng(np.abs(lat) < 30.0); P(f'G6: {V(LATBAND[0] <= r6[0] <= LATBAND[1])}  (within 30 degrees of the equator, which is half the globe: {int((np.abs(lat) < 30).sum())} of {n}: {sh(r6)}; the line asks for {LATBAND[0]:.2f} to {LATBAND[1]:.2f})')
    r7 = rng(lat > 0); P(f'G7: {V(BAND[0] <= r7[0] <= BAND[1])}  (north of the equator: {int((lat > 0).sum())} of {n}: {sh(r7)}; the line asks for {BAND[0]:.2f} to {BAND[1]:.2f})')
    qs = [float(((lt >= 6 * i) & (lt < 6 * i + 6)).mean()) for i in range(4)]; P(f'G8: {V(all(QUART[0] <= v <= QUART[1] for v in qs))}  (the four quarters of the local day, from midnight: {" ".join(f"{v:.3f}" for v in qs)}; the line asks that each lie between {QUART[0]:.2f} and {QUART[1]:.2f})')
    # ---- with no line
    P('no line: events by the hour of the local Sun, from midnight (24 counts): ' + ' '.join(str(int(v)) for v in np.histogram(lt, np.arange(0, 25, 1.0))[0]))
    P('no line: events by the hour of Greenwich (24 counts): ' + ' '.join(str(int(v)) for v in np.histogram(ut, np.arange(0, 25, 1.0))[0]))
    P('no line: by three hours of the local Sun (8 counts): ' + ' '.join(str(int(v)) for v in np.histogram(lt, np.arange(0, 25, 3.0))[0]) + f'; a level floor would put {n / 8:.1f} in each')
    hs = np.histogram(alt, [-90.01, -18, -6, 0, 6, 18, 90.01])[0]; P('no line: by the Sun\'s height at the place, with cuts at -18, -6, 0, 6 and 18 degrees, as shares: ' + ' '.join(f'{v / n:.3f}' for v in hs) + ' (counts ' + ' '.join(str(int(v)) for v in hs) + '); an even world puts 0.345 0.102 0.052 0.052 0.102 0.345')
    c8 = np.histogram(lt, np.arange(0, 25, 3.0))[0]; cq = [int(c8[7] + c8[0]), int(c8[1] + c8[2]), int(c8[3] + c8[4]), int(c8[5] + c8[6])]
    P(f'no line: the quarters of the local day centred on midnight, six, noon and eighteen hours (21 to 3, 3 to 9, 9 to 15, 15 to 21): {" ".join(str(v) for v in cq)}; as shares {" ".join(f"{v / n:.3f}" for v in cq)}; the leading side (3 to 9) against the trailing (15 to 21), the noon side (9 to 15) against the midnight side (21 to 3)')
    for nm, sel in (('to 1999', yr <= 1999), ('2000 to 2012', (yr >= 2000) & (yr <= 2012)), ('2013 on', yr >= 2013)):
        if sel.sum() >= 50: P(f'no line: {nm}: {int(sel.sum())} events; after noon {sh(rng(pm, sel))}; in the dark {sh(rng(night, sel))}; north {sh(rng(lat > 0, sel))}; within 30 degrees of the equator {sh(rng(np.abs(lat) < 30, sel))}')
    mid = ~lo3 & ~hi3
    for nm, sel in (('faintest third', lo3), ('middle third', mid), ('brightest third', hi3)): P(f'no line: {nm}: {int(sel.sum())} events; after noon {sh(rng(pm, sel))}; in the dark {sh(rng(night, sel))}')
    P('no line: by latitude in six bands of equal area, from the south (cuts at 41.8 and 19.5 degrees and the equator): ' + ' '.join(str(int(v)) for v in np.histogram(np.sin(np.radians(lat)), np.linspace(-1, 1, 7))[0]) + f'; a level floor would put {n / 6:.1f} in each')
    P('no line: by longitude in six sectors of 60 degrees, from 180 west: ' + ' '.join(str(int(v)) for v in np.histogram(lon, np.arange(-180, 181, 60.0))[0]))
    P(f'no line: events without a place, by years: to 1999 {sum(1 for r in rows if r[2] is None and r[0].year <= 1999)}, 2000 to 2012 {sum(1 for r in rows if r[2] is None and 2000 <= r[0].year <= 2012)}, 2013 on {sum(1 for r in rows if r[2] is None and r[0].year >= 2013)}; by the hour of Greenwich after noon {np.mean([r[0].hour >= 12 for r in rows if r[2] is None]) if any(r[2] is None for r in rows) else float("nan"):.3f}')
def made(seed, world, n=1000):
    """a made-up table.  U: falls spread evenly over the globe and the clock.  P: three in five after local noon.  N: the sensors miss a third of the faint falls by daylight.  A: nine in twenty after local noon (a morning excess).
    H: a quarter of ALL falls by daylight are lost, whatever their brightness.  L: the sensors see one half of the globe (longitudes 0 to 180 east) half as well as the other."""
    g = np.random.default_rng(seed); rows = []; t0 = datetime.datetime(1988, 4, 15); span = (datetime.datetime(2026, 12, 1) - t0).total_seconds()
    while len(rows) < n:
        dt = t0 + datetime.timedelta(seconds=float(g.uniform(0, span))); lat = math.degrees(math.asin(g.uniform(-1, 1))); lon = float(g.uniform(-180, 180)); en = float(np.exp(g.normal(1.5, 1.2))); t, alt = sun(dt, lat, lon)
        if world == 'P' and g.random() > (1.0 if t >= 12 else 2 / 3): continue
        if world == 'A' and g.random() > (1.0 if t < 12 else 9 / 11): continue
        if world == 'N' and alt > 0 and en < 6.0 and g.random() < 1 / 3: continue
        if world == 'H' and alt > 0 and g.random() < 0.25: continue
        if world == 'L' and lon > 0 and g.random() < 0.5: continue
        rows.append((dt.replace(microsecond=0), en, lat if g.random() > 0.15 else None, lon))
    return [(a, b, c, d if c is not None else None) for a, b, c, d in rows]
def dry(nseed=20):
    tally = collections.defaultdict(collections.Counter)
    for w in 'UPNAHL':
        for sd in range(nseed):
            buf = io.StringIO(); score(made(3000 + 50 * ord(w) + sd, w), out=buf, ndraw=300); txt = buf.getvalue().split('\n')
            for l in txt:
                if l[:2] in ('G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7', 'G8') and l[2] == ':': tally[w][l[:2] + ' ' + l.split()[1]] += 1
            if sd == 0: print(f'--- world {w}, first set ---'); print('\n'.join(x[:260] for x in txt if x[:1] == 'G' or x.startswith('events')))
    for w in 'UPNAHL': print(f'world {w} ({nseed} sets): ' + '; '.join(f'{k} {v}' for k, v in sorted(tally[w].items())))
if __name__ == '__main__':
    if sys.argv[1] == 'dry': dry(int(sys.argv[2]) if len(sys.argv) > 2 else 20)
    elif sys.argv[1] == 'sealed': score(parse(json.load(open(sys.argv[2], encoding='utf-8'))))
