# glass.py: "Long foretold, long last; short notice, soon past" (FitzRoy's barometer rhyme), counted on the half-hourly reports of English airfields.
#   glass.py count          -> out/count.out     what the reports hold of pressure; the glass at the onsets of rain; the classes. NOTHING of how long rain lasted AFTER an onset
#                                                 is reckoned or printed in this mode. It also saves the reports as read (cache/data.npz) for the other modes.
#   glass.py worlds         -> out/worlds.out    made-up worlds: the real rain beside the glass of ANOTHER year (sixty shifts), with and without a planted effect; and the leaks
#                                                 (how much of a planted depth passes for length, and of a planted length for depth), reckoned on the real glass with no rain at all.
#   glass.py rehearse K     -> out/rehearse.out  everything the real mode prints, on the glass of K years later (K not 0): a dress rehearsal.
#   glass.py real           -> out/real.out      the real pairing. It refuses to run until ~/glass/SEALED-AT exists.
# The reading of time, usable, wet and wind is east.py's, by its own functions; the pressure is the one thing read here anew. This is the program as mended after three
# readers and the checker read the first draft of the plan (the first program is kept as src/first-glass.py). The pressures are used as reported; false figures are
# dealt with by BREAKS (see breaks_of), not by smoothing, so that nothing after an onset enters the reading of the glass at it.
# The strata were changed twice after tries of the made-up worlds (the dry time before the onset, then the 3-hour block of the day): the sheet tells why; the outputs of
# the first two tries are out/worlds-try1.out and out/worlds-try2.out, and the trial of strata is scratch/try_lean.py.
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread, before numpy is imported
import sys, re, csv, glob, json, datetime
import numpy as np
H = os.path.expanduser; B = H('~/glass/'); sys.path.insert(0, H('~/veer/src')); sys.path.insert(0, H('~/east/src'))
import east as E
import veer as V          # its diff(): a difference within strata, with ranges by redrawing the 312 months of the record and the 26 years
S7 = E.S7; STATIONS = E.STATIONS; NAME = E.NAME; Y0, NY, D0, NDAYS = E.Y0, E.NY, E.D0, E.NDAYS; YEAR_OF, MONTH_OF = E.YEAR_OF, E.MONTH_OF
SEED_M, SEED_Y = 20261218, 20261219; NBOOT = 2000

# ---------- the pressure ----------
QG = re.compile(r'^Q(\d{4})=?$'); STOP = ('RMK', 'BECMG', 'TEMPO', 'NOSIG')
def glass_of(metar):
    """The pressure of a report: its first group Qdddd (whole hectopascals, as the reports give it), if between 900 and 1070; otherwise -1.
    Groups after RMK or after a trend (BECMG, TEMPO, NOSIG) are not looked at."""
    for x in metar.split():
        if x.rstrip('=') in STOP: break
        m = QG.match(x)
        if m: v = int(m.group(1)); return v if 900 <= v <= 1070 else -1
    return -1

def read_real(out):
    """As east.read_real (the same rules for time, usable, wet and wind, by the same functions), with one thing more: p, the pressure in whole hectopascals (-1: none).
    A report that is not usable has no pressure either. Of two rows with one time, the pressure is that of the first that has one."""
    data = {}; seen = [(datetime.date(2015, 3, 10) - D0).days, (datetime.date(2015, 3, 11) - D0).days]
    for st in STATIONS:
        rec = {}; nbad = nall = 0
        for f in sorted(glob.glob(H('~/seven/data/raw/') + f'{st}-*.csv')):
            with open(f, newline='', encoding='utf-8', errors='replace') as fh:
                r = csv.reader(fh); head = next(r); assert head[:4] == ['station', 'valid', 'wxcodes', 'metar'], head
                for row in r:
                    if len(row) < 4: continue
                    d = datetime.datetime.strptime(row[1], '%Y-%m-%d %H:%M'); day = (d.date() - D0).days
                    if not -1 <= day <= NDAYS: continue
                    tc = day * 1440 + d.hour * 60 + d.minute; wx, metar = row[2], row[3]; nall += 1
                    usable, deg, spd = E.parse(metar); m = S7.ZG.search(metar); t = None
                    for off in (60, 0):                                   # the civil label is an hour ahead of universal time in summer time
                        cand = tc - off; summer = any(a <= cand < b for a, b in S7.BST)
                        if summer != (off == 60): continue
                        u = S7.D0_DT + datetime.timedelta(minutes=cand)
                        if m and (int(m.group(1)), int(m.group(2)), int(m.group(3))) == (u.day, u.hour, u.minute): t = cand; break
                        if t is None: t = cand
                    if t is None: t = tc
                    if usable:
                        u = S7.D0_DT + datetime.timedelta(minutes=t)
                        if not m or (int(m.group(1)), int(m.group(2)), int(m.group(3))) != (u.day, u.hour, u.minute): usable = False; nbad += 1
                    if usable and st == 'EGLL' and day in seen: usable = False          # Heathrow's 10 and 11 March 2015 (civil days), as in east.py
                    v = (int(E.wet_of(wx)), int(E.wet_of(wx, ('RA', 'DZ'))), int(E.wet_of(wx, ('RA',))), deg, spd, glass_of(metar)) if usable else (-1, -1, -1, E.NOGROUP, -1, -1)
                    if t in rec:                                          # one report: wet if either is; the wind of the first that has one; the pressure of the first that has one
                        o = rec[t]
                        rec[t] = v if o[0] < 0 else (o if v[0] < 0 else (max(o[0], v[0]), max(o[1], v[1]), max(o[2], v[2])) + ((o[3], o[4]) if o[3] != E.NOGROUP else (v[3], v[4])) + ((o[5],) if o[5] >= 0 else (v[5],)))
                    else: rec[t] = v
        assert nbad <= nall / 1000, (st, nbad, nall)
        ts = np.array(sorted(rec)); v = np.array([rec[t] for t in ts]); data[st] = dict(t=ts, wet=v[:, 0], rd=v[:, 1], ra=v[:, 2], deg=v[:, 3], spd=v[:, 4], p=v[:, 5]); us = v[:, 0] >= 0
        out(f"   {st}: reports {len(ts)}; usable {int(us.sum())}; of the usable, with a pressure {int((v[:, 5] >= 0).sum())} ({100 * (v[:, 5] >= 0).sum() / max(us.sum(), 1):.2f} in 100); wet {int((v[:, 0] == 1).sum())}")
    return data

def raw_mark():
    fs = sorted(glob.glob(H('~/seven/data/raw/') + '*.csv')); return f"{len(fs)} files, {sum(os.path.getsize(f) for f in fs)} bytes"
def save_cache(data):
    os.makedirs(B + 'cache', exist_ok=True); np.savez_compressed(B + 'cache/data.npz', mark=np.array(raw_mark()), **{f'{st}__{k}': v for st, d in data.items() for k, v in d.items()})
def load_cache(out):
    z = np.load(B + 'cache/data.npz'); assert str(z['mark']) == raw_mark(), 'the cache is not of these raw files: run the count mode again'
    out(f"   (the reports as read by the count mode, from the cache: {str(z['mark'])})"); return {st: {k: z[f'{st}__{k}'] for k in ('t', 'wet', 'rd', 'ra', 'deg', 'spd', 'p')} for st in STATIONS}

