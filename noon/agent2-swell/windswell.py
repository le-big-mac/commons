"""windswell.py : AFTER the sheet.  The crudest model of the July 2022 swell that uses the winds themselves, to ask whether the
storm's own history (where and when it blew, and how hard) makes the classical line overshoot.
THE MODEL.  Every ocean cell of the reanalysis, every six hours, sends towards the buoy the spectrum of a sea fully grown under
its wind (Pierson and Moskowitz): S(f) = f^-5 exp(-1.25 (fp/f)^4) with fp = 0.13 g / U, U being the wind's part along the
great circle towards the buoy.  Each frequency travels alone at g / (4 pi f) and arrives spread over the six hours its field
stands for.  No growth along the way, no decay, no spreading in direction beyond the cell's weight (area, and the 1/sin of
the great-circle distance).  The record so made is scaled to the buoy's greatest density, given the same floor of other sea and
the same scatter as the made-up storms of sim.py, and read by the same programs (detect.py, est.py).
    python -I windswell.py ruler      made-up wind histories through the model (run BEFORE the sheet for it is sealed)
    python -I windswell.py real       the winds of 1 to 20 July 2022"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, math, json, time, numpy as np
sys.path.insert(0, HERE); import detect, est, sim
G = 9.81; R_E = 6371.0; F = sim.F
T0 = 1656633600.0                                   # 2022-07-01 00:00 UTC
assert time.strftime('%Y-%m-%d %H', time.gmtime(T0)) == '2022-07-01 00'
t = T0 + np.arange(0, 31 * 86400, 3600.0)
def emit(U, law):
    """the spectrum a cell sends, on the buoy's bins, for wind U (m/s) towards the buoy"""
    fp = 0.13 * G / U
    if law == 'a': return F ** -5 * np.exp(-1.25 * (fp / F) ** 4)                       # Pierson-Moskowitz, absolute
    if law == 'b': return F ** -5 * np.exp(-1.25 * (fp / F) ** 4) * (U / 20.0) ** 2     # the same, weighted by the wind's square
    if law == 'c': return F ** -5 * (F >= fp)                                           # a saturated tail cut sharp at the peak
    raise ValueError(law)
def record(sources, law, peak=32.0, seed=None, dof=30):
    """sources: (time s, distance km, U m/s, weight) -> E[hour, bin] as a buoy would have it"""
    E = np.zeros((len(t), len(F)))
    for (tau, r, U, w) in sources:
        S = emit(U, law) * w / max(0.05, math.sin(min(r, 19000.0) / R_E)); arr = tau + 4 * math.pi * r * 1000 * F / G
        for j in range(len(F)):
            h0 = (arr[j] - 3 * 3600 - T0) / 3600.0
            for q in range(6):
                k = int(math.floor(h0 + q + 0.5))
                if 0 <= k < len(t): E[k, j] += S[j] / 6
    return E
def dress(E, win, peak=32.0, seed=None, dof=30):
    """scale so the greatest density inside the window (hours) on the swell bins is `peak`; add sim.py's floor and scatter"""
    sw = (F >= 0.035) & (F <= 0.105); m = E[win[0]:win[1]][:, sw].max(); E = E * (peak / m)
    floor = 0.15 * (1 + 3 * np.exp(-0.5 * ((F - 0.12) / 0.03) ** 2)); E = E + floor
    if seed is not None: E = E * np.random.default_rng(seed).chisquare(dof, E.shape) / dof
    return E
def read(E, win, near_hour=None):
    """-> the readings of the line with the most points among the lines found inside the window, or None"""
    tt = t[win[0]:win[1]]; EE = E[win[0]:win[1]]; pts = detect.ridge_points(tt, F, EE); lines = detect.find_lines(pts, tt)
    if not lines: return None
    s, t0g, gi = max(lines, key=lambda L: len(L[2])); P = pts[gi]; T_, F_ = P[:, 0], P[:, 1]
    A = np.vstack([T_ - T_.mean(), np.ones(len(T_))]).T; coef, *_ = np.linalg.lstsq(A, F_, rcond=None); slope, fbar = coef
    o = {'slope_hz_per_day': slope * 86400, 't0': T_.mean() - fbar / slope, 'f_lo': float(F_.min()), 'f_hi': float(F_.max())}
    r = est.readings(tt, F, EE, o); r['points'] = len(T_); r['lines'] = len(lines); r['f_lo'] = o['f_lo']; r['f_hi'] = o['f_hi']; return r
