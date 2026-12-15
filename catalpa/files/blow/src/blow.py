# blow.py: "First rise after low foretells stronger blow" (the second rhyme on FitzRoy's barometers), counted on the half-hourly reports of English airfields.
#   blow.py count          -> out/count.out     the turns of the barometer from falling to rising (bottoms), by how low the bottom stood. NOTHING of the wind in this mode.
#   blow.py worlds         -> out/worlds.out    made-up worlds: the real wind beside the turns of ANOTHER year's barometer (sixty shifts), with nothing planted and with three plants.
#   blow.py rehearse K     -> out/rehearse.out  everything the real mode prints, on the turns of the barometer K years away (K not 0).
#   blow.py real           -> out/real.out      the real pairing. It refuses to run until ~/blow/SEALED-AT exists.
# This is the program as mended after three readers and the checker read the first draft of the plan (the first program is kept as src/first-blow.py).
# The reports are read as in ~/glass (its cache of the reports as read; its pressure); the wind is east.py's reading of the report.
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread, before numpy is imported
import sys, json, datetime
import numpy as np
H = os.path.expanduser; B = H('~/blow/'); sys.path.insert(0, H('~/glass/src'))
import glass as G
E = G.E; S7 = G.S7; NAME = G.NAME; NY = G.NY; NDAYS = G.NDAYS; YEAR_OF, MONTH_OF = G.YEAR_OF, G.MONTH_OF
SEED_M, SEED_Y = 20261220, 20261221; NBOOT = 2000; DAY = 1440

# ---------- the turns ----------
def bottoms(tp, pp, rev=2, maxgap=180, brk=5, close=60):
    """The turns of the barometer from falling to rising, read forwards over the reports that have a pressure (as reported).
    It is FALLING once a report stands `rev` hPa or more below the highest since the last turn, RISING once one stands `rev` or more above the lowest since the last turn.
    A BOTTOM is the lowest pressure of a fall; its time is that of the LATEST report that stood at it. The SIGN of the rise is the first report standing `rev` or more above
    the bottom. The EVE is the latest report before the bottom that stood `rev` or more above it. The TOP is the highest pressure of the rise before the fall (the latest
    report that stood there). A gap of more than `maxgap` minutes between successive pressures, or a break (two successive pressures not more than `close` minutes apart
    differing by `brk` or more), ends the following: the glass is then not known until a new turn is seen, and the fall that follows has no known top.
    Returns one row a bottom: (index of the bottom's report, of the sign's, the bottom's pressure, the top's pressure or -1 if not known, index of the top or -1, index of
    the eve or -1)."""
    out = []; n = len(tp)
    if n < 3: return np.zeros((0, 6), dtype=np.int64)
    mode = None; hi = lo = int(pp[0]); ihi = ilo = 0; topknown = False; top = -1; itop = -1; start = 0
    for i in range(1, n):
        p = int(pp[i])
        if tp[i] - tp[i - 1] > maxgap or (tp[i] - tp[i - 1] <= close and abs(p - int(pp[i - 1])) >= brk):
            mode = None; hi = lo = p; ihi = ilo = i; topknown = False; start = i; continue
        if mode is None:
            if p >= hi: hi, ihi = p, i
            if p <= lo: lo, ilo = p, i
            if p <= hi - rev: mode = 'F'; lo, ilo = p, i; topknown = False          # a fall, but whether its top was a turn is not known
            elif p >= lo + rev: mode = 'R'; hi, ihi = p, i
        elif mode == 'F':
            if p <= lo: lo, ilo = p, i
            elif p >= lo + rev:
                j = ilo - 1
                while j >= start and int(pp[j]) < lo + rev: j -= 1
                out.append((ilo, i, lo, top if topknown else -1, itop if topknown else -1, j if j >= start else -1)); mode = 'R'; hi, ihi = p, i
        else:
            if p >= hi: hi, ihi = p, i
            elif p <= hi - rev: mode = 'F'; top, itop = hi, ihi; topknown = True; lo, ilo = p, i
    return np.array(out, dtype=np.int64).reshape(-1, 6)
def find_bottoms(data, kept, **kw):
    """For each kept station: its pressures, its bottoms that have a known top, and for each of them whether no report of the one (two) days up to it stands below it
    (the report exactly that long before counted; a report standing as low does not bar it)."""
    bots = {}
    for st in kept:
        tp, pp = G.series(data[st]); b = bottoms(tp, pp, **kw); b = b[b[:, 3] >= 0]
        bots[st] = (tp, pp, b, {days: np.array([pp[np.searchsorted(tp, tp[k] - days * 1440, 'left'):k + 1].min() >= pp[k] for k in b[:, 0]], dtype=bool) for days in (1, 2)})
    return bots