# ---------- the glass ----------
FALL, RISE, STEADY, UNKNOWN = 0, 1, 2, 3; SN = ['falling', 'rising', 'steady', 'not known']
def series(d):
    """The reports of a station that have a pressure, in order: their times and pressures, as reported."""
    ok = d['p'] >= 0; return d['t'][ok], d['p'][ok].astype(np.int64)
def breaks_of(tp, pp, brk=5, close=60):
    """BREAKS: the places where two successive pressures not more than `close` minutes apart differ by `brk` hPa or more. Real pressure hardly ever does that (a few storms);
    false figures do. A search that would step across a break ends NOT KNOWN, like a gap. Returns a mark for each report: 1 if a break lies between it and the one before."""
    b = np.zeros(len(tp), dtype=bool)
    if len(tp) > 1: b[1:] = (np.diff(tp) <= close) & (np.abs(np.diff(pp)) >= brk)
    return b
def notice_of(tp, pp, t0, rev=2, window=72 * 60, maxgap=180, near=60, live_span=720, bk=None):
    """The glass at the time t0, read backwards over the readings (tp, pp) from the PRESENT one: the last reading at or within `near` minutes before t0.
    Each step back is tried in this order: (1) if there is no earlier reading, or the next earlier one is more than `maxgap` minutes before the one in hand, or a BREAK
    lies between the two (bk, from breaks_of), the glass is NOT KNOWN (even if that earlier reading lies beyond the window); (2) if the next earlier reading is more than
    `window` minutes before t0, the search stops there. The readings are the pressures as reported; nothing after t0 is looked at.
    STATE: going back, the first reading that differs from the present one by `rev` or more decides: higher then -> FALLING now; lower then -> RISING now; the window
    reached first -> STEADY.
    FALLING: going on backwards, the highest reading met is the TOP; the search ends at the first reading that stands `rev` or more below the highest met so far, or at the
    window (then `open` is 1). The fall began at the LATEST reading that stood at the top. top_age = t0 less that time; depth = the top less the present reading.
    The SIGN: the earliest reading after the top that stood `rev` or more below it; since = t0 less its time (0 if it is the present reading).
    LIVE: the highest reading in the `live_span` minutes up to t0 (after t0 - live_span, up to and including the present reading) stands `rev` or more above the present one.
    RISING: all of it mirrored (the lowest for the highest).
    Returns (state, top_age, depth, open, since, live); for STEADY and NOT KNOWN (state, -1, 0, 0, -1, 0)."""
    i = int(np.searchsorted(tp, t0, 'right')) - 1
    if i < 0 or t0 - tp[i] > near: return UNKNOWN, -1, 0, 0, -1, 0
    if bk is None: bk = breaks_of(tp, pp)
    p0 = int(pp[i]); j = i; state = None
    while state is None:
        if j == 0 or tp[j] - tp[j - 1] > maxgap or bk[j]: return UNKNOWN, -1, 0, 0, -1, 0
        j -= 1
        if t0 - tp[j] > window: return STEADY, -1, 0, 0, -1, 0
        if pp[j] >= p0 + rev: state = FALL
        elif pp[j] <= p0 - rev: state = RISE
    sg = 1 if state == FALL else -1; top = sg * int(pp[j]); jtop = j; opened = 0
    while True:
        if j == 0 or tp[j] - tp[j - 1] > maxgap or bk[j]: return UNKNOWN, -1, 0, 0, -1, 0
        j -= 1
        if t0 - tp[j] > window: opened = 1; break
        v = sg * int(pp[j])
        if v > top: top, jtop = v, j
        elif v <= top - rev: break
    k = jtop + 1
    while sg * int(pp[k]) > top - rev: k += 1                              # the present reading stands rev or more from the top, so this ends at i at the latest
    lo = int(np.searchsorted(tp, t0 - live_span, 'right')); live = int((sg * pp[lo:i + 1]).max() - sg * p0 >= rev)
    return state, int(t0 - tp[jtop]), int(top - sg * p0), opened, int(t0 - tp[k]), live

# ---------- rows: one a case ----------
def last_wet_hour(w):
    """w: [cases, 24] wet hours. BOUT: the number of the last wet hour before the first run of three dry hours among hours 1 to 24; if there is no such run, the number of
    the last wet hour among them (0 if none of the 24 is wet, or if hours 1 to 3 are dry)."""
    o = np.zeros(w.shape[0], dtype=np.int64)
    for i in range(w.shape[0]):
        last = dry = 0
        for k in range(24):
            if w[i, k]: last = k + 1; dry = 0
            else:
                dry += 1
                if dry == 3: break
        o[i] = last
    return o
