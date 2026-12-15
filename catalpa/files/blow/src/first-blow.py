# blow.py: "First rise after low foretells stronger blow" (the second rhyme on FitzRoy's barometers), counted on the half-hourly reports of English airfields.
#   blow.py count          -> out/count.out   the turns of the barometer from falling to rising (bottoms), by how low the bottom stood; how many, where, when.
#                                              NOTHING of the wind is reckoned or printed in this mode.
#   blow.py worlds         -> out/worlds.out  made-up worlds: the real wind beside the turns of ANOTHER year's barometer (sixty shifts), with and without a planted blow.
#   blow.py rehearse K     -> out/rehearse.out  everything the real mode prints, on the turns of the barometer K years away (K not 0).
#   blow.py real           -> out/real.out    the real pairing. It refuses to run until ~/blow/SEALED-AT exists.
# The reports are read as in ~/glass (its cache of the reports as read; its pressure, its breaks); the wind is east.py's reading of the report.
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread, before numpy is imported
import sys, json, datetime
import numpy as np
H = os.path.expanduser; B = H('~/blow/'); sys.path.insert(0, H('~/glass/src'))
import glass as G
E = G.E; S7 = G.S7; NAME = G.NAME; NY = G.NY; NDAYS = G.NDAYS; YEAR_OF, MONTH_OF = G.YEAR_OF, G.MONTH_OF
SEED_M, SEED_Y = 20261220, 20261221; NBOOT = 2000; DAY = 1440

# ---------- the bottoms ----------
def bottoms(tp, pp, rev=2, maxgap=180, brk=5, close=60):
    """The turns of the barometer from falling to rising, read forwards over the reports that have a pressure (as reported).
    The glass is followed by its turns: it is FALLING once a report stands `rev` hPa or more below the highest since the last turn, RISING once one stands `rev` or more
    above the lowest since the last turn. A BOTTOM is the lowest pressure of a fall; it is known as a bottom at the SIGN of the rise, the first report standing `rev` or more
    above it. The bottom's time is that of the LATEST report that stood at the lowest pressure before the sign.
    A gap of more than `maxgap` minutes between successive pressures, or a break (two successive pressures not more than `close` minutes apart differing by `brk` or more),
    ends the following: the glass is then not known until a new turn is seen, and the fall that follows has no known top.
    Returns one row a bottom: (index of the bottom's report, index of the sign's report, the bottom's pressure, the pressure of the top the fall began from or -1 if not
    known, index of that top's report or -1)."""
    out = []; n = len(tp)
    if n < 3: return np.zeros((0, 5), dtype=np.int64)
    mode = None; hi = lo = int(pp[0]); ihi = ilo = 0; topknown = False; top = -1; itop = -1
    for i in range(1, n):
        p = int(pp[i])
        if tp[i] - tp[i - 1] > maxgap or (tp[i] - tp[i - 1] <= close and abs(p - int(pp[i - 1])) >= brk):
            mode = None; hi = lo = p; ihi = ilo = i; topknown = False; continue
        if mode is None:
            if p >= hi: hi, ihi = p, i
            if p <= lo: lo, ilo = p, i
            if p <= hi - rev: mode = 'F'; lo, ilo = p, i; topknown = False          # a fall, but whether its top was a turn is not known
            elif p >= lo + rev: mode = 'R'; hi, ihi = p, i
        elif mode == 'F':
            if p <= lo: lo, ilo = p, i
            elif p >= lo + rev:
                out.append((ilo, i, lo, top if topknown else -1, itop if topknown else -1)); mode = 'R'; hi, ihi = p, i
        else:
            if p >= hi: hi, ihi = p, i
            elif p <= hi - rev: mode = 'F'; top, itop = hi, ihi; topknown = True; lo, ilo = p, i
    return np.array(out, dtype=np.int64).reshape(-1, 5)