def centre(sources, law, flo=0.045, fhi=0.10):
    """the energy-weighted mean distance and time of what the sources send between flo and fhi"""
    sw = (F >= flo) & (F <= fhi); W = np.array([(emit(U, law)[sw].sum() * w / max(0.05, math.sin(min(r, 19000.0) / R_E))) for (tau, r, U, w) in sources]); W = W / W.sum()
    return float((W * np.array([s[1] for s in sources])).sum()), float((W * np.array([s[0] for s in sources])).sum())
def show(name, sources, law, win, seeds=6):
    d0, t0 = centre(sources, law); E = record(sources, law); rs = []
    for seed in [None] + list(range(seeds)):
        r = read(dress(E, win, seed=seed), win)
        if r: rs.append((seed, r))
    clean = [r for s, r in rs if s is None]; noisy = [r for s, r in rs if s is not None and 'd_T' in r]
    def fm(r): return 'line %6.0f km (x%.3f of the centre), left %s; second reading %s; %d points, f %.3f to %.3f' % (r['d_R'], r['d_R'] / d0, time.strftime('%d %H:%M', time.gmtime(r['t0_R'])), ('%6.0f km (x%.3f)' % (r['d_T'], r['d_T'] / d0)) if 'd_T' in r else 'none', r['points'], r['f_lo'], r['f_hi'])
    print('%-58s law %s | centre of what is sent %6.0f km, %s' % (name, law, d0, time.strftime('%d July %H:%M', time.gmtime(t0))))
    print('      without scatter: %s' % (fm(clean[0]) if clean else 'no line found'))
    if noisy: print('      with scatter, median of %d of %d: line %6.0f km (x%.3f), second reading %6.0f km (x%.3f)' % (len(noisy), seeds, np.median([r['d_R'] for r in noisy]), np.median([r['d_R'] for r in noisy]) / d0, np.median([r['d_T'] for r in noisy]), np.median([r['d_T'] for r in noisy]) / d0))
    else: print('      with scatter: no line with a second reading in %d tries' % seeds)
    return d0, t0, clean[0] if clean else None, noisy
if __name__ == '__main__' and sys.argv[1] == 'ruler':
    day = 86400.0; W = (8 * 24, 26 * 24)                    # the window read: 9 to 27 July
    print('== THE RULER: made-up wind histories through the model (no real wind is read here)')
    for law in 'abc':
        show('1. one burst: 35 m/s for six hours at 8,500 km on 10 July', [(T0 + 9 * day, 8500.0, 35.0, 1.0)], law, W)
    for law in 'abc':
        show('2. 35 m/s for a day at 8,500 km', [(T0 + 9 * day + k * 21600, 8500.0, 35.0, 1.0) for k in range(4)], law, W)
    for law in 'abc':
        show('3. 35 m/s for two days at 8,500 km', [(T0 + 9 * day + k * 21600, 8500.0, 35.0, 1.0) for k in range(8)], law, W)
    for law in 'abc':
        src = [(T0 + 9 * day + k * 21600, 8500.0, 35.0, 1.0) for k in range(4)] + [(T0 + 10 * day + k * 21600, 8500.0, 32.0 - 1.6 * k, 1.0) for k in range(8)]
        show('4. a day at 35 m/s, then two days falling to 21 m/s, all at 8,500 km', src, law, W)
    for law in 'abc':
        src = [(T0 + 9 * day + k * 21600, 8500.0, 35.0, 1.0) for k in range(4)] + [(T0 + 10 * day + k * 21600, 8500.0 - 120.0 * (k + 1), 32.0 - 1.6 * k, 1.0) for k in range(8)]
        show('5. the same, the falling wind moving 960 km nearer', src, law, W)
    for law in 'abc':
        src = [(T0 + 9 * day + k * 21600, 8500.0 - 400.0 * j, 35.0, 1.0) for k in range(4) for j in range(-2, 3)]
        show('6. a day at 35 m/s along a fetch of 2,000 km (five places)', src, law, W)