def rows(data, C, used, kept, shift=0, outcomes=True, **kw):
    """One row a case of the used years of the kept stations: where and when; the glass, read at the onset's time + shift minutes; FIRST (no usable wet report in the
    `since` minutes before the onset, the sign's own minute included); DRY, the minutes from the last usable wet report before the onset to the onset; the outcomes w24
    and bout (left out, as NaN, if outcomes is False)."""
    R = {k: [] for k in ('s', 'cell', 'year', 'month', 'dayq', 't', 'state', 'top', 'depth', 'open', 'since', 'live', 'first', 'dry', 'q', 'w24', 'bout')}
    for i, st in enumerate(kept):
        c = C[st]; d = data[st]; sel = np.flatnonzero(used[st][c['year']]); tp, pp = series(d); bk = breaks_of(tp, pp); t0 = c['t'][sel]
        res = np.array([notice_of(tp, pp, int(t) + shift, bk=bk, **kw) for t in t0]).reshape(-1, 6); us = d['wet'] >= 0; tu = d['t'][us]; cw = np.concatenate([[0], np.cumsum(d['wet'][us] == 1)])
        since = res[:, 4]; first = (cw[np.searchsorted(tu, t0, 'left')] - cw[np.searchsorted(tu, t0 - np.maximum(since, 0), 'left')]) == 0; w = c['wet'][sel][:, :24]
        tw = d['t'][d['wet'] == 1]; kw_ = np.searchsorted(tw, t0, 'left') - 1; dry = np.where(kw_ >= 0, t0 - tw[np.maximum(kw_, 0)], 10 ** 7)          # minutes since the last usable wet report before the onset
        for k, v in (('s', np.full(len(sel), i)), ('cell', c['year'][sel] * 12 + c['month'][sel]), ('year', c['year'][sel]), ('month', c['month'][sel]), ('dayq', (t0 % 1440) // 360), ('t', t0), ('state', res[:, 0]), ('top', res[:, 1]),
                     ('depth', res[:, 2]), ('open', res[:, 3]), ('since', since), ('live', res[:, 5]), ('first', first.astype(np.int64)), ('dry', dry), ('q', c['q'][sel]),
                     ('w24', w.sum(axis=1).astype(float) if outcomes else np.full(len(sel), np.nan)), ('bout', last_wet_hour(w).astype(float) if outcomes else np.full(len(sel), np.nan))): R[k].append(v)
    R = {k: np.concatenate(v) for k, v in R.items()}; R['half'] = ((R['month'] >= 3) & (R['month'] <= 8)).astype(np.int64); return R

# ---------- classes and figures ----------
EDGES = (6 * 60, 24 * 60); FINE = (0, 180, 360, 720, 1440, 2160, 2880, 10 ** 9); FINE_LAB = ['under 3 hours', '3 to under 6', '6 to under 12', '12 to under 24', '24 to under 36', '36 to under 48', '48 hours or more']
DRY_EDGES = np.array([360, 720, 1080, 1440, 2160, 2880, 4320, 7200]); DRY_LAB = ['6 to under 12 hours', '12 to under 18', '18 to under 24', '24 to under 36', '36 to under 48', '48 to under 72', '72 to under 120', '120 hours or more']
def dry_class(R): return np.clip(np.searchsorted(DRY_EDGES, R['dry'], 'right') - 1, 0, 7)
DEPTHS = ((2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 9), (10, 11), (12, 14), (15, 19), (20, 999)); DEPTH_LAB = ['2', '3', '4', '5', '6', '7', '8 or 9', '10 or 11', '12 to 14', '15 to 19', '20 or more']
def classes(R, which='since', edges=EDGES, first=True):
    """SHORT, MIDDLE, LONG: falling, LIVE and (unless first is False) FIRST, by the notice in minutes. NOT FALLING: rising or steady. STALE: falling, not live. LATER: falling,
    live, not first. Cases whose glass is not known are in none."""
    f = R['state'] == FALL; g = f & (R['live'] == 1) & ((R['first'] == 1) if first else True); x = R[which]
    return dict(S=g & (x < edges[0]), M=g & (x >= edges[0]) & (x < edges[1]), L=g & (x >= edges[1]), N=(R['state'] == RISE) | (R['state'] == STEADY), STALE=f & (R['live'] == 0), LATER=f & (R['live'] == 1) & (R['first'] == 0), G=g)
def depth_class(R): d = R['depth']; o = np.full(len(d), -1); [o.__setitem__((d >= a) & (d <= b), i) for i, (a, b) in enumerate(DEPTHS)]; return o
def fine_class(R, which='since'): x = R[which]; o = np.full(len(x), -1); [o.__setitem__((x >= a) & (x < b), i) for i, (a, b) in enumerate(zip(FINE[:-1], FINE[1:]))]; return o
def weights_months(nboot=None): rng = np.random.default_rng(SEED_M); return rng.multinomial(NY * 12, np.full(NY * 12, 1.0 / (NY * 12)), size=nboot or NBOOT).astype(float)
def weights_years(nboot=None): rng = np.random.default_rng(SEED_Y); return rng.multinomial(NY, np.full(NY, 1.0 / NY), size=nboot or NBOOT).astype(float)
ALL = ('D_LS', 'D_MS', 'D_LM', 'D_FN', 'E_LS', 'E_LM', 'E_deep', 'D_wind')
def strata_of(R, name, which='since'):
    """The strata of each figure. Every one holds the DRY TIME before the onset (eight classes), so that a long and a short notice are compared among rains that began after
    equally long dry spells; and the D figures hold the 3-HOUR BLOCK of the day of the onset (00 to 02 h, 03 to 05, ..., universal time), because short notices bunch at the
    two daily ebbs of the pressure. D figures: month of the year (twelve), dry time and 3-hour block, the airfields together. E_LS, E_LM: the depth of the fall (eleven
    classes), half-year and dry time, the airfields together. E_deep: the notice (seven classes), half-year and dry time, the airfields together. D_wind: quarter of the
    wind at the onset, half-year, dry time and 3-hour block, the airfields together. D_field (one airfield): half-year, dry time and quarter of the day.
    Printed only: D_air (the D strata with the airfield added), D_nodry (airfield and month of the year only), D_nohour (airfield, month of the year and dry time)."""
    dc = dry_class(R); h3 = (R['t'] % 1440) // 180
    if name in ('D_LS', 'D_MS', 'D_LM', 'D_FN'): return (R['month'] * 8 + dc) * 8 + h3
    if name in ('E_LS', 'E_LM'): return (depth_class(R) * 2 + R['half']) * 8 + dc
    if name == 'E_deep': return (fine_class(R, which) * 2 + R['half']) * 8 + dc
    if name == 'D_wind': return ((R['q'] * 2 + R['half']) * 8 + dc) * 8 + h3
    if name == 'D_field': return (R['half'] * 8 + dc) * 4 + R['dayq']
    if name == 'D_air': return ((R['s'] * 12 + R['month']) * 8 + dc) * 8 + h3
    if name == 'D_nodry': return R['s'] * 12 + R['month']
    if name == 'D_nohour': return (R['s'] * 12 + R['month']) * 8 + dc
    raise KeyError(name)
def pair_of(R, name, which='since', first=True, only=None):
    c = classes(R, which, first=first); ok = np.ones(len(R['s']), dtype=bool) if only is None else only
    if name in ('D_LS', 'E_LS', 'D_air', 'D_nodry', 'D_nohour', 'D_field'): a, b = c['L'], c['S']
    elif name == 'D_MS': a, b = c['M'], c['S']
    elif name in ('D_LM', 'E_LM'): a, b = c['L'], c['M']
    elif name == 'D_FN': a, b = c['G'], c['N']
    elif name == 'E_deep': a, b = c['G'] & (R['depth'] >= 12), c['G'] & (R['depth'] <= 5)
    elif name == 'D_wind': a, b = c['L'] & (R['q'] > 0), c['S'] & (R['q'] > 0)
    else: raise KeyError(name)
    return a & ok, b & ok
def figure(R, name, val, Wm, Wy, which='since', first=True, only=None):
    a, b = pair_of(R, name, which, first, only); return V.diff(R, strata_of(R, name, which), a, b, val, Wm, Wy)
def figures(R, Wm, Wy, names=ALL, val='w24', **kw): return {n: figure(R, n, R[val], Wm, Wy, **kw) for n in names}
def fm(F, d=2): return f"{F['v']:+.{d}f} (range {F['range'][0]:+.{d}f} to {F['range'][1]:+.{d}f}; means {F['e']:.{d}f} and {F['r']:.{d}f}; cases {F['n1']} and {F['n2']}; strata with weight {F['strata']})"
hold = lambda F: F['range'][0] <= 0 <= F['range'][1]; up = lambda F: F['v'] > 0 and F['range'][0] > 0; down = lambda F: F['v'] < 0 and F['range'][1] < 0
def weight_by(R, name, key, nkeys, which='since'):
    """The share of a figure's weight (n1 n2 / (n1 + n2), summed over its strata) that lies in each class of `key`, and the share of each of its two classes' cases that
    lie in strata with weight."""
    a, b = pair_of(R, name, which); st = strata_of(R, name, which); u, inv = np.unique(st[a | b], return_inverse=True); ia = inv[a[a | b]]; ib = inv[b[a | b]]
    na = np.bincount(ia, minlength=len(u)).astype(float); nb = np.bincount(ib, minlength=len(u)).astype(float); w = np.where((na > 0) & (nb > 0), na * nb / np.maximum(na + nb, 1), 0.0)
    keyof = np.zeros(len(u), dtype=np.int64); keyof[inv] = key[a | b]; share = np.bincount(keyof, weights=w, minlength=nkeys) / max(w.sum(), 1e-9)
    return share, float((w[ia] > 0).mean()) if len(ia) else float('nan'), float((w[ib] > 0).mean()) if len(ib) else float('nan'), float(w.sum())

# ---------- made-up worlds: the real rain beside the glass of another year; and the leaks ----------
DAY = 1440; SHIFTS = tuple((k, off) for k in list(range(-10, 0)) + list(range(1, 11)) for off in (-7, 0, 7))
WM_W = WY_W = DATA_W = SEL_W = None
def one_world(job):
    k, off = job; C, used, kept = SEL_W; R = rows(DATA_W, C, used, kept, shift=(365 * k + off) * DAY); c = classes(R); base = R['w24'].copy(); o = dict(k=k, off=off, n=int((R['state'] != UNKNOWN).sum()), S=int(c['S'].sum()), M=int(c['M'].sum()), L=int(c['L'].sum()), N=int(c['N'].sum()))
    o['W0'] = figures(R, WM_W, WY_W); o['W0']['B_LS'] = figure(R, 'D_LS', R['bout'], WM_W, WY_W); o['W0']['D_nodry'] = figure(R, 'D_nodry', R['w24'], WM_W, WY_W); o['W0']['D_nohour'] = figure(R, 'D_nohour', R['w24'], WM_W, WY_W)
    for lab, add in (('W1', 2.0), ('half', 0.5)):
        R['w24'] = np.minimum(base + np.where(c['L'], add, 0.0), 24.0); o[lab] = figures(R, WM_W, WY_W, names=('D_LS', 'E_LS'))
    return o
def leaks(out, data, C, used, kept):
    """Reckoned on the real glass at the real cases with NO rain at all: the outcome is a planted quantity made from the glass itself."""
    R = rows(data, C, used, kept, outcomes=False); Wm = weights_months(2); Wy = weights_years(2); g = classes(R)['G']; J = {}
    dep = np.where(g, 0.15 * R['depth'], 0.0); nt = np.where(g, 0.04 * np.minimum(R['since'], 72 * 60) / 60.0, 0.0)
    out('\n(2) The leaks, on the real glass at the real cases, with no rain in the reckoning. The outcome is a planted quantity and nothing else.')
    out('   (a) a planted DEPTH (0.15 of an hour for each hPa of the fall) and no length:')
    for n in ('D_LS', 'E_LS', 'D_LM', 'E_LM'): F = figure(R, n, dep, Wm, Wy); J['depth ' + n] = F['v']; out(f"       {n}: {F['v']:+.3f}")
    out('   (b) a planted LENGTH (0.04 of an hour for each hour of the notice, up to 72) and no depth:')
    F = V.diff(R, R['half'] * 8 + dry_class(R), *pair_of(R, 'E_deep'), nt, Wm, Wy); J['length plain deep less shallow'] = F['v']; out(f"       deep less shallow, within half-year and dry time only: {F['v']:+.3f}")
    F = figure(R, 'E_deep', nt, Wm, Wy); J['length E_deep'] = F['v']; out(f"       E_deep: {F['v']:+.3f}")
    return J
def worlds(out, procs=4, nboot=400):
    global WM_W, WY_W, DATA_W, SEL_W
    import multiprocessing as mp
    out('Made-up worlds: the real rain beside the glass of ANOTHER year (the same airfield, 365 k days later or earlier, k from 1 to 10, and each with a week added or taken away: sixty). The unshifted pairing of rain and glass is not reckoned here.')
    ok_checks = True
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}"); ok_checks &= ok
    DATA_W = load_cache(out); SEL_W = E.select(DATA_W); WM_W = weights_months(nboot); WY_W = weights_years(nboot); assert all((365 * k + off) != 0 for k, off in SHIFTS)
    with mp.get_context('fork').Pool(procs) as pool: res = pool.map(one_world, SHIFTS, chunksize=1)
    out('\n(1) The sixty worlds: years and days of the shift; cases with a glass; SHORT, MIDDLE, LONG, NOT FALLING; D_LS with nothing planted')
    for o in res: out(f"   {o['k']:+3d} years {o['off']:+2d} days: {o['n']:6d}; {o['S']:5d} {o['M']:5d} {o['L']:5d} {o['N']:6d}; D_LS {fm(o['W0']['D_LS'])}")
    L = leaks(out, DATA_W, *SEL_W)
    out('\n(3) The pass marks of the sheet')
    n = len(res); allok = ok_checks; J = dict(worlds=res, leaks=L, marks={})
    def verdict(name, ok, what):
        nonlocal allok
        allok &= bool(ok); J['marks'][name] = bool(ok); out(f"   {name}: {'PASSES' if ok else 'FAILS'}: {what}")
    verdict('the small checks', ok_checks, 'all pass' if ok_checks else 'one fails')
    for nm, lim in (('D_LS', 0.12), ('D_MS', 0.12), ('D_LM', 0.12), ('D_FN', 0.12), ('B_LS', 0.12), ('D_wind', 0.18), ('E_LS', 0.18), ('E_LM', 0.18), ('E_deep', 0.18)):
        Fs = [o['W0'][nm] for o in res]; vals = np.array([F['v'] for F in Fs]); h = sum(map(hold, Fs)); se = np.array([(F['range'][1] - F['range'][0]) / 3.92 for F in Fs])
        verdict(f'W0 {nm}', h >= 52 and abs(np.nanmean(vals)) <= lim, f"the range holds nought in {h} of {n} (mark: 52); the mean of the values {np.nanmean(vals):+.3f} (mark: within {lim}); their spread {np.nanstd(vals):.3f}; the spread of value over a quarter of its range's width {np.nanstd(vals / se):.2f}")
    v0 = np.array([o['W0']['D_nodry']['v'] for o in res]); v1 = np.array([o['W0']['D_LS']['v'] for o in res]); v2 = np.array([o['W0']['D_nohour']['v'] for o in res])
    out(f"   (printed, no mark) LONG less SHORT within airfield and month of the year only (no dry time, no hour): mean {v0.mean():+.3f}, spread {v0.std():.3f}")
    out(f"   (printed, no mark) LONG less SHORT within airfield, month of the year and dry time (no hour): mean {v2.mean():+.3f}, spread {v2.std():.3f}")
    d = np.array([o['W1']['D_LS']['v'] - o['W0']['D_LS']['v'] for o in res]); cl = sum(up(o['W1']['D_LS']) for o in res)
    verdict('W1 D_LS', d.min() >= 1.9 and d.max() <= 2.0 + 1e-9 and cl >= 54, f"with two hours planted on LONG less without, world by world: from {d.min():.3f} to {d.max():.3f} (mark: every one between 1.9 and 2.0); clear above nought in {cl} of {n} (mark: 54)")
    e = np.array([o['W1']['E_LS']['v'] - o['W0']['E_LS']['v'] for o in res]); verdict('W1 E_LS', e.min() >= 1.9 and e.max() <= 2.0 + 1e-9, f"the same for E_LS: from {e.min():.3f} to {e.max():.3f} (mark: every one between 1.9 and 2.0)")
    verdict('leak of depth into E_LS', abs(L['depth E_LS']) <= 0.10, f"{L['depth E_LS']:+.3f} of an hour, where the same plant gives D_LS {L['depth D_LS']:+.3f} (mark: within 0.10)")
    verdict('leak of depth into E_LM', abs(L['depth E_LM']) <= 0.10, f"{L['depth E_LM']:+.3f} of an hour, where the same plant gives D_LM {L['depth D_LM']:+.3f} (mark: within 0.10)")
    verdict('leak of length into E_deep', abs(L['length E_deep']) <= 0.10, f"{L['length E_deep']:+.3f} of an hour, where the same plant gives {L['length plain deep less shallow']:+.3f} without the classes of notice (mark: within 0.10)")
    ph = sum(up(o['half']['D_LS']) for o in res); pe = sum(up(o['half']['E_LS']) for o in res); p1 = sum(up(o['W1']['E_LS']) for o in res)
    out(f"   (printed, no mark) what the figures can see: with HALF AN HOUR planted on LONG, D_LS is clear above nought in {ph} of {n} worlds and E_LS in {pe}; with two hours, E_LS in {p1}")
    out(f"\nALL MARKS {'PASS' if allok else 'DO NOT PASS'}"); J['all_pass'] = bool(allok); return J

