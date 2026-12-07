#!/usr/bin/env python3
# Where do the great fireballs come from, as seen from the place they fall on?  A second sheet on the CNEOS table of fireballs, 7 December 2026.
#   score_dir.py dry [N]        made-up tables with made-up velocities (N sets in each of four worlds)
#   score_dir.py sealed FILE    the table as the interface returns it when asked for the three components of velocity (JSON: fields, data)
# The table gives the velocity before entry as three components in a frame fixed to the Earth: z along the axis toward the north pole, x in the equator's plane toward the
# meridian of Greenwich, y a quarter turn east of x.  THE RADIANT is the direction the body came from: the velocity turned about.  At the place of the fall it has a height
# above the horizon and an azimuth (from north through east); so has the Sun.  The reckoning of the Sun is the first sheet's (score_fire2.py, sealed).
import sys, os, json, math, io, collections, datetime
import numpy as np
sys.path.insert(0, os.path.expanduser('~/fireball/sheet')); import score_fire2 as F
SEED = 20261218; NDRAW = 2000; CTRL = (0.43, 0.57); MINN = 60; ABOVE = 0.85
CHELY = (datetime.datetime(2013, 2, 15, 3, 20, 33), (10.0, 26.0), (80.0, 140.0), 40.0)          # Chelyabinsk, from outside the table: the radiant 10 to 26 degrees above the horizon, azimuth east to south-east, within 40 degrees of the Sun
def sun_local(dt, lat, lon):
    """the Sun at the place, by the first sheet's reckoning: (height in degrees, azimuth in degrees from north through east)"""
    n = dt.timetuple().tm_yday; t, alt = F.sun(dt, lat, lon); dec = math.radians(23.44) * math.sin(2 * math.pi * (n - 81) / 365.0); h = math.radians(15.0 * (t - 12.0)); ph = math.radians(lat)
    e = -math.cos(dec) * math.sin(h); nn = math.sin(dec) * math.cos(ph) - math.cos(dec) * math.sin(ph) * math.cos(h)
    return alt, math.degrees(math.atan2(e, nn)) % 360.0
def radiant_local(lat, lon, v):
    """the direction a body with velocity v (Earth-fixed x, y, z) came from, at the place: (height, azimuth), degrees"""
    ph, la = math.radians(lat), math.radians(lon); r = -np.asarray(v, float) / np.linalg.norm(v)
    z = np.array([math.cos(ph) * math.cos(la), math.cos(ph) * math.sin(la), math.sin(ph)]); e = np.array([-math.sin(la), math.cos(la), 0.0]); nn = np.array([-math.sin(ph) * math.cos(la), -math.sin(ph) * math.sin(la), math.cos(ph)])
    return math.degrees(math.asin(max(-1.0, min(1.0, float(r @ z))))), math.degrees(math.atan2(float(r @ e), float(r @ nn))) % 360.0
def apex_cos(dt, v):
    """the cosine of the angle between a fall's radiant and the apex of the Earth's way (the direction the Earth is going), for a UTC datetime and an Earth-fixed velocity"""
    nday = dt.timetuple().tm_yday; L = 2 * math.pi * (nday - 81) / 365.0; ob = math.radians(23.44); t0, _ = F.sun(dt, 0.0, 0.0); gst = math.radians(15.0 * (t0 - 12.0)) + math.atan2(math.cos(ob) * math.sin(L), math.cos(L))          # Greenwich sidereal angle: the Sun's hour angle at Greenwich plus its right ascension
    se = np.array([math.cos(L), math.cos(ob) * math.sin(L), math.sin(ob) * math.sin(L)]); pe = np.array([0.0, -math.sin(ob), math.cos(ob)]); a = np.cross(se, pe)          # the Sun's direction crossed with the ecliptic's pole, in the frame of the stars
    r = -np.asarray(v, float) / np.linalg.norm(v); req = np.array([r[0] * math.cos(gst) - r[1] * math.sin(gst), r[0] * math.sin(gst) + r[1] * math.cos(gst), r[2]]); return float(req @ a)