def events(data, used, kept, low_days=2, minfall=5, shift=0, **kw):
    """One row an EVENT, for the used years of the kept stations: a bottom whose fall began from a known top standing `minfall` hPa or more above it, and which is the lowest
    pressure reported in the `low_days` days up to it (so that the sign is the FIRST rise after the low, not a later one).
    Columns: s, t_bottom, t_sign, p_bottom, fall (top less bottom), hours from the top to the bottom, year, month, cell.
    With a shift (minutes), the turns are found in the pressures as they stand and every time is then moved back by the shift: the turns of the barometer `shift` later are
    laid on the wind of now. Year, month and used year are those of the moved time."""
    R = {k: [] for k in ('s', 'tb', 'ts', 'pb', 'fall', 'fallhours', 'year', 'month', 'cell')}
    for i, st in enumerate(kept):
        tp, pp = G.series(data[st]); b = bottoms(tp, pp, **kw)
        if not len(b): continue
        ib, isg, pb, top, itop = b.T; ok = top >= 0; ib, isg, pb, top, itop = ib[ok], isg[ok], pb[ok], top[ok], itop[ok]
        lowest = np.array([pp[np.searchsorted(tp, tp[k] - low_days * 1440, 'left'):k + 1].min() >= pp[k] for k in ib]); tsg = tp[isg] - shift; day = np.clip(tsg // 1440, 0, NDAYS - 1); y = YEAR_OF[day]; m = MONTH_OF[day]
        sel = lowest & (top - pb >= minfall) & (tsg >= 0) & (tsg < NDAYS * 1440) & used[st][y]
        for k, v in (('s', np.full(int(sel.sum()), i)), ('tb', tp[ib][sel] - shift), ('ts', tsg[sel]), ('pb', pb[sel]), ('fall', (top - pb)[sel]), ('fallhours', ((tp[ib] - tp[itop]) / 60.0)[sel]), ('year', y[sel]), ('month', m[sel]), ('cell', (y * 12 + m)[sel])): R[k].append(v)
    return {k: np.concatenate(v) for k, v in R.items()}
CLASSES = (('very low', 0, 982), ('low', 983, 995), ('middling', 996, 1008), ('high', 1009, 9999))          # 982 hPa is 29 inches; 1009 hPa is 29.8 inches
def pclass(R): return np.array([next(i for i, (_, a, b) in enumerate(CLASSES) if a <= p <= b) for p in R['pb']], dtype=np.int64)

# ---------- the wind about an event ----------
def climate(data, used, kept):
    """For each kept station: the mean reported speed (knots) by month of the year and hour of the day (universal time), over the usable reports with a speed in its used years."""
    C = {}
    for st in kept:
        d = data[st]; ok = (d['spd'] >= 0) & (d['t'] >= 0) & (d['t'] < NDAYS * 1440); t = d['t'][ok]; day = t // 1440; ok2 = used[st][YEAR_OF[day]]; t = t[ok2]; sp = d['spd'][ok][ok2].astype(float); key = MONTH_OF[t // 1440] * 24 + (t % 1440) // 60
        C[st] = (np.bincount(key, weights=sp, minlength=288) / np.maximum(np.bincount(key, minlength=288), 1)).reshape(12, 24)
    return C
def north(deg): return ((deg >= 300) & (deg <= 360)) | ((deg >= 1) & (deg <= 60))
def winds(data, kept, CL, plant=None):
    """For each kept station: the times of its usable reports with a speed; cumulative sums of the plain speed, of the anomaly (speed less the station's mean for that
    month and hour) and of the count; the same for reports with a direction (010 to 360) and for the northerly among them (300 through 360 to 060); the plain speeds."""
    Wd = {}
    for st in kept:
        d = data[st]; ok = (d['spd'] >= 0) & (d['t'] >= 0) & (d['t'] < NDAYS * 1440); t = d['t'][ok]; sp = d['spd'][ok].astype(float); dg = d['deg'][ok]
        if plant is not None: sp = sp + plant[st][ok]
        an = sp - CL[st][MONTH_OF[t // 1440], (t % 1440) // 60]; hasd = (dg >= 1) & (dg <= 360); c0 = lambda x: np.concatenate([[0.0], np.cumsum(x)])
        Wd[st] = dict(t=t, sp=sp, csp=c0(sp), can=c0(an), cn=c0(np.ones(len(t))), cd=c0(hasd.astype(float)), cno=c0((hasd & north(dg)).astype(float)), dg=dg)
    return Wd
def window(w, a, b):
    """Sums over the reports with a time after a and up to and including b: (count, plain sum, anomaly sum, with a direction, northerly)."""
    i = np.searchsorted(w['t'], a, 'right'); j = np.searchsorted(w['t'], b, 'right'); return w['cn'][j] - w['cn'][i], w['csp'][j] - w['csp'][i], w['can'][j] - w['can'][i], w['cd'][j] - w['cd'][i], w['cno'][j] - w['cno'][i], i, j
def about(R, Wd, kept, need=8, need_at=3):
    """For each event: BEFORE (the six hours up to the bottom), AFTER (the six hours after the sign), AT (the two hours up to the sign): mean plain speed and mean anomaly;
    the northerly shares before and after; the highest plain speed in the 12 hours after the sign and in the 12 hours up to the bottom; the anomaly hour by hour from 12
    hours before the sign to 12 after. ok: BEFORE and AFTER each rest on `need` reports or more."""
    n = len(R['s']); O = {k: np.full(n, np.nan) for k in ('b_sp', 'a_sp', 'at_sp', 'b_an', 'a_an', 'at_an', 'nb', 'na', 'xb', 'xa')}; O['curve'] = np.full((n, 24), np.nan); O['curve_sp'] = np.full((n, 24), np.nan); O['ok'] = np.zeros(n, dtype=bool)
    for si, st in enumerate(kept):
        m = np.flatnonzero(R['s'] == si)
        if not len(m): continue
        w = Wd[st]; tb = R['tb'][m]; ts = R['ts'][m]
        cb, sb, ab, db, nb, ib0, ib1 = window(w, tb - 360, tb); ca, sa, aa, da, na, ia0, ia1 = window(w, ts, ts + 360); ct, s_t, a_t, _, _, _, _ = window(w, ts - 120, ts)
        with np.errstate(divide='ignore', invalid='ignore'):
            O['b_sp'][m] = np.where(cb >= need, sb / cb, np.nan); O['b_an'][m] = np.where(cb >= need, ab / cb, np.nan); O['a_sp'][m] = np.where(ca >= need, sa / ca, np.nan); O['a_an'][m] = np.where(ca >= need, aa / ca, np.nan)
            O['at_sp'][m] = np.where(ct >= need_at, s_t / ct, np.nan); O['at_an'][m] = np.where(ct >= need_at, a_t / ct, np.nan); O['nb'][m] = np.where(db >= 1, nb / db, np.nan); O['na'][m] = np.where(da >= 1, na / da, np.nan)
            for k in range(24):                                           # column 0 is the hour 12 before the sign ... column 11 the hour up to the sign; column 12 the first hour after ... column 23 the twelfth
                a = ts + 60 * (k - 12); c, s_, an_, _, _, _, _ = window(w, a, a + 60); O['curve'][m, k] = np.where(c >= 1, an_ / c, np.nan); O['curve_sp'][m, k] = np.where(c >= 1, s_ / c, np.nan)
        O['ok'][m] = (cb >= need) & (ca >= need)
        _, _, _, _, _, jb0, jb1 = window(w, tb - 720, tb); _, _, _, _, _, ja0, ja1 = window(w, ts, ts + 720)
        O['xb'][m] = [w['sp'][i:j].max() if j > i else np.nan for i, j in zip(jb0, jb1)]; O['xa'][m] = [w['sp'][i:j].max() if j > i else np.nan for i, j in zip(ja0, ja1)]
    return O

# ---------- figures with ranges ----------
def weights_months(nboot=None): rng = np.random.default_rng(SEED_M); return rng.multinomial(NY * 12, np.full(NY * 12, 1.0 / (NY * 12)), size=nboot or NBOOT).astype(float)
def weights_years(nboot=None): rng = np.random.default_rng(SEED_Y); return rng.multinomial(NY, np.full(NY, 1.0 / NY), size=nboot or NBOOT).astype(float)
def mean_of(v, cell, mask, Wm, Wy, w=None):
    """The mean of v over the events of the mask (those with a value), each weighted by w (1 if None), with its range by redrawing months and years; the redrawn values too."""
    k = mask & np.isfinite(v); ww = np.ones(int(k.sum())) if w is None else w[k]; S = np.bincount(cell[k], weights=v[k] * ww, minlength=312); N = np.bincount(cell[k], weights=ww, minlength=312)
    o = dict(v=float(S.sum() / N.sum()) if N.sum() > 0 else float('nan'), n=int(k.sum()))
    with np.errstate(divide='ignore', invalid='ignore'): o['reps'] = dict(months=(Wm @ S) / (Wm @ N), years=(Wy @ S.reshape(NY, 12).sum(axis=1)) / (Wy @ N.reshape(NY, 12).sum(axis=1)))
    o['range'] = rng_of(o['reps']); return o
def rng_of(reps): return (float(min(np.nanpercentile(reps['months'], 2.5), np.nanpercentile(reps['years'], 2.5))), float(max(np.nanpercentile(reps['months'], 97.5), np.nanpercentile(reps['years'], 97.5))))
def less(A, Bf):
    """The difference of two means reckoned in the same redrawings."""
    reps = {k: A['reps'][k] - Bf['reps'][k] for k in ('months', 'years')}; return dict(v=A['v'] - Bf['v'], n=A['n'], n2=Bf['n'], reps=reps, range=rng_of(reps))
def fm(F, d=2, unit=''): return f"{F['v']:+.{d}f}{unit} (range {F['range'][0]:+.{d}f} to {F['range'][1]:+.{d}f}; events {F['n']}" + (f" and {F['n2']}" if 'n2' in F else '') + ')'
hold = lambda F: F['range'][0] <= 0 <= F['range'][1]; up = lambda F: F['v'] > 0 and F['range'][0] > 0; down = lambda F: F['v'] < 0 and F['range'][1] < 0
def clean(F): return {k: v for k, v in F.items() if k != 'reps'}
def figures(R, O, Wm, Wy, w=None, plain=False):
    pc = pclass(R); ok = O['ok']; low = ok & (pc <= 1); ch = (O['a_sp'] - O['b_sp']) if plain else (O['a_an'] - O['b_an']); F = {}
    F['M_low'] = mean_of(ch, R['cell'], low, Wm, Wy, w); F['M_verylow'] = mean_of(ch, R['cell'], ok & (pc == 0), Wm, Wy, w); F['M_mid'] = mean_of(ch, R['cell'], ok & (pc == 2), Wm, Wy, w); F['M_high'] = mean_of(ch, R['cell'], ok & (pc == 3), Wm, Wy, w)
    F['M_notlow'] = mean_of(ch, R['cell'], ok & (pc >= 2), Wm, Wy, w); F['K'] = less(F['M_low'], F['M_notlow'])
    F['N_after'] = mean_of(O['na'], R['cell'], low & np.isfinite(O['nb']), Wm, Wy, w); F['N_before'] = mean_of(O['nb'], R['cell'], low & np.isfinite(O['na']), Wm, Wy, w); F['N'] = less(F['N_after'], F['N_before'])
    F['X'] = mean_of(O['xa'] - O['xb'], R['cell'], low, Wm, Wy, w)
    return F

# ---------- made-up worlds: the real wind beside the turns of another year's barometer ----------
SHIFTS = tuple((k, off) for k in list(range(-10, 0)) + list(range(1, 11)) for off in (-7, 0, 7))
DATA_W = SEL_W = BOT_W = CL_W = WD_W = WM_W = WY_W = None
def events_from(bots, data, used, kept, shift=0, low_days=2, minfall=5):
    """As events(), from bottoms already found (they do not depend on the shift)."""
    R = {k: [] for k in ('s', 'tb', 'ts', 'pb', 'fall', 'fallhours', 'year', 'month', 'cell')}
    for i, st in enumerate(kept):
        tp, pp, b, lowest = bots[st]
        if not len(b): continue
        ib, isg, pb, top, itop = b.T; tsg = tp[isg] - shift; day = np.clip(tsg // 1440, 0, NDAYS - 1); y = YEAR_OF[day]; m = MONTH_OF[day]
        sel = lowest[low_days] & (top - pb >= minfall) & (tsg >= 0) & (tsg < NDAYS * 1440) & used[st][y]
        for k, v in (('s', np.full(int(sel.sum()), i)), ('tb', tp[ib][sel] - shift), ('ts', tsg[sel]), ('pb', pb[sel]), ('fall', (top - pb)[sel]), ('fallhours', ((tp[ib] - tp[itop]) / 60.0)[sel]), ('year', y[sel]), ('month', m[sel]), ('cell', (y * 12 + m)[sel])): R[k].append(v)
    return {k: np.concatenate(v) for k, v in R.items()}
def find_bottoms(data, kept, **kw):
    bots = {}
    for st in kept:
        tp, pp = G.series(data[st]); b = bottoms(tp, pp, **kw); b = b[b[:, 3] >= 0]
        bots[st] = (tp, pp, b, {days: np.array([pp[np.searchsorted(tp, tp[k] - days * 1440, 'left'):k + 1].min() >= pp[k] for k in b[:, 0]], dtype=bool) for days in (1, 2)})
    return bots
def one_world(job):
    k, off = job; C, used, kept = SEL_W; R = events_from(BOT_W, DATA_W, used, kept, shift=(365 * k + off) * DAY); O = about(R, WD_W, kept); pc = pclass(R); o = dict(k=k, off=off, n=int(O['ok'].sum()), low=int((O['ok'] & (pc <= 1)).sum()))
    o['W0'] = {n_: clean(F) for n_, F in figures(R, O, WM_W, WY_W).items()}; o['plain'] = {n_: clean(F) for n_, F in figures(R, O, WM_W, WY_W, plain=True).items() if n_ in ('M_low', 'M_notlow', 'K')}
    for lab, add in (('W1', 3.0), ('half', 0.5)):
        ch = O['a_an'] - O['b_an'] + np.where(pc <= 1, add, 0.0); F1 = mean_of(ch, R['cell'], O['ok'] & (pc <= 1), WM_W, WY_W); F2 = mean_of(O['a_an'] - O['b_an'], R['cell'], O['ok'] & (pc >= 2), WM_W, WY_W); o[lab] = dict(M_low=clean(F1), K=clean(less(F1, F2)))
    return o
def worlds(out, procs=4, nboot=400):
    global DATA_W, SEL_W, BOT_W, CL_W, WD_W, WM_W, WY_W
    import multiprocessing as mp
    out('Made-up worlds: the real wind beside the turns of the barometer of ANOTHER year (the same airfield, 365 k days later or earlier, k from 1 to 10, each with a week added or taken away: sixty). The unshifted pairing is not reckoned here.')
    okc = True
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}"); okc &= ok
    DATA_W = G.load_cache(out); SEL_W = E.select(DATA_W); C, used, kept = SEL_W; BOT_W = find_bottoms(DATA_W, kept); CL_W = climate(DATA_W, used, kept); WD_W = winds(DATA_W, kept, CL_W); WM_W = weights_months(nboot); WY_W = weights_years(nboot)
    assert all((365 * k + off) != 0 for k, off in SHIFTS)
    with mp.get_context('fork').Pool(procs) as pool: res = pool.map(one_world, SHIFTS, chunksize=1)
    out('\n(1) The sixty worlds: the shift; events with both windows; of them very low or low; M_low with nothing planted')
    for o in res: out(f"   {o['k']:+3d} years {o['off']:+2d} days: {o['n']:6d} {o['low']:5d}; M_low {fm(o['W0']['M_low'])}")
    out('\n(2) The pass marks of the sheet')
    n = len(res); allok = okc; J = dict(worlds=res, marks={})
    def verdict(name, ok, what):
        nonlocal allok
        allok &= bool(ok); J['marks'][name] = bool(ok); out(f"   {name}: {'PASSES' if ok else 'FAILS'}: {what}")
    verdict('the small checks', okc, 'all pass' if okc else 'one fails')
    for nm, lim in (('M_low', 0.15), ('M_verylow', 0.15), ('M_notlow', 0.15), ('K', 0.15), ('N', 0.01), ('X', 0.3)):
        Fs = [o['W0'][nm] for o in res]; vals = np.array([F['v'] for F in Fs]); h = sum(map(hold, Fs)); se = vals.std() / np.sqrt(n)
        verdict(f'W0 {nm}', h >= 52 and abs(vals.mean()) <= lim, f"the range holds nought in {h} of {n} (mark: 52); the mean of the values {vals.mean():+.3f} (mark: within {lim}); their spread {vals.std():.3f}; the mean over its standard error across the worlds {vals.mean() / se:+.1f}")
    for nm in ('M_low', 'M_notlow', 'K'): vals = np.array([o['plain'][nm]['v'] for o in res]); out(f"   (printed, no mark) {nm} on plain speeds, the daily round left in: mean {vals.mean():+.3f}, spread {vals.std():.3f}")
    d = np.array([o['W1']['M_low']['v'] - o['W0']['M_low']['v'] for o in res]); dk = np.array([o['W1']['K']['v'] - o['W0']['K']['v'] for o in res]); cl = sum(up(o['W1']['M_low']) for o in res)
    verdict('W1', abs(d - 3.0).max() <= 0.01 and abs(dk - 3.0).max() <= 0.01 and cl >= 54, f"with three knots planted less without, world by world: M_low from {d.min():.3f} to {d.max():.3f}, K from {dk.min():.3f} to {dk.max():.3f} (mark: 3.0 to within a hundredth); M_low clear above nought in {cl} of {n} (mark: 54)")
    out(f"   (printed, no mark) with HALF A KNOT planted, M_low is clear above nought in {sum(up(o['half']['M_low']) for o in res)} of {n} worlds")
    out(f"\nALL MARKS {'PASS' if allok else 'DO NOT PASS'}"); J['all_pass'] = bool(allok); return J

def self_checks():
    res = []
    def chk(name, ok): res.append((name, bool(ok)))
    half = lambda vals: (np.arange(len(vals)) * 30, np.array(vals))
    tp, pp = half([1000, 1002, 1004, 1002, 1000, 998, 998, 999, 1000, 1001]); b = bottoms(tp, pp)
    chk('a plain bottom after a known top: the latest of two equal lowest reports, the sign at the first report 2 above', [tuple(r) for r in b] == [(6, 8, 998, 1004, 2)])
    tp, pp = half([1004, 1002, 1000, 998, 999, 1000, 1001]); b = bottoms(tp, pp); chk('a fall from the beginning of the record has no known top', [tuple(r) for r in b] == [(3, 5, 998, -1, -1)])
    tp, pp = half([1000, 1002, 1004, 1002, 1000, 1001, 1000, 999, 1001, 1002]); b = bottoms(tp, pp); chk('a rise of one inside the fall is passed over', [tuple(r) for r in b] == [(7, 8, 999, 1004, 2)])
    tp, pp = half([1000, 1002, 1004, 1002, 1010, 1002, 1000, 998, 1000]); b = bottoms(tp, pp); chk('a break ends the following: no bottom with a known top after it', all(r[3] == -1 for r in b))
    tp = np.array([0, 30, 60, 90, 400, 430, 460, 490]); pp = np.array([1000, 1002, 1004, 1002, 1000, 998, 1000, 1001]); b = bottoms(tp, pp); chk('a gap of more than three hours ends the following', all(r[3] == -1 for r in b))
    tp, pp = half([1000, 1002, 1004, 1002, 1000, 1002, 1004, 1002, 1000, 998, 1000]); b = bottoms(tp, pp); chk('two bottoms in turn, each with its own top', [tuple(r) for r in b] == [(4, 5, 1000, 1004, 2), (9, 10, 998, 1004, 6)])
    return res

def count(out):
    out('Count mode: the bottoms of the barometer (its turns from falling to rising) at the kept airfields. Nothing here says anything of the wind.')
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}")
    data = G.load_cache(out); C, used, kept = E.select(data)
    out(f"\n(1) Airfields kept and years used as in the study of rain from the east ({len(kept)}): " + ', '.join(NAME[s] for s in kept))
    nb = 0
    for i, st in enumerate(kept): tp, pp = G.series(data[st]); b = bottoms(tp, pp); nb += len(b); out(f"   {NAME[st]:14s} bottoms of every kind {len(b)}; with a known top {int((b[:, 3] >= 0).sum())}; used years {int(used[st].sum())}")
    for minfall, days in ((5, 2), (5, 1), (3, 2), (8, 2)):
        R = events(data, used, kept, low_days=days, minfall=minfall); pc = pclass(R); n = len(R['s'])
        out(f"\n(2) EVENTS: a bottom after a fall of {minfall} hPa or more from a known top, the lowest pressure of the {days} days up to it: {n}")
        out('   by how low the bottom stood: ' + '; '.join(f"{lab} ({'to ' + str(b) if a == 0 else (str(a) + ' or more' if b > 9000 else str(a) + ' to ' + str(b))} hPa) {int((pc == k).sum())}" for k, (lab, a, b) in enumerate(CLASSES)))
        if (minfall, days) != (5, 2): continue
        out('   by airfield (very low, low, middling, high): ' + '; '.join(f"{NAME[st]} " + ', '.join(str(int(((R['s'] == i) & (pc == k)).sum())) for k in range(4)) for i, st in enumerate(kept)))
        out('   by month of the year (very low, low, middling, high): ' + '; '.join(f"{mo + 1}: " + ', '.join(str(int(((R['month'] == mo) & (pc == k)).sum())) for k in range(4)) for mo in range(12)))
        out('   by year, all classes: ' + ' '.join(str(int((R['year'] == y).sum())) for y in range(NY)))
        for k, (lab, a, b) in enumerate(CLASSES):
            m = pc == k; lag = (R['ts'][m] - R['tb'][m]) / 60.0
            out(f"   {lab}: the fall, hPa: median {np.median(R['fall'][m]):.0f}, a quarter under {np.percentile(R['fall'][m], 25):.0f}, a quarter over {np.percentile(R['fall'][m], 75):.0f}; hours from the top to the bottom: median {np.median(R['fallhours'][m]):.0f}; "
                f"hours from the bottom to the sign of the rise: median {np.median(lag):.1f}, nine in ten under {np.percentile(lag, 90):.1f}")
        days_ = R['ts'] // 1440; out(f"   the events fall on {len(np.unique(days_))} different days; days with events at 6 airfields or more: {int((np.bincount(np.unique(np.stack([days_, R['s']]), axis=1)[0] - days_.min()) >= 6).sum())}")
        hr = (R['ts'] % 1440) // 180; out('   the sign of the rise by 3-hour block of the day (00 to 02 h and so on), very low and low together; then middling and high: ' + ' '.join(str(int(((hr == h) & (pc <= 1)).sum())) for h in range(8)) + ' | ' + ' '.join(str(int(((hr == h) & (pc >= 2)).sum())) for h in range(8)))

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    os.makedirs(B + 'out', exist_ok=True); lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    if mode == 'count':
        count(out); open(B + 'out/count.out', 'w').write('\n'.join(lines_) + '\n')
    elif mode == 'worlds':
        J = worlds(out); open(B + 'out/worlds.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/worlds.json', 'w'), indent=1, default=float)
    else: print('blow.py count | worlds | rehearse K | real'); sys.exit(2)