# ---------- the scoring ----------
QNAME = {1: 'north', 2: 'east', 3: 'south', 4: 'west'}; LEAST = 0.5
def score(out, shift=0, nboot=None):
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}")
    data = load_cache(out); C, used, kept = E.select(data); Wm = weights_months(nboot); Wy = weights_years(nboot); R = rows(data, C, used, kept, shift=shift); c = classes(R); J = {}
    out(f"\n(1) The cases: {len(R['s'])} at {len(kept)} airfields; SHORT {int(c['S'].sum())}, MIDDLE {int(c['M'].sum())}, LONG {int(c['L'].sum())}; falling but STALE {int(c['STALE'].sum())}; falling, live, but LATER rain {int(c['LATER'].sum())}; "
        f"NOT FALLING {int(c['N'].sum())}; not known {int((R['state'] == UNKNOWN).sum())}; of SHORT, MIDDLE and LONG together, the search ended by the 72 hours at {int(R['open'][c['G']].sum())}")
    F = figures(R, Wm, Wy); F['B_LS'] = figure(R, 'D_LS', R['bout'], Wm, Wy); J['figures'] = F
    LAB = dict(D_LS='LONG less SHORT, within month of the year, dry time before the onset and 3-hour block of the day', D_MS='MIDDLE less SHORT, the same strata', D_LM='LONG less MIDDLE, the same strata', D_FN='SHORT, MIDDLE and LONG together less NOT FALLING, the same strata',
               E_LS='LONG less SHORT at equal depth (within depth, half-year and dry time)', E_LM='LONG less MIDDLE at equal depth (the same strata)',
               E_deep='falls of 12 hPa or more less falls of 2 to 5, at equal notice (within seven classes of notice, half-year and dry time)',
               D_wind='LONG less SHORT within quarter of the wind at the onset, half-year, dry time and 3-hour block', B_LS='the bout, LONG less SHORT, the strata of D_LS')
    out('\n(2) The figures (wet hours among the 24 after the onset, but for B_LS; the first class less the second, within the strata; the two weighted means)')
    for k in ALL + ('B_LS',): out(f"   {k} ({LAB[k]}): {fm(F[k])}")
    for nm, key, nk, lab in (('E_LS', depth_class(R), 11, DEPTH_LAB), ('E_LM', depth_class(R), 11, DEPTH_LAB), ('E_deep', fine_class(R), 7, FINE_LAB)):
        sh, fa, fb, tot = weight_by(R, nm, key, nk); J['weights ' + nm] = dict(share=[float(x) for x in sh], in_a=fa, in_b=fb, total=tot)
        out(f"   the weight of {nm} by " + ('depth (hPa)' if nm != 'E_deep' else 'notice') + ', in 100: ' + '; '.join(f"{l}: {100 * x:.1f}" for l, x in zip(lab, sh)) + f"; of its first class {100 * fa:.0f} in 100 lie in strata with weight, of its second {100 * fb:.0f}")
    halves = {h: figure(R, 'D_LS', R['w24'], Wm, Wy, only=R['half'] == h) for h in (1, 0)}; quarters = {q: figure(R, 'D_LS', R['w24'], Wm, Wy, only=R['q'] == q) for q in (1, 2, 3, 4)}
    fields = {st: figure(R, 'D_field', R['w24'], Wm, Wy, only=R['s'] == i) for i, st in enumerate(kept)}
    R3 = rows(data, C, used, kept, shift=shift, rev=3); alt = {'3 hPa for every 2': figure(R3, 'D_LS', R3['w24'], Wm, Wy), 'the time since the top for the time since the sign': figure(R, 'D_LS', R['w24'], Wm, Wy, which='top'),
                                                              'every live falling case, first rain or later': figure(R, 'D_LS', R['w24'], Wm, Wy, first=False)}
    J.update(halves={str(h): v for h, v in halves.items()}, quarters={QNAME[q]: v for q, v in quarters.items()}, fields=fields, alt=alt)
    out('\n(3) The lines')
    lines = {}
    def line(name, ok, what): lines[name] = ok if ok is None else bool(ok); out(f"   {name}: {'VOID' if ok is None else ('HELD' if ok else 'FAILED')}. {what}")
    line('L1', up(F['D_LS']), f"D_LS {fm(F['D_LS'])} (the line: above nought and clear)")
    line('L2', F['D_LS']['range'][0] >= LEAST, f"the lower end of D_LS's range is {F['D_LS']['range'][0]:+.2f} (the line: half an hour or more)")
    line('L3', up(F['D_MS']), f"D_MS {fm(F['D_MS'])} (the line: above nought and clear)")
    line('L4', up(F['D_LM']), f"D_LM {fm(F['D_LM'])} (the line: above nought and clear)")
    line('L5', up(F['D_FN']), f"D_FN {fm(F['D_FN'])} (the line: above nought and clear)")
    e = F['E_LS']; which6 = 'above nought and clear' if up(e) else ('below nought and clear' if down(e) else 'not clear'); J['L6_outcome'] = which6
    line('L6', up(e), f"E_LS {fm(e)}: {which6} (the line: above nought and clear, 0.25; told beside: below and clear 0.15, not clear 0.60)")
    line('L6b', up(F['E_LM']), f"E_LM {fm(F['E_LM'])} (the line: above nought and clear)")
    line('L7', up(F['E_deep']), f"E_deep {fm(F['E_deep'])} (the line: above nought and clear)")
    line('L8', up(F['B_LS']), f"B_LS {fm(F['B_LS'])} (the line: above nought and clear)")
    line('L9', up(halves[1]) and up(halves[0]), f"April to September {fm(halves[1])}; October to March {fm(halves[0])} (the line: above nought and clear in each)")
    line('L10', up(F['D_wind']), f"D_wind {fm(F['D_wind'])} (the line: above nought and clear)")
    okf = [st for st in kept if fields[st]['n1'] >= 100 and fields[st]['n2'] >= 100]; pos = sum(fields[st]['v'] > 0 for st in okf)
    line('L11', None if len(okf) < 9 else pos >= len(okf) - 1, '; '.join(f"{NAME[st]} {fields[st]['v']:+.2f} ({fields[st]['n1']} and {fields[st]['n2']})" for st in kept) + f" (the line: above nought at all but one, at most, of the airfields with 100 cases in each class; such airfields {len(okf)}, above nought {pos})")
    line('L12', all(up(v) for v in alt.values()), '; '.join(f"with {k}: {fm(v)}" for k, v in alt.items()) + ' (the line: above nought and clear under each)')
    J['lines'] = lines; out(f"\n   Held {sum(1 for v in lines.values() if v is True)} of {sum(1 for v in lines.values() if v is not None)} lines scored (void: {sum(1 for v in lines.values() if v is None)}).")
    out('\n(4) Printed beside, as the sheet promised (not scored)')
    fc = fine_class(R); g = c['G']; beside = {}
    def plain(mask): w = R['w24'][mask]; b = R['bout'][mask]; n = int(mask.sum()); return dict(n=n, w24=float(w.mean()) if n else float('nan'), bout=float(b.mean()) if n else float('nan'), brief=float((w <= 2).mean()) if n else float('nan'), long=float((w >= 12).mean()) if n else float('nan'))
    out('   (a) Plain means, all cases of a class together: cases; mean wet hours of the 24; mean bout; share with 2 wet hours or fewer; share with 12 or more')
    for lab, mask in [('NOT FALLING', c['N']), ('falling but STALE', c['STALE']), ('falling, live, LATER rain', c['LATER'])] + [(f'notice {FINE_LAB[i]}', g & (fc == i)) for i in range(7)] + [('SHORT', c['S']), ('MIDDLE', c['M']), ('LONG', c['L'])]:
        d = plain(mask); beside[lab] = d; out(f"      {lab:28s} {d['n']:6d}  {d['w24']:5.2f}  {d['bout']:5.2f}  {d['brief']:.3f}  {d['long']:.3f}")
    out('   (b) Each finer class of notice less the class under 3 hours, within the strata of D_LS')
    beside['steps'] = {}; am = strata_of(R, 'D_LS')
    for i in range(1, 7): d = V.diff(R, am, g & (fc == i), g & (fc == 0), R['w24'], Wm, Wy); beside['steps'][FINE_LAB[i]] = d; out(f"      {FINE_LAB[i]:18s} {fm(d)}")
    out('   (c) Mean wet hours by class of notice (rows) and depth of the fall (columns: 2 or 3 hPa; 4 to 6; 7 to 11; 12 or more), plain, with cases')
    beside['table'] = {}
    for lab, mask in (('SHORT', c['S']), ('MIDDLE', c['M']), ('LONG', c['L'])):
        cells = [(int((mask & (R['depth'] >= a) & (R['depth'] <= b)).sum()), float(R['w24'][mask & (R['depth'] >= a) & (R['depth'] <= b)].mean()) if (mask & (R['depth'] >= a) & (R['depth'] <= b)).any() else float('nan')) for a, b in ((2, 3), (4, 6), (7, 11), (12, 999))]
        beside['table'][lab] = cells; out(f"      {lab:7s} " + '; '.join(f"{m:5.2f} ({n})" for n, m in cells))
    out('   (d) D_LS apart: by half-year; by the quarter of the wind at the onset (a figure only where each class has 200 cases); by airfield (within half-year, dry time and quarter of the day); for 2000 to 2012 and 2013 to 2025; and under other strata')
    for h, lab in ((1, 'April to September'), (0, 'October to March')): out(f"      {lab}: {fm(halves[h])}")
    for q in quarters: out(f"      wind in the {QNAME[q]}: " + (fm(quarters[q]) if min(quarters[q]['n1'], quarters[q]['n2']) >= 200 else f"cases {quarters[q]['n1']} and {quarters[q]['n2']}: under the floor, no figure"))
    for st in kept: out(f"      {NAME[st]:14s} {fm(fields[st])}")
    beside['periods'] = {}
    for lab, mask in (('2000 to 2012', R['year'] <= 12), ('2013 to 2025', R['year'] >= 13)): d = figure(R, 'D_LS', R['w24'], Wm, Wy, only=mask); beside['periods'][lab] = d; out(f"      {lab}: {fm(d)}")
    for nm, lab in (('D_air', 'with the airfield added to the strata'), ('D_nohour', 'within airfield, month of the year and dry time (no hour)'), ('D_nodry', 'within airfield and month of the year only (no dry time, no hour)')):
        d = figure(R, nm, R['w24'], Wm, Wy); beside[nm] = d; out(f"      {lab}: {fm(d)}")
    out('   (d2) Plain means of wet hours by the dry time before the onset: SHORT, MIDDLE, LONG (cases)')
    dcl = dry_class(R); beside['by dry'] = {}
    for k in range(8):
        cells = [(int((c[x] & (dcl == k)).sum()), float(R['w24'][c[x] & (dcl == k)].mean()) if (c[x] & (dcl == k)).any() else float('nan')) for x in ('S', 'M', 'L')]; beside['by dry'][DRY_LAB[k]] = cells
        out(f"      {DRY_LAB[k]:22s} " + '; '.join(f"{m:5.2f} ({n})" for n, m in cells))
    out('   (e) D_LS on other onsets: after 3 dry hours, after 12, and on rain or drizzle only')
    beside['variants'] = {}
    for lab, kw in (('after 3 dry hours', dict(dry_hours=3)), ('after 12 dry hours', dict(dry_hours=12)), ('rain or drizzle only', dict(kind='rd'))):
        C2, used2, kept2 = E.select(data, **kw); R2 = rows(data, C2, used2, kept2, shift=shift); d = figure(R2, 'D_LS', R2['w24'], Wm, Wy); beside['variants'][lab] = d; out(f"      {lab} ({len(R2['s'])} cases at {len(kept2)} airfields): {fm(d)}")
    out('   (f) The LATER rains (falling, live, rain already fallen since the sign): notice of 24 hours or more less under 24, the strata of D_LS; and the STALE falls against NOT FALLING')
    lat = c['LATER']; d = V.diff(R, am, lat & (R['since'] >= EDGES[1]), lat & (R['since'] < EDGES[1]), R['w24'], Wm, Wy); beside['later long less the rest'] = d; out(f"      later rains, notice 24 hours or more less under 24: {fm(d)}")
    d = V.diff(R, am, c['STALE'], c['N'], R['w24'], Wm, Wy); beside['stale less not falling'] = d; out(f"      STALE less NOT FALLING: {fm(d)}")
    out('   (g) The RISING glass (no line): mean wet hours by the time since its sign, plain, with cases; and 24 hours or more less under 6 hours within the strata of D_LS')
    r = R['state'] == RISE; beside['rising'] = {}
    for i in range(7): d = plain(r & (fc == i)); beside['rising'][FINE_LAB[i]] = d; out(f"      rising, since its sign {FINE_LAB[i]:18s} {d['n']:6d}  {d['w24']:5.2f}")
    d = V.diff(R, am, r & (R['since'] >= EDGES[1]), r & (R['since'] < EDGES[0]), R['w24'], Wm, Wy); beside['rising']['long less short'] = d; out(f"      rising, 24 hours or more less under 6: {fm(d)}")
    J['beside'] = beside; return J