def parse(obj):
    f = {k: i for i, k in enumerate(obj['fields'])}; rows = []
    for r in obj['data']:
        dt = datetime.datetime.strptime(r[f['date']], '%Y-%m-%d %H:%M:%S'); lat = lon = v = None
        if r[f['lat']] not in (None, '') and r[f['lon']] not in (None, '') and r[f['lat-dir']] in ('N', 'S') and r[f['lon-dir']] in ('E', 'W'):
            lat = float(r[f['lat']]) * (1 if r[f['lat-dir']] == 'N' else -1); lon = float(r[f['lon']]) * (1 if r[f['lon-dir']] == 'E' else -1)
        if all(k in f and r[f[k]] not in (None, '') for k in ('vx', 'vy', 'vz')): v = (float(r[f['vx']]), float(r[f['vy']]), float(r[f['vz']]))
        rows.append((dt, float(r[f['energy']]), lat, lon, v))
    return rows
def score(rows, out=sys.stdout, ndraw=NDRAW):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'
    ev = [r for r in rows if r[2] is not None and r[4] is not None and np.linalg.norm(r[4]) > 0]; n = len(ev)
    P(f'events in the table: {len(rows)}; with a place: {sum(1 for r in rows if r[2] is not None)}; with a place and a velocity: {n}')
    if n < 20:
        for g in 'H0 H1 H2 H3'.split(): P(f'{g}: NOT FED  ({n} events with a place and a velocity)')
        return
    S = np.array([sun_local(r[0], r[2], r[3]) for r in ev]); R = np.array([radiant_local(r[2], r[3], r[4]) for r in ev]); hs, azs, hr, azr = S[:, 0], S[:, 1], R[:, 0], R[:, 1]
    yr = np.array([r[0].year for r in ev]); en = np.array([r[1] for r in ev]); sp = np.array([float(np.linalg.norm(r[4])) for r in ev]); uid = yr - yr.min(); m = int(uid.max()) + 1
    day = hs >= 0.0; d = np.abs((azr - azs + 180.0) % 360.0 - 180.0)          # the azimuth of the radiant from the Sun's, 0 to 180 degrees
    dd = np.where(day, d, 180.0 - d)          # from the Sun's azimuth by day, from the anti-Sun's by night
    ce = np.sin(np.radians(hr)) * np.sin(np.radians(hs)) + np.cos(np.radians(hr)) * np.cos(np.radians(hs)) * np.cos(np.radians(d)); eps = np.degrees(np.arccos(np.clip(ce, -1, 1))); epo = np.where(day, eps, 180.0 - eps)
    # ---- the tests of the frame, before any line
    up = float((hr > 0).mean()); P(f'the test of the frame: {int((hr > 0).sum())} of {n} radiants stand above the horizon of their place: {up:.3f}; asked: {ABOVE:.2f} or more: {"right" if up >= ABOVE else "WRONG"}')
    hit = [i for i, r in enumerate(ev) if abs((r[0] - CHELY[0]).total_seconds()) <= 60]
    if not hit: P('the test of the frame: Chelyabinsk is not in the table with a place and a velocity'); P('NOTHING IS SCORED: the one fall whose direction I have from outside the table is missing'); return
    i = hit[0]; good = CHELY[1][0] <= hr[i] <= CHELY[1][1] and CHELY[2][0] <= azr[i] <= CHELY[2][1] and eps[i] <= CHELY[3]
    P(f'the test of the frame: Chelyabinsk: its radiant {hr[i]:.1f} degrees above the horizon at azimuth {azr[i]:.1f}, {eps[i]:.1f} degrees from the Sun (the Sun {hs[i]:+.1f} degrees from the horizon at azimuth {azs[i]:.1f}); speed {sp[i]:.1f} km/s; asked: {CHELY[1][0]:.0f} to {CHELY[1][1]:.0f} degrees up, azimuth {CHELY[2][0]:.0f} to {CHELY[2][1]:.0f}, within {CHELY[3]:.0f} degrees of the Sun: {"right" if good else "WRONG"}')
    if up < ABOVE or not good: P('NOTHING IS SCORED: the frame or the sign of the velocity is not what the program takes it for'); return
    def rng(x, sel):
        k = int(sel.sum()); p = float(x[sel].mean()); z = 1.959964; c = (p + z * z / (2 * k)) / (1 + z * z / k); hw = z * math.sqrt(p * (1 - p) / k + z * z / (4 * k * k)) / (1 + z * z / k)
        g = np.random.default_rng(SEED); xs = (x & sel).astype(float); ss = sel.astype(float); ds = []
        for _ in range(ndraw):
            w = np.bincount(g.integers(0, m, m), minlength=m)[uid].astype(float); q = (w * ss).sum()
            if q > 0: ds.append((w * xs).sum() / q)
        b = np.percentile(ds, [2.5, 97.5]); return p, min(c - hw, float(b[0])), max(c + hw, float(b[1]))
    sh = lambda r: f'{r[0]:.3f} (range {r[1]:.3f} to {r[2]:.3f})'; allv = np.ones(n, bool); nd = int(day.sum()); nn = int((~day).sum())
    # H0: the control, a direction a quarter turn from the Sun's azimuth
    c0 = np.abs((azr - (azs + 90.0) + 180.0) % 360.0 - 180.0) < 90.0; r0 = rng(c0, allv)
    if n < 2 * MINN: P(f'H0: NOT FED  ({n} falls with a velocity; the line asks for {2 * MINN})')
    else: P(f'H0: {V(CTRL[0] <= r0[0] <= CTRL[1])}  (a test that nothing is askew between east and west: {int(c0.sum())} of {n} radiants stand in the half of the compass centred a quarter turn on from the Sun\'s azimuth, reckoned north through east: {sh(r0)}; the line asks for {CTRL[0]:.2f} to {CTRL[1]:.2f})')
    if nd < MINN: P(f'H1: NOT FED  ({nd} falls by daylight with a velocity; the line asks for {MINN})')
    else: r1 = rng(d < 90.0, day); P(f'H1: {V(r1[0] > 0.5 and r1[1] > 0.5)}  (by daylight: {int(((d < 90) & day).sum())} of {nd} came from the Sun\'s half of the compass: {sh(r1)}; the line asks for more than a half and a low end above a half)')
    if nn < MINN: P(f'H2: NOT FED  ({nn} falls in the dark with a velocity; the line asks for {MINN})')
    else: r2 = rng(d > 90.0, ~day); P(f'H2: {V(r2[0] > 0.5 and r2[1] > 0.5)}  (in the dark: {int(((d > 90) & ~day).sum())} of {nn} came from the half of the compass opposite the Sun: {sh(r2)}; the line asks for more than a half and a low end above a half)')
    # H3: the part of the nearness to the Sun (or the anti-Sun) that the two heights alone do not give
    pull = np.cos(np.radians(hr)) * np.cos(np.radians(hs)) * np.cos(np.radians(dd)); g = np.random.default_rng(SEED + 1); ds = []
    for _ in range(ndraw):
        w = np.bincount(g.integers(0, m, m), minlength=m)[uid].astype(float); ds.append((w * pull).sum() / w.sum())
    b = np.percentile(ds, [2.5, 97.5]); se = float(pull.std(ddof=1) / math.sqrt(n)); lo3 = min(float(pull.mean()) - 1.959964 * se, float(b[0])); hi3 = max(float(pull.mean()) + 1.959964 * se, float(b[1]))
    if n < 2 * MINN: P(f'H3: NOT FED  ({n} falls with a velocity; the line asks for {2 * MINN})')
    else: P(f'H3: {V(pull.mean() > 0 and lo3 > 0)}  (all {n}: the cosine of the angle between the radiant and the Sun (by day) or the anti-Sun (by night), less what the two heights alone would give with the radiant turned to any azimuth: on average {pull.mean():+.3f}, range {lo3:+.3f} to {hi3:+.3f}; the line asks for more than 0 and a low end above 0)')
    # ---- with no line
    rs = rng(dd < 90.0, allv); P(f'no line, the size: from the Sun\'s half of the compass by day or the opposite half by night, all together: {int((dd < 90).sum())} of {n}: {sh(rs)}; the made-up skies of the dry runs: 0.70 goes with a dearth at the horizon as deep as the table\'s, 0.62 with one of 0.83, 0.57 with one of 0.89, a half with none')
    ap = [apex_cos(r_[0], r_[4]) for r_ in ev]
    ap = np.array(ap); ra = rng(ap > 0, allv); P(f'no line, the apex of the Earth\'s way: {int((ap > 0).sum())} of {n} radiants stand within 90 degrees of it: {sh(ra)}; bodies at rest in space would give 1, the model of near-Earth asteroids in print well over a half')
    P(f'no line: by daylight {nd}, in the dark {nn}; speeds in km/s at the tenth, middle and ninetieth in a hundred: {np.percentile(sp, 10):.1f} {np.percentile(sp, 50):.1f} {np.percentile(sp, 90):.1f}')
    for nm, sel in (('by daylight, the azimuth of the radiant from the Sun\'s', day), ('in the dark, the azimuth of the radiant from the anti-Sun\'s', ~day)):
        P(f'no line: {nm}, in steps of 30 degrees from 0 to 180 (6 counts): ' + ' '.join(str(int(v)) for v in np.histogram(dd[sel], np.arange(0, 181, 30.0))[0]))
    for nm, sel in (('by daylight, the angle between the radiant and the Sun', day), ('in the dark, the angle between the radiant and the anti-Sun', ~day)):
        P(f'no line: {nm}, in steps of 30 degrees from 0 to 180 (6 counts): ' + ' '.join(str(int(v)) for v in np.histogram(epo[sel], np.arange(0, 181, 30.0))[0]) + f'; within 60 degrees {float((epo[sel] < 60).mean()):.3f}')
    P('no line: the heights of the radiants above the horizon, in steps of 15 degrees from 0 to 90 (6 counts): ' + ' '.join(str(int(v)) for v in np.histogram(hr, np.arange(0, 91, 15.0))[0]) + f'; below the horizon {int((hr <= 0).sum())}')
    near = np.abs(hs) < 18.0
    for nm, sel in (('the Sun within 18 degrees of the horizon', near), ('the Sun 18 degrees or more from the horizon', ~near)):
        if sel.sum() >= 30: P(f'no line: {nm}: {int(sel.sum())} falls; from the Sun\'s half of the compass (by day) or the opposite half (by night) {sh(rng(dd < 90.0, sel))}')
    q = np.percentile(en, [100 / 3, 200 / 3])
    for nm, sel in (('faintest third', en <= q[0]), ('middle third', (en > q[0]) & (en <= q[1])), ('brightest third', en > q[1]), ('to 2012', yr <= 2012), ('2013 on', yr >= 2013), ('speed below the middle', sp < np.median(sp)), ('speed at the middle or above', sp >= np.median(sp))):
        if sel.sum() >= 30: P(f'no line: {nm}: {int(sel.sum())} falls; from the Sun\'s half of the compass (by day) or the opposite half (by night) {sh(rng(dd < 90.0, sel))}')