def events_from(bots, used, kept, shift=0, low_days=2, minfall=5):
    """One row an EVENT, for the used years of the kept stations: a bottom whose fall began from a known top standing `minfall` hPa or more above it, and below which no report
    stands in the `low_days` days up to it. With a shift (minutes) every time is moved back by it: the turns of the barometer `shift` later are laid on the wind of now.
    An event's year and month are those of its (moved) sign. Columns: s, te (eve), tb (bottom), ts (sign), pb, fall, hours from the top to the bottom, year, month, cell."""
    R = {k: [] for k in ('s', 'te', 'tb', 'ts', 'pb', 'fall', 'fallhours', 'year', 'month', 'cell')}
    for i, st in enumerate(kept):
        tp, pp, b, lowest = bots[st]
        if not len(b): continue
        ib, isg, pb, top, itop, iev = b.T; tsg = tp[isg] - shift; day = np.clip(tsg // 1440, 0, NDAYS - 1); y = YEAR_OF[day]; m = MONTH_OF[day]
        sel = lowest[low_days] & (top - pb >= minfall) & (iev >= 0) & (tsg >= 0) & (tsg < NDAYS * 1440) & used[st][y]
        for k, v in (('s', np.full(int(sel.sum()), i)), ('te', tp[np.maximum(iev, 0)][sel] - shift), ('tb', tp[ib][sel] - shift), ('ts', tsg[sel]), ('pb', pb[sel]), ('fall', (top - pb)[sel]), ('fallhours', ((tp[ib] - tp[itop]) / 60.0)[sel]),
                     ('year', y[sel]), ('month', m[sel]), ('cell', (y * 12 + m)[sel])): R[k].append(v)
    R = {k: np.concatenate(v) for k, v in R.items()}; R['half'] = ((R['month'] >= 3) & (R['month'] <= 8)).astype(np.int64); return R
CLASSES = (('very low', 0, 982), ('low', 983, 995), ('middling', 996, 1012), ('high', 1013, 9999))          # 982 hPa is 29 inches; 1012.5 hPa is 29.9 inches
BANDS = (('970 hPa or less', 0, 970), ('971 to 982', 971, 982), ('983 to 989', 983, 989), ('990 to 995', 990, 995))
def pclass(R): return np.array([next(i for i, (_, a, b) in enumerate(CLASSES) if a <= p <= b) for p in R['pb']], dtype=np.int64)

# ---------- the wind about an event ----------
def climate(data, used, kept):
    """For each kept station: the mean reported speed (knots) by month of the year and hour of the day (universal time), over the usable reports with a speed in its used
    years. Reckoned once."""
    C = {}
    for st in kept:
        d = data[st]; ok = (d['spd'] >= 0) & (d['t'] >= 0) & (d['t'] < NDAYS * 1440); t = d['t'][ok]; ok2 = used[st][YEAR_OF[t // 1440]]; t = t[ok2]; sp = d['spd'][ok][ok2].astype(float); key = MONTH_OF[t // 1440] * 24 + (t % 1440) // 60
        C[st] = (np.bincount(key, weights=sp, minlength=288) / np.maximum(np.bincount(key, minlength=288), 1)).reshape(12, 24)
    return C
def north(deg): return ((deg >= 300) & (deg <= 360)) | ((deg >= 10) & (deg <= 60))
def raw_winds(data, kept):
    """For each kept station: times, speeds and directions of its usable reports with a speed. A direction of 010 to 360 is a direction; a calm (000) and a variable wind
    have none."""
    Wr = {}
    for st in kept: d = data[st]; ok = (d['spd'] >= 0) & (d['t'] >= 0) & (d['t'] < NDAYS * 1440); Wr[st] = (d['t'][ok], d['spd'][ok].astype(float), d['deg'][ok])
    return Wr
def winds(Wr, kept, CL, speeds=None):
    """Cumulative sums over each station's reports: the count, the plain speed, the anomaly (speed less the station's mean for that month and hour), reports of 22 knots or
    more, reports with a direction, the northerly among them, and the same two among reports of 22 knots or more. `speeds` replaces the speeds (for the plants)."""
    Wd = {}; c0 = lambda x: np.concatenate([[0.0], np.cumsum(x)])
    for st in kept:
        t, sp, dg = Wr[st]; sp = sp if speeds is None else speeds[st]; an = sp - CL[st][MONTH_OF[t // 1440], (t % 1440) // 60]; hasd = (dg >= 10) & (dg <= 360); no = hasd & north(dg); strong = sp >= 22
        Wd[st] = dict(t=t, cn=c0(np.ones(len(t))), csp=c0(sp), can=c0(an), c22=c0(strong.astype(float)), cd=c0(hasd.astype(float)), cno=c0(no.astype(float)), cd22=c0((hasd & strong).astype(float)), cno22=c0((no & strong).astype(float)))
    return Wd
def win(w, a, b, keys=('cn', 'csp', 'can')):
    """Sums over the reports with a time after a and up to and including b."""
    i = np.searchsorted(w['t'], a, 'right'); j = np.searchsorted(w['t'], b, 'right'); return tuple(w[k][j] - w[k][i] for k in keys)
def about(R, Wd, kept, need=8, need_at=3, curves=False):
    """For each event, means of the reports' speeds, plain (_sp) and as anomalies (_an): BEFORE (b: the six hours up to the eve), AFTER (a: the six hours after the sign),
    AT (at: the two hours up to and including the sign); the first draft's BEFORE (b0: the six hours up to the bottom) and AFTER counted from the bottom (ab); the northerly
    shares before and after; whether a report of 22 knots or more stands in each window; the whole-day plain means (the 24 hours after the sign; the 24 up to the eve).
    ok: BEFORE and AFTER each rest on `need` reports or more. With curves: the anomaly hour by hour from 24 hours before to 24 after the sign, and the bottom."""
    n = len(R['s']); nan = lambda: np.full(n, np.nan)
    O = {k: nan() for k in ('b_sp', 'a_sp', 'at_sp', 'b_an', 'a_an', 'at_an', 'b0_an', 'ab_an', 'nb', 'na', 'na22', 's22b', 's22a', 'day_a', 'day_b')}; O['ok'] = np.zeros(n, dtype=bool)
    if curves: O['curve_s'] = np.full((n, 48), np.nan); O['curve_b'] = np.full((n, 48), np.nan)
    for si, st in enumerate(kept):
        m = np.flatnonzero(R['s'] == si)
        if not len(m): continue
        w = Wd[st]; te = R['te'][m]; tb = R['tb'][m]; ts = R['ts'][m]
        with np.errstate(divide='ignore', invalid='ignore'):
            cb, sb, ab = win(w, te - 360, te); ca, sa, aa = win(w, ts, ts + 360); ct, s_t, a_t = win(w, ts - 120, ts); c0b, _, a0b = win(w, tb - 360, tb); cab, _, aab = win(w, tb, tb + 360)
            O['b_sp'][m] = np.where(cb >= need, sb / cb, np.nan); O['b_an'][m] = np.where(cb >= need, ab / cb, np.nan); O['a_sp'][m] = np.where(ca >= need, sa / ca, np.nan); O['a_an'][m] = np.where(ca >= need, aa / ca, np.nan)
            O['at_sp'][m] = np.where(ct >= need_at, s_t / ct, np.nan); O['at_an'][m] = np.where(ct >= need_at, a_t / ct, np.nan); O['b0_an'][m] = np.where(c0b >= need, a0b / c0b, np.nan); O['ab_an'][m] = np.where(cab >= need, aab / cab, np.nan)
            db, nb, s22b = win(w, te - 360, te, ('cd', 'cno', 'c22')); da, na, s22a, d22, n22 = win(w, ts, ts + 360, ('cd', 'cno', 'c22', 'cd22', 'cno22'))
            O['nb'][m] = np.where(db >= 1, nb / db, np.nan); O['na'][m] = np.where(da >= 1, na / da, np.nan); O['na22'][m] = np.where(d22 >= 1, n22 / d22, np.nan); O['s22b'][m] = np.where(cb >= need, s22b > 0, np.nan); O['s22a'][m] = np.where(ca >= need, s22a > 0, np.nan)
            cda, sda = win(w, ts, ts + 1440, ('cn', 'csp')); cdb, sdb = win(w, te - 1440, te, ('cn', 'csp')); O['day_a'][m] = np.where(cda >= 24, sda / cda, np.nan); O['day_b'][m] = np.where(cdb >= 24, sdb / cdb, np.nan)
            if curves:
                for k in range(48):                                       # column 0: the hour 24 before; column 23: the hour up to and including the moment; column 24: the first hour after
                    for key, t0 in (('curve_s', ts), ('curve_b', tb)): c, an_ = win(w, t0 + 60 * (k - 24), t0 + 60 * (k - 23), ('cn', 'can')); O[key][m, k] = np.where(c >= 1, an_ / c, np.nan)
        O['ok'][m] = (cb >= need) & (ca >= need)
    return O

# ---------- figures with ranges ----------
def weights_months(nboot=None): rng = np.random.default_rng(SEED_M); return rng.multinomial(NY * 12, np.full(NY * 12, 1.0 / (NY * 12)), size=nboot or NBOOT).astype(float)
def weights_years(nboot=None): rng = np.random.default_rng(SEED_Y); return rng.multinomial(NY, np.full(NY, 1.0 / NY), size=nboot or NBOOT).astype(float)
def rng_of(reps): return (float(min(np.nanpercentile(reps['months'], 2.5), np.nanpercentile(reps['years'], 2.5))), float(max(np.nanpercentile(reps['months'], 97.5), np.nanpercentile(reps['years'], 97.5))))
def mean_of(v, cell, mask, Wm, Wy, w=None):
    """The mean of v over the events of the mask that have a value, each weighted by w (1 if None), with its range by redrawing months and years; the redrawn values too."""
    k = mask & np.isfinite(v); ww = np.ones(int(k.sum())) if w is None else w[k]; S = np.bincount(cell[k], weights=v[k] * ww, minlength=312); N = np.bincount(cell[k], weights=ww, minlength=312)
    o = dict(v=float(S.sum() / N.sum()) if N.sum() > 0 else float('nan'), n=int(k.sum()))
    with np.errstate(divide='ignore', invalid='ignore'): o['reps'] = dict(months=(Wm @ S) / (Wm @ N), years=(Wy @ S.reshape(NY, 12).sum(axis=1)) / (Wy @ N.reshape(NY, 12).sum(axis=1)))
    o['range'] = rng_of(o['reps']) if o['n'] else (float('nan'), float('nan')); return o
def less(A, Bf):
    """The difference of two means reckoned in the same redrawings."""
    reps = {k: A['reps'][k] - Bf['reps'][k] for k in ('months', 'years')}; return dict(v=A['v'] - Bf['v'], n=A['n'], n2=Bf['n'], reps=reps, range=rng_of(reps))
def within(v, cell, strata, m1, m2, Wm, Wy):
    """Class 1 less class 2 of v within the strata: in each stratum the two classes' means, the strata combined with the weights n1 n2 / (n1 + n2); ranges as the sheet's."""
    k = (m1 | m2) & np.isfinite(v); u, inv = np.unique(strata[k], return_inverse=True); ns = len(u); a = m1[k]; x = v[k]; c = cell[k]; T = np.zeros((4, ns, 312))
    np.add.at(T[0], (inv[a], c[a]), 1.0); np.add.at(T[1], (inv[a], c[a]), x[a]); np.add.at(T[2], (inv[~a], c[~a]), 1.0); np.add.at(T[3], (inv[~a], c[~a]), x[~a])
    def est(N1, S1, N2, S2):
        b = (N1 > 0) & (N2 > 0); wt = np.where(b, N1 * N2 / np.where(b, N1 + N2, 1.0), 0.0); tot = wt.sum(axis=-1)
        with np.errstate(divide='ignore', invalid='ignore'): return (wt * S1 / np.where(N1 > 0, N1, 1.0)).sum(axis=-1) / tot - (wt * S2 / np.where(N2 > 0, N2, 1.0)).sum(axis=-1) / tot
    Ty = T.reshape(4, ns, NY, 12).sum(axis=3); reps = dict(months=est(*(Wm @ T[j].T for j in range(4))), years=est(*(Wy @ Ty[j].T for j in range(4))))
    return dict(v=float(est(*T.sum(axis=2))), n=int(a.sum()), n2=int((~a).sum()), reps=reps, range=rng_of(reps))
def fm(F, d=2): return f"{F['v']:+.{d}f} (range {F['range'][0]:+.{d}f} to {F['range'][1]:+.{d}f}; events {F['n']}" + (f" and {F['n2']}" if 'n2' in F else '') + ')'
hold = lambda F: F['range'][0] <= 0 <= F['range'][1]; up = lambda F: F['v'] > 0 and F['range'][0] > 0; down = lambda F: F['v'] < 0 and F['range'][1] < 0
def clean(F): return {k: v for k, v in F.items() if k != 'reps'}
FIGS = ('M_low', 'M_verylow', 'M_mid', 'A_low', 'A_verylow', 'K', 'S', 'N')
def figures(R, O, Wm, Wy, w=None, only=None):
    """The sheet's figures. CHANGE: AFTER less BEFORE; GAIN: AFTER less AT; both in anomalies. only: a mask of events to use; w: a weight for each event."""
    pc = pclass(R); ok = O['ok'] if only is None else O['ok'] & only; low = ok & (pc <= 1); vlow = ok & (pc == 0); mid = ok & (pc == 2); ch = O['a_an'] - O['b_an']; ga = O['a_an'] - O['at_an']; c = R['cell']; F = {}
    F['M_low'] = mean_of(ch, c, low, Wm, Wy, w); F['M_verylow'] = mean_of(ch, c, vlow, Wm, Wy, w); F['M_mid'] = mean_of(ch, c, mid, Wm, Wy, w); F['M_high'] = mean_of(ch, c, ok & (pc == 3), Wm, Wy, w)
    F['A_low'] = mean_of(ga, c, low, Wm, Wy, w); F['A_verylow'] = mean_of(ga, c, vlow, Wm, Wy, w); F['A_mid'] = mean_of(ga, c, mid, Wm, Wy, w)
    F['K'] = within(ch, c, R['month'], low, mid, Wm, Wy); F['K_plain'] = less(F['M_low'], F['M_mid']); F['S'] = mean_of(np.where(np.isfinite(ch), (ch > 0) - 0.5, np.nan), c, low, Wm, Wy, w)
    both = low & np.isfinite(O['nb']) & np.isfinite(O['na']); F['N_after'] = mean_of(O['na'], c, both, Wm, Wy, w); F['N_before'] = mean_of(O['nb'], c, both, Wm, Wy, w); F['N'] = less(F['N_after'], F['N_before'])
    return F

# ---------- made-up worlds: the real wind beside the turns of another year's barometer ----------
SHIFTS = tuple((k, off) for k in list(range(-10, 0)) + list(range(1, 11)) for off in (-7, 0, 7))
SEL_W = BOT_W = CL_W = WR_W = WD_W = WM_W = WY_W = None
def planted(R, Wr, kept, kind):
    """The speeds of every station with a plant laid on the REPORTS about the very low and low events. 'after': three knots on every report in the six hours after the sign.
    'bottom': three knots on every report in the three hours up to and including the bottom. 'slack': from every report within three hours either side of the bottom, three
    knots times (1 less its distance from the bottom in hours over 3), not below a speed of nought."""
    pc = pclass(R); out = {}
    for si, st in enumerate(kept):
        t, sp, dg = Wr[st]; sp = sp.copy(); m = np.flatnonzero((R['s'] == si) & (pc <= 1))
        for e in m:
            if kind == 'after': i, j = np.searchsorted(t, [R['ts'][e], R['ts'][e] + 360], 'right'); sp[i:j] += 3.0
            elif kind == 'bottom': i, j = np.searchsorted(t, [R['tb'][e] - 180, R['tb'][e]], 'right'); sp[i:j] += 3.0
            else: i = np.searchsorted(t, R['tb'][e] - 180, 'left'); j = np.searchsorted(t, R['tb'][e] + 180, 'right'); sp[i:j] = np.maximum(sp[i:j] - 3.0 * (1 - np.abs(t[i:j] - R['tb'][e]) / 180.0), 0.0)
        out[st] = sp
    return out
def one_world(job):
    k, off = job; C, used, kept = SEL_W; R = events_from(BOT_W, used, kept, shift=(365 * k + off) * DAY); O = about(R, WD_W, kept); pc = pclass(R); low = O['ok'] & (pc <= 1); o = dict(k=k, off=off, n=int(O['ok'].sum()), low=int(low.sum()))
    o['W0'] = {n_: clean(F) for n_, F in figures(R, O, WM_W, WY_W).items()}; m0 = float(np.nanmean((O['a_an'] - O['b0_an'])[low]))
    for kind in ('after', 'bottom', 'slack'):
        O2 = about(R, winds(WR_W, kept, CL_W, speeds=planted(R, WR_W, kept, kind)), kept); low2 = O2['ok'] & (pc <= 1); F2 = figures(R, O2, WM_W, WY_W)
        o[kind] = dict(M_low=clean(F2['M_low']), A_low=clean(F2['A_low']), M0_rise=float(np.nanmean((O2['a_an'] - O2['b0_an'])[low2])) - m0)
    ch = O['a_an'] - O['b_an'] + np.where(pc <= 1, 0.5, 0.0); o['half'] = clean(mean_of(ch, R['cell'], low, WM_W, WY_W))
    return o
def worlds(out, procs=4, nboot=None):
    global SEL_W, BOT_W, CL_W, WR_W, WD_W, WM_W, WY_W
    import multiprocessing as mp
    out('Made-up worlds: the real wind beside the turns of the barometer of ANOTHER year (the same airfield, 365 k days later or earlier, k from 1 to 10, each with a week added or taken away: sixty). The unshifted pairing is not reckoned here.')
    okc = True
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}"); okc &= ok
    data = G.load_cache(out); SEL_W = E.select(data); C, used, kept = SEL_W; BOT_W = find_bottoms(data, kept); CL_W = climate(data, used, kept); WR_W = raw_winds(data, kept); WD_W = winds(WR_W, kept, CL_W); WM_W = weights_months(nboot); WY_W = weights_years(nboot)
    assert all((365 * k + off) != 0 for k, off in SHIFTS)
    with mp.get_context('fork').Pool(procs) as pool: res = pool.map(one_world, SHIFTS, chunksize=1)
    out('\n(1) The sixty worlds: the shift; events with both windows; of them very low or low; M_low and A_low with nothing planted')
    for o in res: out(f"   {o['k']:+3d} years {o['off']:+2d} days: {o['n']:6d} {o['low']:5d}; M_low {fm(o['W0']['M_low'])}; A_low {fm(o['W0']['A_low'])}")
    out('\n(2) The pass marks of the sheet')
    n = len(res); allok = okc; J = dict(worlds=res, marks={})
    def verdict(name, ok, what):
        nonlocal allok
        allok &= bool(ok); J['marks'][name] = bool(ok); out(f"   {name}: {'PASSES' if ok else 'FAILS'}: {what}")
    verdict('the small checks', okc, 'all pass' if okc else 'one fails')
    for nm, lim in (('M_low', 0.05), ('M_verylow', 0.10), ('M_mid', 0.03), ('A_low', 0.03), ('A_verylow', 0.08), ('K', 0.06), ('S', 0.01), ('N', 0.005)):
        Fs = [o['W0'][nm] for o in res]; vals = np.array([F['v'] for F in Fs]); h = sum(map(hold, Fs)); se = vals.std() / np.sqrt(n)
        verdict(f'W0 {nm}', h >= 52 and abs(vals.mean()) <= lim, f"the range holds nought in {h} of {n} (mark: 52); the mean of the values {vals.mean():+.4f} (mark: within {lim}); their spread {vals.std():.3f}; the mean over its standard error across the worlds {vals.mean() / se:+.1f}; mean width of the range {np.mean([F['range'][1] - F['range'][0] for F in Fs]):.2f}")
    dm = np.array([o['after']['M_low']['v'] - o['W0']['M_low']['v'] for o in res]); da = np.array([o['after']['A_low']['v'] - o['W0']['A_low']['v'] for o in res]); cl = sum(up(o['after']['M_low']) for o in res)
    verdict('W1, a blow planted after the sign', dm.min() >= 2.9 and dm.max() <= 3.0 + 1e-9 and da.min() >= 2.9 and da.max() <= 3.0 + 1e-9 and cl >= 54, f"M_low rises by {dm.min():.3f} to {dm.max():.3f} and A_low by {da.min():.3f} to {da.max():.3f} (mark: each between 2.9 and 3.0); M_low clear above nought in {cl} of {n} (mark: 54)")
    dm = np.array([o['bottom']['M_low']['v'] - o['W0']['M_low']['v'] for o in res]); da = np.array([o['bottom']['A_low']['v'] - o['W0']['A_low']['v'] for o in res])
    verdict('W2, a blow planted at the bottom', da.max() <= 0 and dm.max() <= 0.05, f"A_low changes by {da.min():+.3f} to {da.max():+.3f} (mark: does not rise in any world); M_low changes by {dm.min():+.3f} to {dm.max():+.3f} (mark: does not rise by more than 0.05). The FIRST FORM of this mark (A_low falls by half a knot or more in every world) is {'met' if da.max() <= -0.5 else 'NOT met'}: the sheet tells why it was replaced")
    dm = np.array([o['slack']['M_low']['v'] - o['W0']['M_low']['v'] for o in res]); da = np.array([o['slack']['A_low']['v'] - o['W0']['A_low']['v'] for o in res]); d0 = np.array([o['slack']['M0_rise'] for o in res])
    verdict('W3, a slack planted about the bottom', np.abs(dm).max() <= 0.4 and (d0 > dm).all() and da.min() > 0, f"M_low changes by {dm.min():+.3f} to {dm.max():+.3f} (mark: within 0.4 either way); the first draft's figure (BEFORE up to the bottom) rises by {d0.min():+.3f} to {d0.max():+.3f} (mark: by more than M_low in every world); A_low rises by {da.min():+.3f} to {da.max():+.3f} (mark: rises)")
    out(f"   (printed, no mark) with HALF A KNOT planted after the sign, M_low is clear above nought in {sum(up(o['half']) for o in res)} of {n} worlds")
    out(f"\nALL MARKS {'PASS' if allok else 'DO NOT PASS'}"); J['all_pass'] = bool(allok); return J

# ---------- the scoring ----------
def score(out, shift=0, nboot=None):
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}")
    data = G.load_cache(out); C, used, kept = E.select(data); bots = find_bottoms(data, kept); CL = climate(data, used, kept); Wr = raw_winds(data, kept); Wd = winds(Wr, kept, CL); Wm = weights_months(nboot); Wy = weights_years(nboot)
    R = events_from(bots, used, kept, shift=shift); O = about(R, Wd, kept, curves=True); pc = pclass(R); ok = O['ok']; low = ok & (pc <= 1); ch = O['a_an'] - O['b_an']; ga = O['a_an'] - O['at_an']; c = R['cell']; J = {}
    out(f"\n(1) The events: {len(R['s'])} at {len(kept)} airfields; with BEFORE and AFTER both resting on 8 reports or more: {int(ok.sum())}; by class (very low, low, middling, high): " + ', '.join(str(int((ok & (pc == k)).sum())) for k in range(4)))
    F = figures(R, O, Wm, Wy); J['figures'] = {k: clean(v) for k, v in F.items()}
    LAB = dict(M_low='the mean CHANGE (AFTER less BEFORE), very low and low bottoms', M_verylow='the same, very low bottoms', M_mid='the same, middling bottoms', M_high='the same, high bottoms (no line)', A_low='the mean GAIN (AFTER less AT), very low and low bottoms',
               A_verylow='the same, very low bottoms', A_mid='the same, middling bottoms (no line)', K='CHANGE, very low and low less middling, within the month of the year', K_plain='the same, plain (no line)',
               S='the share of very low and low events with a CHANGE above nought, less a half', N_after='the northerly share of the reports AFTER, very low and low', N_before='the same BEFORE', N='their difference')
    out('\n(2) The figures (knots, as anomalies from the daily round; N and S are shares)')
    for k in ('M_low', 'M_verylow', 'M_mid', 'M_high', 'A_low', 'A_verylow', 'A_mid', 'K', 'K_plain', 'S', 'N_after', 'N_before', 'N'): out(f"   {k} ({LAB[k]}): {fm(F[k], 3 if k in ('S', 'N', 'N_after', 'N_before') else 2)}")
    blk = R['ts'] // 720; wb = 1.0 / np.bincount(blk - blk.min())[blk - blk.min()]; once = figures(R, O, Wm, Wy, w=wb); halves = {h: figures(R, O, Wm, Wy, only=R['half'] == h) for h in (1, 0)}; J['once'] = {k: clean(v) for k, v in once.items()}; J['halves'] = {str(h): {k: clean(v) for k, v in halves[h].items()} for h in halves}
    out('\n(3) The lines')
    lines = {}
    def line(name, okv, what): lines[name] = okv if okv is None else bool(okv); out(f"   {name}: {'VOID' if okv is None else ('HELD' if okv else 'FAILED')}. {what}")
    fl = lambda Fx: None if Fx['n'] < 300 else True
    line('L1', fl(F['M_low']) and up(F['M_low']), f"M_low {fm(F['M_low'])} (the line: above nought and clear)")
    line('L2', fl(F['M_verylow']) and up(F['M_verylow']), f"M_verylow {fm(F['M_verylow'])} (the line: above nought and clear)")
    line('L3', fl(F['A_low']) and up(F['A_low']), f"A_low {fm(F['A_low'])} (the line: above nought and clear)")
    line('L4', fl(F['A_verylow']) and up(F['A_verylow']), f"A_verylow {fm(F['A_verylow'])} (the line: above nought and clear)")
    line('L5', up(F['K']), f"K {fm(F['K'])} (the line: above nought and clear)")
    line('L6', down(F['M_mid']), f"M_mid {fm(F['M_mid'])} (the line: below nought and clear)")
    line('L7a', up(F['N']), f"N {fm(F['N'], 3)}; after {F['N_after']['v']:.3f}, before {F['N_before']['v']:.3f} (the line: above nought and clear)")
    line('L7b', F['N_after']['v'] >= 1 / 3, f"N_after {F['N_after']['v']:.3f} (the line: a third or more)")
    line('L8', up(F['S']), f"S {fm(F['S'], 3)}: the share with a CHANGE above nought is {0.5 + F['S']['v']:.3f} (the line: above a half and clear)")
    J['lines'] = lines; out(f"\n   Held {sum(1 for v in lines.values() if v is True)} of {sum(1 for v in lines.values() if v is not None)} lines scored.")
    out('   The two checks the reading rules name: M_low with every half-day counted once ' + fm(once['M_low']) + '; M_low from April to September ' + fm(halves[1]['M_low']) + ', from October to March ' + fm(halves[0]['M_low']))
    out('   Beside them, for the other chief figures: every half-day once: M_verylow ' + fm(once['M_verylow']) + '; A_low ' + fm(once['A_low']) + '; M_mid ' + fm(once['M_mid']) + '; K ' + fm(once['K']))
    out('\n(4) Printed beside, as the sheet promised (not scored)'); beside = {}
    def row(mask):
        m = ok & mask; n = int(m.sum())
        if n == 0: return dict(n=0)
        d = dict(n=n, b_sp=float(np.nanmean(O['b_sp'][m])), at_sp=float(np.nanmean(O['at_sp'][m])), a_sp=float(np.nanmean(O['a_sp'][m])), b_an=float(np.nanmean(O['b_an'][m])), at_an=float(np.nanmean(O['at_an'][m])), a_an=float(np.nanmean(O['a_an'][m])),
                 change=clean(mean_of(ch, c, m, Wm, Wy)), gain=clean(mean_of(ga, c, m, Wm, Wy)), pos=float((ch[m] > 0).mean()), median=float(np.nanmedian(ch[m])), s22b=float(np.nanmean(O['s22b'][m])), s22a=float(np.nanmean(O['s22a'][m])),
                 nb=float(np.nanmean(O['nb'][m])), na=float(np.nanmean(O['na'][m])), na22=float(np.nanmean(O['na22'][m])) if np.isfinite(O['na22'][m]).any() else float('nan'), n22=int(np.isfinite(O['na22'][m]).sum()),
                 change0=clean(mean_of(O['a_an'] - O['b0_an'], c, m, Wm, Wy)), changeb=clean(mean_of(O['ab_an'] - O['b0_an'], c, m, Wm, Wy)), day=clean(mean_of(O['day_a'] - O['day_b'], c, m, Wm, Wy)))
        return d
    def show(lab, d):
        if d['n'] == 0: out(f"      {lab}: no events"); return
        out(f"      {lab}: events {d['n']}; plain knots BEFORE {d['b_sp']:.2f}, AT {d['at_sp']:.2f}, AFTER {d['a_sp']:.2f}; anomalies {d['b_an']:+.2f}, {d['at_an']:+.2f}, {d['a_an']:+.2f}; CHANGE {fm(d['change'])}; GAIN {fm(d['gain'])}; share with a CHANGE above nought {d['pos']:.3f}, median {d['median']:+.2f}; "
            f"a report of 22 knots or more BEFORE {d['s22b']:.3f}, AFTER {d['s22a']:.3f}; northerly BEFORE {d['nb']:.3f}, AFTER {d['na']:.3f}, among reports of 22 knots or more AFTER {d['na22']:.3f} ({d['n22']} events with such); "
            f"the first draft's CHANGE (BEFORE up to the bottom) {fm(d['change0'])}; AFTER counted from the bottom less that BEFORE {fm(d['changeb'])}; the whole day after less the whole day before, plain {fm(d['day'])}")
    out('   (a) By class and by finer band of the bottom')
    beside['classes'] = {}
    for k, (lab, a, b) in enumerate(CLASSES): d = row(pc == k); beside['classes'][lab] = d; show(lab, d)
    d = row(pc <= 1); beside['classes']['very low and low'] = d; show('very low and low together', d)
    for lab, a, b in BANDS: d = row((R['pb'] >= a) & (R['pb'] <= b)); beside['classes'][lab] = d; show(lab, d)
    out('   (b) The curves: the mean over events of each event\'s own hourly mean anomaly, from 24 hours before to 24 after; first counted from the sign, then from the bottom; the hour at which each is highest')
    beside['curves'] = {}
    for lab, mask in [(CLASSES[k][0], pc == k) for k in range(4)] + [('very low and low', pc <= 1)]:
        m = ok & mask; cs = np.nanmean(O['curve_s'][m], axis=0); cb_ = np.nanmean(O['curve_b'][m], axis=0); hr = lambda k: (k - 24) if k < 24 else (k - 23); beside['curves'][lab] = dict(sign=[float(x) for x in cs], bottom=[float(x) for x in cb_])
        out(f"      {lab}, from the sign:   " + ' '.join(f"{x:+.2f}" for x in cs) + f" | highest in hour {hr(int(np.argmax(cs))):+d}"); out(f"      {lab}, from the bottom: " + ' '.join(f"{x:+.2f}" for x in cb_) + f" | highest in hour {hr(int(np.argmax(cb_))):+d}")
    out('   (c) M_low, A_low (very low and low) and M_mid (middling) apart')
    beside['splits'] = {}
    def split(lab, mask, wts=None, Rr=None, Oo=None):
        Rx, Ox = (R, O) if Rr is None else (Rr, Oo); Fx = figures(Rx, Ox, Wm, Wy, w=wts, only=mask); beside['splits'][lab] = {k: clean(Fx[k]) for k in ('M_low', 'M_verylow', 'A_low', 'M_mid', 'K')}
        out(f"      {lab}: M_low {fm(Fx['M_low'])}; A_low {fm(Fx['A_low'])}; M_mid {fm(Fx['M_mid'])}; M_verylow {fm(Fx['M_verylow'])}")
    for h, lab in ((1, 'April to September'), (0, 'October to March')): split(lab, R['half'] == h)
    for lab, ms in (('December to February', (11, 0, 1)), ('March to May', (2, 3, 4)), ('June to August', (5, 6, 7)), ('September to November', (8, 9, 10))): split(lab, np.isin(R['month'], ms))
    for i, st in enumerate(kept): split(NAME[st], R['s'] == i)
    split('2000 to 2012', R['year'] <= 12); split('2013 to 2025', R['year'] >= 13)
    h3 = (R['ts'] % 1440) // 180
    for k in range(8): split(f'sign at {3 * k:02d} to {3 * k + 2:02d} h', h3 == k)
    split('sign before noon', (R['ts'] % 1440) < 720); split('sign after noon', (R['ts'] % 1440) >= 720)
    split('every half-day counted once', None, wts=wb)
    o = np.argsort(R['ts'], kind='stable'); tss = R['ts'][o]; lo_ = np.searchsorted(tss, R['ts'] - 360, 'left'); hi_ = np.searchsorted(tss, R['ts'] + 360, 'right'); ss = R['s'][o]; nair = np.array([len(set(ss[a:b].tolist())) for a, b in zip(lo_, hi_)])
    for lab, a, b in (('signed alone or with one other airfield within six hours', 1, 2), ('with 2 to 4 others', 3, 5), ('with 5 to 10 others', 6, 11)): split(lab, (nair >= a) & (nair <= b))
    key = R['s'] * 10 ** 8 + R['tb']; srt = np.sort(R['s'] * 10 ** 8 + R['ts']); prev = np.searchsorted(srt, key, 'left') - 1; chain = (prev >= 0) & (srt[np.maximum(prev, 0)] // 10 ** 8 == R['s']) & (R['tb'] - srt[np.maximum(prev, 0)] % 10 ** 8 <= 1440) & (srt[np.maximum(prev, 0)] % 10 ** 8 < R['ts'])
    split('the first of a chain (no other event at the airfield signed in the 24 hours before the bottom)', ~chain)
    lag = R['ts'] - R['tb']
    for lab, m_ in (('the sign under 2 hours after the bottom', lag < 120), ('2 to 4 hours', (lag >= 120) & (lag <= 240)), ('over 4 hours', lag > 240)): split(lab, m_)
    pbs = R['pb'][o]; lowest_near = np.array([R['pb'][i] <= pbs[a:b].min() for i, (a, b) in enumerate(zip(lo_, hi_))])
    flat12 = (R['ts'] - R['te']) >= 720
    split('the bottom is the lowest of the airfields signed within six hours either side', lowest_near); split('the rest', ~lowest_near)
    split('the barometer stood within 1 hPa of its bottom for 12 hours or more before the sign (the eve 12 hours or more before the sign)', flat12); split('the rest of those', ~flat12)
    rise6 = np.full(len(R['s']), np.nan)
    for si, st in enumerate(kept):
        tp, pp, _, _ = bots[st]; m = np.flatnonzero(R['s'] == si); tq = R['ts'][m] + shift; i0 = np.searchsorted(tp, tq, 'right') - 1; i1 = np.searchsorted(tp, tq + 360, 'right') - 1; good = (i1 >= 0) & (tq + 360 - tp[np.maximum(i1, 0)] <= 60); rise6[m] = np.where(good, pp[np.maximum(i1, 0)] - pp[np.maximum(i0, 0)], np.nan)
    for lab, m_ in (('the barometer rose under 2 hPa in the six hours after the sign (an explanation, not a forecast)', rise6 < 2), ('rose 2 to 5', (rise6 >= 2) & (rise6 <= 5)), ('rose 6 or more', rise6 >= 6)): split(lab, m_)
    split('falls of 8 hPa or more only', R['fall'] >= 8)
    R1 = events_from(bots, used, kept, shift=shift, low_days=1); O1 = about(R1, Wd, kept); split('the lowest of one day for two', None, Rr=R1, Oo=O1)
    b3 = find_bottoms(data, kept, rev=3); R3 = events_from(b3, used, kept, shift=shift); O3 = about(R3, Wd, kept); split('3 hPa for every 2', None, Rr=R3, Oo=O3)
    out('   (d) K at equal fall (very low and low less middling, within the month of the year)')
    beside['K_fall'] = {}
    for lab, a, b in (('5 to 7 hPa', 5, 7), ('8 to 11', 8, 11), ('12 to 19', 12, 19), ('20 or more', 20, 999)):
        mk = ok & (R['fall'] >= a) & (R['fall'] <= b); d = within(ch, c, R['month'], mk & (pc <= 1), mk & (pc == 2), Wm, Wy); beside['K_fall'][lab] = clean(d); out(f"      falls of {lab}: {fm(d)}")
    if shift == 0:
        out('   (e) The same figures with the events moved by whole days (made after the seal only: where a figure is the round of the day it will stay, where it is the turn\'s it will go)')
        beside['moved'] = {}
        for dd in (-3, -2, -1, 1, 2, 3):
            Rm = events_from(bots, used, kept, shift=dd * DAY); Om = about(Rm, Wd, kept); Fm = figures(Rm, Om, Wm, Wy); beside['moved'][str(dd)] = {k: clean(Fm[k]) for k in ('M_low', 'A_low', 'M_mid')}
            out(f"      the turns of {abs(dd)} day{'s' if abs(dd) > 1 else ''} {'later' if dd > 0 else 'earlier'} laid on the wind: M_low {fm(Fm['M_low'])}; A_low {fm(Fm['A_low'])}; M_mid {fm(Fm['M_mid'])}")
    J['beside'] = beside; return J

# ---------- small checks of the turn-finder on hand-made series (run in every mode) ----------
def self_checks():
    res = []
    def chk(name, ok): res.append((name, bool(ok)))
    half = lambda vals: (np.arange(len(vals)) * 30, np.array(vals))
    tp, pp = half([1000, 1002, 1004, 1002, 1000, 998, 998, 999, 1000, 1001]); b = bottoms(tp, pp)
    chk('a plain bottom after a known top: the latest of two equal lowest reports; the sign at the first report 2 above; the eve at the latest report 2 above before it', [tuple(r) for r in b] == [(6, 8, 998, 1004, 2, 4)])
    tp, pp = half([1004, 1002, 1000, 998, 999, 1000, 1001]); b = bottoms(tp, pp); chk('a fall from the beginning of the record has no known top', [tuple(r)[:5] for r in b] == [(3, 5, 998, -1, -1)])
    tp, pp = half([1000, 1002, 1004, 1002, 1000, 1001, 1000, 999, 1001, 1002]); b = bottoms(tp, pp); chk('a rise of one inside the fall is passed over; the eve is the latest report 2 above the bottom', [tuple(r) for r in b] == [(7, 8, 999, 1004, 2, 5)])
    tp, pp = half([1000, 1002, 1004, 1002, 1010, 1002, 1000, 998, 1000]); b = bottoms(tp, pp); chk('a break ends the following: no bottom with a known top after it', all(r[3] == -1 for r in b))
    tp = np.array([0, 30, 60, 90, 400, 430, 460, 490]); pp = np.array([1000, 1002, 1004, 1002, 1000, 998, 1000, 1001]); b = bottoms(tp, pp); chk('a gap of more than three hours ends the following', all(r[3] == -1 for r in b))
    tp, pp = half([1000, 1002, 1004, 1002, 1000, 1002, 1004, 1002, 1000, 998, 1000]); b = bottoms(tp, pp); chk('two bottoms in turn, each with its own top and eve', [tuple(r) for r in b] == [(4, 5, 1000, 1004, 2, 3), (9, 10, 998, 1004, 6, 8)])
    tp, pp = half([1010, 1008, 1006, 1004, 1006, 1008, 1006, 1004, 1002, 1004]); b = bottoms(tp, pp); chk('a later, lower bottom after a small rise is a bottom too', [tuple(r)[:3] for r in b] == [(3, 4, 1004), (8, 9, 1002)])
    chk('northerly: 300 through 360 to 060, a calm and a variable wind not', list(north(np.array([290, 300, 360, 10, 60, 70, 0, -2]))) == [False, True, True, True, True, False, False, False])
    return res

def count(out):
    out('Count mode: the bottoms of the barometer (its turns from falling to rising) at the kept airfields. Nothing here says anything of the wind.')
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}")
    data = G.load_cache(out); C, used, kept = E.select(data); bots = find_bottoms(data, kept)
    out(f"\n(1) Airfields kept and years used as in the study of rain from the east ({len(kept)}): " + ', '.join(NAME[s] for s in kept))
    for minfall, days in ((5, 2), (5, 1), (8, 2)):
        R = events_from(bots, used, kept, low_days=days, minfall=minfall); pc = pclass(R); n = len(R['s'])
        out(f"\n(2) EVENTS: a bottom after a fall of {minfall} hPa or more from a known top, below which no report stands in the {days} days up to it: {n}")
        out('   by how low the bottom stood: ' + '; '.join(f"{lab} ({'to ' + str(b) if a == 0 else (str(a) + ' or more' if b > 9000 else str(a) + ' to ' + str(b))} hPa) {int((pc == k).sum())}" for k, (lab, a, b) in enumerate(CLASSES))
            + '; finer: ' + '; '.join(f"{lab} {int(((R['pb'] >= a) & (R['pb'] <= b)).sum())}" for lab, a, b in BANDS))
        if (minfall, days) != (5, 2): continue
        out('   by airfield (very low, low, middling, high): ' + '; '.join(f"{NAME[st]} " + ', '.join(str(int(((R['s'] == i) & (pc == k)).sum())) for k in range(4)) for i, st in enumerate(kept)))
        out('   by month of the year (very low, low, middling, high): ' + '; '.join(f"{mo + 1}: " + ', '.join(str(int(((R['month'] == mo) & (pc == k)).sum())) for k in range(4)) for mo in range(12)))
        out('   by year, all classes: ' + ' '.join(str(int((R['year'] == y).sum())) for y in range(NY)))
        lag = (R['ts'] - R['tb']) / 60.0; ev = (R['tb'] - R['te']) / 60.0
        out(f"   all events: hours from the bottom to the sign: median {np.median(lag):.1f}, over six hours in {100 * (lag > 6).mean():.0f} of 100; hours from the eve to the bottom: median {np.median(ev):.1f}, over six hours in {100 * (ev > 6).mean():.0f} of 100")
        for k, (lab, a, b) in enumerate(CLASSES):
            m = pc == k
            out(f"   {lab}: the fall, hPa: median {np.median(R['fall'][m]):.0f}; hours from the top to the bottom: median {np.median(R['fallhours'][m]):.0f}; from the bottom to the sign: median {np.median(lag[m]):.1f}; from the eve to the bottom: median {np.median(ev[m]):.1f}; "
                f"in October to March {100 * (R['half'][m] == 0).mean():.0f} of 100")
        days_ = R['ts'] // 1440; out(f"   the events fall on {len(np.unique(days_))} different days; days with events at 6 airfields or more: {int((np.bincount(np.unique(np.stack([days_, R['s']]), axis=1)[0] - days_.min()) >= 6).sum())}")
        hr = (R['ts'] % 1440) // 180; out('   the sign of the rise by 3-hour block of the day (00 to 02 h and so on), very low and low together; then middling; then high: ' + ' '.join(str(int(((hr == h) & (pc <= 1)).sum())) for h in range(8)) + ' | ' + ' '.join(str(int(((hr == h) & (pc == 2)).sum())) for h in range(8)) + ' | ' + ' '.join(str(int(((hr == h) & (pc == 3)).sum())) for h in range(8)))

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    os.makedirs(B + 'out', exist_ok=True); lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    if mode == 'count':
        count(out); open(B + 'out/count.out', 'w').write('\n'.join(lines_) + '\n')
    elif mode == 'worlds':
        J = worlds(out); open(B + 'out/worlds.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/worlds.json', 'w'), indent=1, default=float)
    elif mode == 'rehearse':
        k = int(sys.argv[2]); assert k != 0, 'a rehearsal is on the barometer of another year'
        out(f'A DRESS REHEARSAL, not the real pairing: the wind beside the turns of the barometer {k:+d} years (365 days each) away.')
        J = score(out, shift=365 * k * DAY, nboot=400); open(B + 'out/rehearse.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/rehearse.json', 'w'), indent=1, default=float)
    elif mode == 'real':
        assert os.path.exists(B + 'SEALED-AT'), 'the sheet is not sealed: the real pairing is not reckoned'
        out('The real pairing: the wind beside the turns of the barometer of its own hours. The sheet was sealed at ' + open(B + 'SEALED-AT').read().strip() + '.')
        J = score(out); open(B + 'out/real.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/real.json', 'w'), indent=1, default=float)
    else: print('blow.py count | worlds | rehearse K | real'); sys.exit(2)