# ---------- small checks of the readers on hand-made texts and series (run in every mode) ----------
def self_checks():
    res = []
    def chk(name, ok): res.append((name, bool(ok)))
    chk('Q group read', glass_of('EGLL 010050Z 25005KT 9999 FEW020 08/07 Q1019 NOSIG') == 1019)
    chk('Q group with = read', glass_of('EGLL 010050Z 25005KT 9999 FEW020 08/07 Q0987=') == 987)
    chk('no Q group', glass_of('EGLL 010050Z 25005KT 9999 FEW020 08/07 A3009') == -1)
    chk('Q after a trend not read', glass_of('EGLL 010050Z 25005KT 9999 FEW020 08/07 TEMPO Q1001') == -1)
    chk('slashes not read', glass_of('EGLL 010050Z 25005KT 9999 FEW020 08/07 Q////') == -1)
    chk('out of range not read', glass_of('EGLL 010050Z 25005KT 9999 08/07 Q0102') == -1)
    half = lambda vals: (np.arange(len(vals)) * 30, np.array(vals)); N5 = lambda r: tuple(r[:5])
    tp, pp = half([1010, 1012, 1015, 1015, 1014, 1013, 1012, 1010]); chk('a plain fall: top at the later of two equal readings; live', notice_of(tp, pp, 210) == (FALL, 210 - 90, 5, 0, 60, 1))
    tp, pp = half([1000] * 10); chk('the beginning of the record met before a difference: not known', notice_of(tp, pp, 270)[0] == UNKNOWN)
    tp, pp = half([1000] * 200); chk('steady for three days', notice_of(tp, pp, 199 * 30) == (STEADY, -1, 0, 0, -1, 0))
    tp, pp = half([1005, 1004, 1003, 1002, 1003, 1004, 1005]); chk('a plain rise from the bottom', notice_of(tp, pp, 180) == (RISE, 90, 3, 0, 30, 1))
    tp, pp = half([1020, 1016, 1016, 1017, 1017, 1016, 1015, 1015]); chk('the record begins before the top is settled: not known', notice_of(tp, pp, 210)[0] == UNKNOWN)
    tp, pp = half([1016, 1018, 1020, 1018, 1016, 1016, 1017, 1017, 1016, 1015, 1015]); chk('a rise of one inside a fall is passed over', N5(notice_of(tp, pp, 300)) == (FALL, 240, 5, 0, 210))
    tp, pp = half([1010, 1020, 1016, 1018, 1018, 1016, 1015, 1015]); chk('a rise of two inside a fall begins a new fall', N5(notice_of(tp, pp, 210)) == (FALL, 210 - 120, 3, 0, 60))
    tp = np.array([0, 30, 60, 300, 330, 360]); pp = np.array([1010, 1020, 1019, 1016, 1015, 1014]); chk('a gap of four hours before the top is settled: not known', notice_of(tp, pp, 360)[0] == UNKNOWN)
    tp, pp = half([1020] + [1019] * 150 + [1017]); chk('the window ends the search (open); the fall began at the latest reading at the top', N5(notice_of(tp, pp, 151 * 30)) == (FALL, 30, 2, 1, 0))
    tp, pp = half([1010, 1012, 1015, 1014, 1012]); chk('no reading near the time: not known', notice_of(tp, pp, 120 + 90)[0] == UNKNOWN)
    tp, pp = half([1010, 1012, 1015, 1014, 1012]); chk('a reading 30 minutes before the time serves', N5(notice_of(tp, pp, 120 + 30)) == (FALL, 90, 3, 0, 30))
    tp, pp = half([1012, 1014, 1016] + [1015] * 60 + [1014]); chk('a slow fall: the top long ago, the sign only now, and NOT live', notice_of(tp, pp, 63 * 30) == (FALL, 61 * 30, 2, 0, 0, 0))
    tp, pp = half([1016, 1018, 1020, 1018] + [1017] * 40); chk('a fall that stopped twenty hours ago: falling, a long notice, NOT live', notice_of(tp, pp, 43 * 30) == (FALL, 41 * 30, 3, 0, 40 * 30, 0))
    tp, pp = half([1016, 1018, 1020, 1018] + [1017] * 40 + [1016, 1015]); chk('the same, falling again in the last hour: live', notice_of(tp, pp, 45 * 30)[5] == 1)
    tp = np.array([0, 100, 4400, 4430, 4460]); pp = np.array([1010, 1010, 1012, 1011, 1010]); chk('a gap whose far end lies beyond the 72 hours still makes the glass not known', notice_of(tp, pp, 4460)[0] == UNKNOWN)
    tp, pp = half([1010, 1012, 1061, 1012, 1011, 1010, 1009]); chk('a wild figure met by the search: not known', notice_of(tp, pp, 180)[0] == UNKNOWN)
    tp, pp = half([1061, 1012, 1010, 1012, 1011, 1010, 1009]); chk('a wild figure beyond the end of the search does no harm', N5(notice_of(tp, pp, 180)) == (FALL, 90, 3, 0, 30))
    tp, pp = half([1012, 1012, 1012, 1012, 1011, 1010, 1004]); chk('a present report that itself stands 5 off the one before: not known', notice_of(tp, pp, 180)[0] == UNKNOWN)
    tp = np.array([0, 30, 60, 160, 190, 220]); pp = np.array([1012, 1016, 1016, 1011, 1010, 1009]); chk('a step of 5 across more than an hour is no break', N5(notice_of(tp, pp, 220)) == (FALL, 160, 7, 0, 60))
    chk('breaks: marked at the later of the two reports', list(breaks_of(np.arange(5) * 30, np.array([1010, 1010, 1015, 1015, 1011]))) == [False, False, True, False, False])
    w = np.zeros((7, 24), dtype=bool); w[1, 0] = True; w[2, [0, 1, 3, 4, 8]] = True; w[3, :] = True; w[4, [0, 3, 6, 9, 12, 15, 18, 21]] = True; w[5, 2] = True; w[6, :22] = True
    chk('bout: none; one hour; a gap of three ends it; wet throughout; never three dry in a row (the last wet hour); a first wet hour after two dry; wet to hour 22 and dry after', list(last_wet_hour(w)) == [0, 1, 5, 24, 22, 3, 22])
    return res