def real_sources(umin, sector, d0=1, d1=20):
    """the cells of the reanalysis as sources, for buoy 51004: (time, distance km, U towards the buoy, weight)"""
    import score, geo
    th = [o for o in json.load(open(HERE + 'storms-2022.after.json')) if o['id'] == 16][0]['dir_from']
    r, bear, back = score.GEO['51004']; sec = score.ocean & (r >= 1000) & (r <= 16000) & (np.abs((bear - th + 180) % 360 - 180) <= sector); w = np.cos(np.radians(score.LA)); out = []
    for k in range(len(score.T)):
        if not (T0 + (d0 - 1) * 86400 <= score.T[k] <= T0 + d1 * 86400 - 1): continue
        u, v = score.field(k); U = u * np.sin(back) + v * np.cos(back); ok = sec & (U >= umin)
        for i, j in zip(*np.nonzero(ok)): out.append((float(score.T[k]), float(r[i, j]), float(U[i, j]), float(w[i, j])))
    return out
if __name__ == '__main__' and sys.argv[1] == 'real':
    o16 = [o for o in json.load(open(HERE + 'storms-2022.after.json')) if o['id'] == 16][0]; rs = o16['storm']['r_storm']; W = (12 * 24, 26 * 24)      # the page's window: 13 to 26 July
    cR = 4 * math.pi * o16['d_R'] * 1000 / G; print('the buoy: line %.0f km (x%.3f of the storm\'s %.0f km), second reading %.0f km (x%.3f); its line crosses 0.05 Hz on %s and 0.08 Hz on %s'
          % (o16['d_R'], o16['d_R'] / rs, rs, o16['d_T'], o16['d_T'] / rs, time.strftime('%d July %H:%M', time.gmtime(o16['t0_R'] + cR * 0.05)), time.strftime('%d July %H:%M', time.gmtime(o16['t0_R'] + cR * 0.08))))
    rows = []
    for umin in (10, 15):
        for sector in (30, 45):
            src = real_sources(umin, sector)
            for law in 'abc':
                d0, t0, clean, noisy = show('winds of 1 to 20 July, U >= %d m/s, within %d degrees: %d sources' % (umin, sector, len(src)), src, law, W)
                if clean:
                    c = 4 * math.pi * clean['d_R'] * 1000 / G; print('      its line crosses 0.05 Hz on %s and 0.08 Hz on %s' % (time.strftime('%d July %H:%M', time.gmtime(clean['t0_R'] + c * 0.05)), time.strftime('%d July %H:%M', time.gmtime(clean['t0_R'] + c * 0.08))))
                rows.append((umin, sector, law, clean['d_R'] / rs if clean else None, (clean['d_T'] / rs) if clean and 'd_T' in clean else None, np.median([r['d_R'] for r in noisy]) / rs if noisy else None))
    print('\n== against the sealed storm\'s distance (%.0f km): the model\'s line, without scatter' % rs)
    for q in rows: print('VARIANT U>=%2d sector %2d law %s : line / storm %s ; second reading / storm %s ; with scatter (median) %s' % (q[0], q[1], q[2], '%.3f' % q[3] if q[3] else 'no line', '%.3f' % q[4] if q[4] else 'none', '%.3f' % q[5] if q[5] else 'none'))
    got = [q[3] for q in rows if q[3]]; print('VARIANTS: %d of %d found a line; line / storm above 1 for %d; least %.3f, greatest %.3f, median %.3f' % (len(got), len(rows), sum(x > 1 for x in got), min(got), max(got), float(np.median(got))))