def made(seed, world, n=330):
    """a made-up table of falls with velocities, Chelyabinsk among them with the direction known from outside (from azimuth 100 at 18 degrees).
    I: bodies from all sides alike (the radiant anywhere in the sky, by the cosine law).  S: seven in ten come from near the Sun (by day) or the anti-Sun (by night), within some 35 degrees.
    T: all sides alike, and the sensors miss three in ten falls with the Sun within 18 degrees of the horizon.  X: as I, but the velocities are given in a frame that does not turn with the Earth."""
    g = np.random.default_rng(seed); rows = []; t0 = datetime.datetime(1988, 4, 15); span = (datetime.datetime(2026, 12, 1) - t0).total_seconds()
    def vec(lat, lon, h, az):
        ph, la = math.radians(lat), math.radians(lon); z = np.array([math.cos(ph) * math.cos(la), math.cos(ph) * math.sin(la), math.sin(ph)]); e = np.array([-math.sin(la), math.cos(la), 0.0]); nn = np.array([-math.sin(ph) * math.cos(la), -math.sin(ph) * math.sin(la), math.cos(ph)])
        return math.sin(math.radians(h)) * z + math.cos(math.radians(h)) * (math.sin(math.radians(az)) * e + math.cos(math.radians(az)) * nn)
    def add(dt, lat, lon, h, az, speed):
        r = vec(lat, lon, h, az); v = -speed * r
        if world == 'X':
            a = math.radians(15.0 * (dt.hour + dt.minute / 60.0) + 100.0 + 0.9856 * dt.timetuple().tm_yday); v = np.array([math.cos(a) * v[0] - math.sin(a) * v[1], math.sin(a) * v[0] + math.cos(a) * v[1], v[2]])
        rows.append((dt, float(np.exp(g.normal(1.5, 1.2))), lat, lon, tuple(float(x) for x in v)))
    add(datetime.datetime(2013, 2, 15, 3, 20, 33), 54.8, 61.1, 18.0, 100.0, 18.6)
    while len(rows) < n:
        dt = (t0 + datetime.timedelta(seconds=float(g.uniform(0, span)))).replace(microsecond=0); lat = math.degrees(math.asin(g.uniform(-1, 1))); lon = float(g.uniform(-180, 180)); hsun, azsun = sun_local(dt, lat, lon)
        if world == 'T' and abs(hsun) < 18 and g.random() < 0.3: continue
        if world == 'S' and g.random() < 0.7:
            c = vec(lat, lon, hsun, azsun) * (1 if hsun >= 0 else -1); k = c + g.normal(0, 0.45, 3); k /= np.linalg.norm(k)          # a direction near the Sun (or the anti-Sun)
            ph, la = math.radians(lat), math.radians(lon); z = np.array([math.cos(ph) * math.cos(la), math.cos(ph) * math.sin(la), math.sin(ph)])
            if k @ z <= 0 or g.random() > k @ z: continue          # it must come from above the horizon; flux through level ground goes as the sine of the height
            e = np.array([-math.sin(la), math.cos(la), 0.0]); nn = np.array([-math.sin(ph) * math.cos(la), -math.sin(ph) * math.sin(la), math.cos(ph)]); h = math.degrees(math.asin(k @ z)); az = math.degrees(math.atan2(k @ e, k @ nn)) % 360
        else: h = math.degrees(math.asin(math.sqrt(g.random()))); az = float(g.uniform(0, 360))          # the cosine law: the sine of the height squared is even
        add(dt, lat, lon, h, az, float(g.uniform(12, 25)))
    return rows
def dry(nseed=20):
    tally = collections.defaultdict(collections.Counter)
    for w in 'ISTX':
        for sd in range(nseed):
            buf = io.StringIO(); score(made(8000 + 50 * ord(w) + sd, w), out=buf, ndraw=300); txt = buf.getvalue().split('\n')
            for l in txt:
                if l[:2] in ('H0', 'H1', 'H2', 'H3') and l[2] == ':': tally[w][l[:2] + ' ' + l.split()[1]] += 1
                if l.startswith('NOTHING IS SCORED'): tally[w]['stopped by the test of the frame'] += 1
            if sd == 0: print(f'--- world {w}, first set ---'); print('\n'.join(x[:250] for x in txt if x[:1] == 'H' or x.startswith('events') or x.startswith('the test') or x.startswith('NOTHING')))
    for w in 'ISTX': print(f'world {w} ({nseed} sets): ' + '; '.join(f'{k} {v}' for k, v in sorted(tally[w].items())))
if __name__ == '__main__':
    if sys.argv[1] == 'dry': dry(int(sys.argv[2]) if len(sys.argv) > 2 else 20)
    elif sys.argv[1] == 'sealed': score(parse(json.load(open(sys.argv[2], encoding='utf-8'))))