# ---------- the count: pressure and the classes only ----------
def count(out):
    out('Count mode: what the reports hold of pressure, the glass at the onsets of rain, and the classes. Nothing here says how long any rain lasted after its onset.')
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}")
    out('\n(1) The reports')
    data = read_real(out); save_cache(data); out('   (the reports as read are saved in cache/data.npz for the other modes)')
    out('\n(2) The pressure, airfield by airfield, as reported; and the BREAKS (two successive pressures not more than 60 minutes apart that differ by 5 hPa or more)')
    when = lambda t: (S7.D0_DT + datetime.timedelta(minutes=int(t))).strftime('%d %b %Y %H:%M'); nb = 0
    for st in STATIONS:
        tp, pp = series(data[st]); bk = breaks_of(tp, pp); dt = np.diff(tp); k8 = np.flatnonzero(bk); nb += len(k8); days = sorted({when(tp[k])[:11] for k in k8})
        out(f"   {st}: {len(tp)} with a pressure, {int(pp.min())} to {int(pp.max())}; gaps over 3 hours {int((dt > 180).sum())}; breaks {len(k8)}, of 5 to 7 hPa {int((np.abs(pp[k8] - pp[k8 - 1]) <= 7).sum())}, of 8 or more {int((np.abs(pp[k8] - pp[k8 - 1]) >= 8).sum())}, on {len(days)} days")
        out('        the days: ' + '; '.join(days[:40]) + (' ...' if len(days) > 40 else ''))
    out(f'   breaks in all: {nb}')
    C, used, kept = E.select(data)
    out(f"\n(3) Onsets and cases as in east.py (an onset: a wet report after six dry hours; a case: an onset with reports through the next 24 hours). Kept airfields ({len(kept)}): " + ', '.join(NAME[s] for s in kept))
    for rev in (2, 3):
        R = rows(data, C, used, kept, outcomes=False, rev=rev); n = len(R['t']); c = classes(R); f = R['state'] == FALL
        out(f"\n(4) The glass at the cases, a change counted from {rev} hPa: {n} cases; " + '; '.join(f"{SN[k]} {int((R['state'] == k).sum())}" for k in range(4)))
        if rev == 2:
            nk = 0
            for i, st in enumerate(kept):
                tp, pp = series(data[st]); t0s = R['t'][R['s'] == i]; nk += sum(notice_of(tp, pp, int(t), bk=np.zeros(len(tp), dtype=bool))[0] != UNKNOWN for t in t0s)
            out(f"   (were breaks not counted, the glass would be known at {nk} cases: the breaks make {nk - int((R['state'] != UNKNOWN).sum())} cases not known)")
        out(f"   of the falling: LIVE {int((f & (R['live'] == 1)).sum())}, STALE {int(c['STALE'].sum())}; of the live: FIRST rain since the sign {int(c['G'].sum())}, LATER rain {int(c['LATER'].sum())}")
        out(f"   the classes (falling, live, first): SHORT {int(c['S'].sum())}, MIDDLE {int(c['M'].sum())}, LONG {int(c['L'].sum())}; NOT FALLING {int(c['N'].sum())}; of SHORT, MIDDLE and LONG the search ended by the 72 hours at {int(R['open'][c['G']].sum())}")
        if rev == 3: continue
        fc = fine_class(R); dc = depth_class(R); g = c['G']
        out('   by the finer classes of notice (falling, live, first; then live but later; then stale): ' + '; '.join(f"{FINE_LAB[i]}: {int((g & (fc == i)).sum())}, {int((c['LATER'] & (fc == i)).sum())}, {int((c['STALE'] & (fc == i)).sum())}" for i in range(7)))
        out('   SHORT, MIDDLE, LONG by the depth of the fall (hPa): ' + '; '.join(f"{DEPTH_LAB[i]}: {int((c['S'] & (dc == i)).sum())}, {int((c['M'] & (dc == i)).sum())}, {int((c['L'] & (dc == i)).sum())}" for i in range(11)))
        out('   SHORT, MIDDLE, LONG by airfield: ' + '; '.join(f"{NAME[st]}: {int((c['S'] & (R['s'] == i)).sum())}, {int((c['M'] & (R['s'] == i)).sum())}, {int((c['L'] & (R['s'] == i)).sum())}" for i, st in enumerate(kept)))
        out('   SHORT, MIDDLE, LONG by month of the year: ' + '; '.join(f"{mo + 1}: {int((c['S'] & (R['month'] == mo)).sum())}, {int((c['M'] & (R['month'] == mo)).sum())}, {int((c['L'] & (R['month'] == mo)).sum())}" for mo in range(12)))
        out('   SHORT, MIDDLE, LONG by quarter of the day (00 to 05 h, 06 to 11, 12 to 17, 18 to 23): ' + '; '.join(f"{int((c['S'] & (R['dayq'] == k)).sum())}, {int((c['M'] & (R['dayq'] == k)).sum())}, {int((c['L'] & (R['dayq'] == k)).sum())}" for k in range(4)))
        out('   SHORT, MIDDLE, LONG by the quarter of the wind at the onset (north, east, south, west, none): ' + '; '.join(f"{int((c['S'] & (R['q'] == k)).sum())}, {int((c['M'] & (R['q'] == k)).sum())}, {int((c['L'] & (R['q'] == k)).sum())}" for k in (1, 2, 3, 4, 0)))
        dcl = dry_class(R); out('   SHORT, MIDDLE, LONG, NOT FALLING by the dry time before the onset: ' + '; '.join(f"{DRY_LAB[k]}: {int((c['S'] & (dcl == k)).sum())}, {int((c['M'] & (dcl == k)).sum())}, {int((c['L'] & (dcl == k)).sum())}, {int((c['N'] & (dcl == k)).sum())}" for k in range(8)))
        out('   SHORT, MIDDLE, LONG by half-year (April to September; October to March): ' + '; '.join(f"{int((c['S'] & (R['half'] == h)).sum())}, {int((c['M'] & (R['half'] == h)).sum())}, {int((c['L'] & (R['half'] == h)).sum())}" for h in (1, 0)))
        for nm, key, nk, lab in (('E_LS', dc, 11, DEPTH_LAB), ('E_LM', dc, 11, DEPTH_LAB), ('E_deep', fc, 7, FINE_LAB)):
            sh, fa, fb, tot = weight_by(R, nm, key, nk); a, b = pair_of(R, nm)
            out(f"   the weight of {nm} ({int(a.sum())} and {int(b.sum())} cases) by " + ('depth (hPa)' if nm != 'E_deep' else 'notice') + ', in 100: ' + '; '.join(f"{l}: {100 * x:.1f}" for l, x in zip(lab, sh)) + f"; of its first class {100 * fa:.0f} in 100 lie in strata with weight, of its second {100 * fb:.0f}")
        for nm in ('D_LS', 'D_MS', 'D_LM', 'D_FN', 'D_wind', 'D_air'):
            sh, fa, fb, tot = weight_by(R, nm, dcl, 8); a, b = pair_of(R, nm)
            out(f"   {nm} ({int(a.sum())} and {int(b.sum())} cases): of its first class {100 * fa:.0f} in 100 lie in strata with weight, of its second {100 * fb:.0f}; its weight by dry time, in 100: " + '; '.join(f"{DRY_LAB[k]}: {100 * sh[k]:.1f}" for k in range(8)))
        for i, st in enumerate(kept):
            a, b = pair_of(R, 'D_field', only=R['s'] == i); out(f"   {NAME[st]}: LONG {int(a.sum())}, SHORT {int(b.sum())}; SHORT after 24 dry hours or more {int((b & (dcl >= 3)).sum())}")

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    os.makedirs(B + 'out', exist_ok=True); lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    if mode == 'count':
        count(out); open(B + 'out/count.out', 'w').write('\n'.join(lines_) + '\n')
    elif mode == 'real':
        assert os.path.exists(B + 'SEALED-AT'), 'the sheet is not sealed: the real pairing is not reckoned'
        out('The real pairing: the rain beside the glass of its own hours. The sheet was sealed at ' + open(B + 'SEALED-AT').read().strip() + '.')
        J = score(out); open(B + 'out/real.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/real.json', 'w'), indent=1, default=float)
    elif mode == 'rehearse':
        k = int(sys.argv[2]); assert k != 0, 'a rehearsal is on the glass of another year'
        out(f'A DRESS REHEARSAL, not the real pairing: the rain beside the glass of {k:+d} years (365 days each) away.')
        J = score(out, shift=365 * k * DAY, nboot=400); open(B + 'out/rehearse.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/rehearse.json', 'w'), indent=1, default=float)
    elif mode == 'worlds':
        J = worlds(out); open(B + 'out/worlds.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/worlds.json', 'w'), indent=1, default=float)
    else: print('glass.py count | worlds | rehearse K | real'); sys.exit(2)
