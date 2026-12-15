# glass.py: "Long foretold, long last; short notice, soon past" (FitzRoy's barometer rhyme), counted on the half-hourly reports of English airfields.
#   glass.py count          -> out/count.out   what the reports hold of pressure; rain onsets by airfield; how long the glass had been falling at them.
#                                               NOTHING of how long the rain lasted is reckoned or printed in this mode.
#   glass.py worlds         -> out/worlds.out  made-up worlds: the real rain beside the glass of ANOTHER year (shifts of 1 to 10 years either way), with and without planted effects.
#   glass.py real           -> out/real.out    the real pairing. It refuses to run until ~/glass/SEALED-AT exists.
#   glass.py rehearse K     -> out/rehearse.out  everything the real mode prints, on the glass of K years later (K not 0): a dress rehearsal.
# The reading of time, usable, wet and wind is east.py's, by its own functions; the pressure is the one thing read here anew.
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread, before numpy is imported
import sys, re, csv, glob, json, datetime
import numpy as np
H = os.path.expanduser; B = H('~/glass/'); sys.path.insert(0, H('~/veer/src')); sys.path.insert(0, H('~/east/src'))
import east as E
import veer as V          # its diff(): a difference within strata with ranges by redrawing months and years
S7 = E.S7; STATIONS = E.STATIONS; NAME = E.NAME; Y0, NY, D0, NDAYS = E.Y0, E.NY, E.D0, E.NDAYS; YEAR_OF, MONTH_OF = E.YEAR_OF, E.MONTH_OF

SEED_M, SEED_Y = 20261218, 20261219; NBOOT = 2000

# ---------- the pressure group ----------
QG = re.compile(r'^Q(\d{4})=?$'); STOP = ('RMK', 'BECMG', 'TEMPO', 'NOSIG')
def glass_of(metar):
    """The pressure of a report: its first group Qdddd (whole hectopascals, rounded down, as British airfields report it), if between 900 and 1070; otherwise -1.
    Groups after RMK or after a trend (BECMG, TEMPO, NOSIG) are not looked at."""
    for x in metar.split():
        if x.rstrip('=') in STOP: break
        m = QG.match(x)
        if m: v = int(m.group(1)); return v if 900 <= v <= 1070 else -1
    return -1

def read_real(out):
    """As east.read_real (the same rules for time, usable, wet and wind, by the same functions), with one thing more: p, the pressure in whole hectopascals (-1: none).
    A report that is not usable has no pressure either."""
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

# ---------- how long the glass had been falling ----------
FALL, RISE, STEADY, UNKNOWN = 0, 1, 2, 3; SN = ['falling', 'rising', 'steady', 'not known']
def series(d, screen=True):
    """The reports of a station that have a pressure: their times and pressures. SCREEN: a pressure standing 5 hPa or more off both the report before it and the report
    after it, those two being not more than 90 minutes apart and within 1 hPa of each other, is not used (a single wild figure)."""
    ok = d['p'] >= 0; tp, pp = d['t'][ok], d['p'][ok].astype(np.int64)
    if not screen or len(tp) < 3: return tp, pp
    wild = np.zeros(len(tp), dtype=bool)
    wild[1:-1] = (np.abs(pp[1:-1] - pp[:-2]) >= 5) & (np.abs(pp[1:-1] - pp[2:]) >= 5) & (tp[2:] - tp[:-2] <= 90) & (np.abs(pp[2:] - pp[:-2]) <= 1)
    return tp[~wild], pp[~wild]
def notice_of(tp, pp, t0, rev=2, window=72 * 60, maxgap=180, near=60):
    """The state of the glass at the time t0, read backwards from the last report with a pressure at or within `near` minutes before t0.
    STATE: going back, the first report whose pressure differs from the present one by `rev` hectopascals or more decides: higher then -> FALLING now; lower then -> RISING now;
    none within `window` minutes -> STEADY.
    FALLING: going on backwards, the highest pressure met is the top; the search ends at the first report that stands `rev` or more BELOW the highest met so far (the glass
    had risen to that top), or at the end of the window. The fall began at the LATEST report that stood at the top. notice = t0 less that time (minutes); depth = the top less
    the present pressure. `open` is 1 if the window ended the search (the fall may have begun earlier still). RISING: the same with the lowest.
    The SIGN: the earliest report after the top that stood `rev` or more below it (the fall could then be seen); since = t0 less that time (0 if it is the present report).
    NOT KNOWN: no report with a pressure near t0, or two successive reports with a pressure more than `maxgap` minutes apart met before the search ended.
    Returns (state, notice, depth, open, since)."""
    i = int(np.searchsorted(tp, t0, 'right')) - 1
    if i < 0 or t0 - tp[i] > near: return UNKNOWN, -1, 0, 0, -1
    p0 = int(pp[i]); j = i; state = None
    while state is None:
        if j == 0 or tp[j] - tp[j - 1] > maxgap: return UNKNOWN, -1, 0, 0, -1
        j -= 1
        if t0 - tp[j] > window: return STEADY, -1, 0, 0, -1
        if pp[j] >= p0 + rev: state = FALL
        elif pp[j] <= p0 - rev: state = RISE
    sg = 1 if state == FALL else -1; top = sg * int(pp[j]); jtop = j; opened = 0
    while True:
        if j == 0 or tp[j] - tp[j - 1] > maxgap: return UNKNOWN, -1, 0, 0, -1
        j -= 1
        if t0 - tp[j] > window: opened = 1; break
        v = sg * int(pp[j])
        if v > top: top, jtop = v, j
        elif v <= top - rev: break
    k = jtop + 1
    while sg * int(pp[k]) > top - rev: k += 1                              # the present report stands rev or more from the top, so this ends at i at the latest
    return state, int(t0 - tp[jtop]), int(top - sg * p0), opened, int(t0 - tp[k])

def notices(data, C, used, kept, **kw):
    """For the cases (east.py's) of the used years of the kept stations: one row a case, with the glass's state, notice (minutes), depth and open mark."""
    R = {k: [] for k in ('s', 'cell', 'year', 'month', 't', 'state', 'notice', 'depth', 'open', 'since', 'q', 'deg', 'spd')}
    for i, st in enumerate(kept):
        c = C[st]; sel = np.flatnonzero(used[st][c['year']]); tp, pp = series(data[st]); res = np.array([notice_of(tp, pp, int(t), **kw) for t in c['t'][sel]]).reshape(-1, 5)
        for k, v in (('s', np.full(len(sel), i)), ('cell', c['year'][sel] * 12 + c['month'][sel]), ('year', c['year'][sel]), ('month', c['month'][sel]), ('t', c['t'][sel]), ('state', res[:, 0]), ('notice', res[:, 1]), ('depth', res[:, 2]), ('open', res[:, 3]), ('since', res[:, 4]),
                     ('q', c['q'][sel]), ('deg', c['deg'][sel]), ('spd', c['spd'][sel])): R[k].append(v)
    return {k: np.concatenate(v) for k, v in R.items()}

# ---------- a cache of the reports as read (never published; made by the count mode, used by the others) ----------
def raw_mark():
    fs = sorted(glob.glob(H('~/seven/data/raw/') + '*.csv')); return f"{len(fs)} files, {sum(os.path.getsize(f) for f in fs)} bytes"
def save_cache(data):
    os.makedirs(B + 'cache', exist_ok=True); np.savez_compressed(B + 'cache/data.npz', mark=np.array(raw_mark()), **{f'{st}__{k}': v for st, d in data.items() for k, v in d.items()})
def load_cache(out):
    z = np.load(B + 'cache/data.npz'); assert str(z['mark']) == raw_mark(), 'the cache is not of these raw files: run the count mode again'
    out(f"   (the reports as read by the count mode, from the cache: {str(z['mark'])})"); return {st: {k: z[f'{st}__{k}'] for k in ('t', 'wet', 'rd', 'ra', 'deg', 'spd', 'p')} for st in STATIONS}

# ---------- outcomes, rows, classes, figures ----------
def bout_of(w):
    """w: [cases, 24] wet hours. The number of the last wet hour before the first run of three dry hours; 0 if hours 1 to 3 are dry; 24 if no run of three dry hours
    lies among the 24."""
    o = np.zeros(w.shape[0], dtype=np.int64)
    for i in range(w.shape[0]):
        last = dry = 0; ended = False
        for k in range(24):
            if w[i, k]: last = k + 1; dry = 0
            else:
                dry += 1
                if dry == 3: ended = True; break
        o[i] = last if ended else 24
    return o
def rows(data, C, used, kept, shift=0, **kw):
    """One row a case of the used years of the kept stations: where and when; the glass (read at the onset's time + shift minutes); the outcomes w24 and bout."""
    R = {k: [] for k in ('s', 'cell', 'year', 'month', 't', 'state', 'top', 'depth', 'open', 'since', 'q', 'w24', 'bout')}
    for i, st in enumerate(kept):
        c = C[st]; sel = np.flatnonzero(used[st][c['year']]); tp, pp = series(data[st]); res = np.array([notice_of(tp, pp, int(t) + shift, **kw) for t in c['t'][sel]]).reshape(-1, 5); w = c['wet'][sel][:, :24]
        for k, v in (('s', np.full(len(sel), i)), ('cell', c['year'][sel] * 12 + c['month'][sel]), ('year', c['year'][sel]), ('month', c['month'][sel]), ('t', c['t'][sel]), ('state', res[:, 0]), ('top', res[:, 1]), ('depth', res[:, 2]), ('open', res[:, 3]),
                     ('since', res[:, 4]), ('q', c['q'][sel]), ('w24', w.sum(axis=1).astype(float)), ('bout', bout_of(w).astype(float))): R[k].append(v)
    R = {k: np.concatenate(v) for k, v in R.items()}; R['half'] = ((R['month'] >= 3) & (R['month'] <= 8)).astype(np.int64); return R
EDGES = (6 * 60, 24 * 60); FINE = (0, 180, 360, 720, 1440, 10 ** 9); DEPTHS = ((2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 9), (10, 11), (12, 14), (15, 19), (20, 999))
def classes(R, which='since', edges=EDGES):
    """SHORT, MIDDLE, LONG (falling, by the notice in minutes), NOT FALLING (rising or steady); cases whose glass is not known are in none."""
    f = R['state'] == FALL; x = R[which]; return f & (x < edges[0]), f & (x >= edges[0]) & (x < edges[1]), f & (x >= edges[1]), (R['state'] == RISE) | (R['state'] == STEADY)
def depth_class(R): d = R['depth']; o = np.full(len(d), -1); [o.__setitem__((d >= a) & (d <= b), i) for i, (a, b) in enumerate(DEPTHS)]; return o
def fine_class(R, which='since'): x = R[which]; o = np.full(len(x), -1); [o.__setitem__((x >= a) & (x < b), i) for i, (a, b) in enumerate(zip(FINE[:-1], FINE[1:]))]; return o
def weights_months(nboot=None): rng = np.random.default_rng(SEED_M); return rng.multinomial(NY * 12, np.full(NY * 12, 1.0 / (NY * 12)), size=nboot or NBOOT).astype(float)
def weights_years(nboot=None): rng = np.random.default_rng(SEED_Y); return rng.multinomial(NY, np.full(NY, 1.0 / NY), size=nboot or NBOOT).astype(float)
def figures(R, Wm, Wy, val='w24', which='since', only=None, names=('D_LS', 'D_MS', 'D_LM', 'D_FN', 'E_LS', 'E_deep')):
    """The sheet's figures on the rows R (only: a mask of rows to use)."""
    S, M, L, N = classes(R, which); f = R['state'] == FALL; ok = np.ones(len(R['s']), dtype=bool) if only is None else only; v = R[val]; am = R['s'] * 12 + R['month']; o = {}
    if 'D_LS' in names: o['D_LS'] = V.diff(R, am, L & ok, S & ok, v, Wm, Wy)
    if 'D_MS' in names: o['D_MS'] = V.diff(R, am, M & ok, S & ok, v, Wm, Wy)
    if 'D_LM' in names: o['D_LM'] = V.diff(R, am, L & ok, M & ok, v, Wm, Wy)
    if 'D_FN' in names: o['D_FN'] = V.diff(R, am, f & ok, N & ok, v, Wm, Wy)
    if 'E_LS' in names: o['E_LS'] = V.diff(R, depth_class(R) * 12 + R['month'], L & ok, S & ok, v, Wm, Wy)
    if 'E_deep' in names: o['E_deep'] = V.diff(R, (R['s'] * 2 + R['half']) * 5 + fine_class(R, which), f & ok & (R['depth'] >= 12), f & ok & (R['depth'] <= 5), v, Wm, Wy)
    return o
def fm(F, d=2): return f"{F['v']:+.{d}f} (range {F['range'][0]:+.{d}f} to {F['range'][1]:+.{d}f}; means {F['e']:.{d}f} and {F['r']:.{d}f}; cases {F['n1']} and {F['n2']}; strata with weight {F['strata']})"

# ---------- made-up worlds: the real rain beside the glass of another year ----------
YEAR_MIN = 365 * 1440
def worlds(out, shifts=tuple(k for k in range(-10, 11) if k != 0), nboot=400):
    out('Made-up worlds: the real rain beside the glass of ANOTHER year (the same airfield, 365 k days later or earlier). The unshifted pairing is not reckoned here.')
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}")
    assert 0 not in shifts
    data = load_cache(out); C, used, kept = E.select(data); Wm = weights_months(nboot); Wy = weights_years(nboot); res = {'W0': [], 'W1': [], 'W2': []}
    for k in shifts:
        R = rows(data, C, used, kept, shift=k * YEAR_MIN); S, M, L, N = classes(R); f = R['state'] == FALL; base = R['w24'].copy()
        out(f"\n   shift {k:+d} years: cases with a glass {int((R['state'] != UNKNOWN).sum())} of {len(base)}; SHORT {int(S.sum())}, MIDDLE {int(M.sum())}, LONG {int(L.sum())}, NOT FALLING {int(N.sum())}")
        for w, add in (('W0', np.zeros(len(base))), ('W1', np.where(L, 2.0, 0.0)), ('W2', np.where(f, np.floor(0.25 * np.minimum(R['depth'], 20) + 0.5), 0.0))):
            R['w24'] = np.minimum(base + add, 24.0); F = figures(R, Wm, Wy, names=('D_LS', 'E_LS')); res[w].append((k, F))
            out(f"      {w}: D_LS {fm(F['D_LS'])}")
            out(f"          E_LS {fm(F['E_LS'])}")
        R['w24'] = base
    out('\nThe pass marks of the sheet')
    def verdict(name, ok, what): out(f"   {name}: {'PASSES' if ok else 'FAILS'}: {what}"); return ok
    hold = lambda F: F['range'][0] <= 0 <= F['range'][1]; clear_up = lambda F: F['v'] > 0 and F['range'][0] > 0; n = len(shifts); allok = True; J = {}
    d0 = [F['D_LS'] for _, F in res['W0']]; e0 = [F['E_LS'] for _, F in res['W0']]
    allok &= verdict('W0 D_LS', sum(map(hold, d0)) >= 17 and abs(np.mean([F['v'] for F in d0])) <= 0.15, f"the range holds nought in {sum(map(hold, d0))} of {n} (mark: 17); the mean of the values {np.mean([F['v'] for F in d0]):+.3f} (mark: within 0.15)")
    allok &= verdict('W0 E_LS', sum(map(hold, e0)) >= 17 and abs(np.mean([F['v'] for F in e0])) <= 0.20, f"the range holds nought in {sum(map(hold, e0))} of {n} (mark: 17); the mean of the values {np.mean([F['v'] for F in e0]):+.3f} (mark: within 0.20)")
    d1 = [F['D_LS'] for _, F in res['W1']]; e1 = [F['E_LS'] for _, F in res['W1']]; g = sum(1.7 <= F['v'] <= 2.1 and clear_up(F) for F in d1); h = sum(1.5 <= F['v'] <= 2.2 for F in e1)
    allok &= verdict('W1 D_LS', g >= 18, f"between 1.7 and 2.1 and clear in {g} of {n} (mark: 18); the values run from {min(F['v'] for F in d1):+.2f} to {max(F['v'] for F in d1):+.2f}")
    allok &= verdict('W1 E_LS', h >= 17, f"between 1.5 and 2.2 in {h} of {n} (mark: 17); the values run from {min(F['v'] for F in e1):+.2f} to {max(F['v'] for F in e1):+.2f}")
    d2 = [F['D_LS'] for _, F in res['W2']]; e2 = [F['E_LS'] for _, F in res['W2']]
    allok &= verdict('W2 D_LS', sum(map(clear_up, d2)) >= 18, f"above nought and clear in {sum(map(clear_up, d2))} of {n} (mark: 18); the values run from {min(F['v'] for F in d2):+.2f} to {max(F['v'] for F in d2):+.2f}")
    allok &= verdict('W2 E_LS', sum(map(hold, e2)) >= 16 and abs(np.mean([F['v'] for F in e2])) <= 0.25, f"the range holds nought in {sum(map(hold, e2))} of {n} (mark: 16); the mean of the values {np.mean([F['v'] for F in e2]):+.3f} (mark: within 0.25)")
    out(f"\nALL WORLDS {'PASS' if allok else 'DO NOT PASS'}")
    J = {w: [dict(shift=k, D_LS=F['D_LS'], E_LS=F['E_LS']) for k, F in res[w]] for w in res}; J['all_pass'] = bool(allok); return J

# ---------- the scoring ----------
FLOOR = 300; QNAME = {1: 'north', 2: 'east', 3: 'south', 4: 'west'}
def score(out, shift=0, nboot=None):
    hold = lambda F: F['range'][0] <= 0 <= F['range'][1]; up = lambda F: F['v'] > 0 and F['range'][0] > 0; down = lambda F: F['v'] < 0 and F['range'][1] < 0
    floor = lambda F: F['n1'] >= FLOOR and F['n2'] >= FLOOR
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}")
    data = load_cache(out); C, used, kept = E.select(data); Wm = weights_months(nboot); Wy = weights_years(nboot); R = rows(data, C, used, kept, shift=shift); S, M, L, N = classes(R); f = R['state'] == FALL; J = {}
    out(f"\n(1) The cases: {len(R['s'])} at {len(kept)} airfields; the glass falling at {int(f.sum())} (SHORT {int(S.sum())}, MIDDLE {int(M.sum())}, LONG {int(L.sum())}), not falling at {int(N.sum())}, not known at {int((R['state'] == UNKNOWN).sum())}; "
        f"of the falling, the search ended by the 72 hours at {int(R['open'][f].sum())}")
    F = figures(R, Wm, Wy); B = figures(R, Wm, Wy, val='bout', names=('D_LS',)); J['figures'] = F; J['B_LS'] = B['D_LS']
    out('\n(2) The figures (wet hours among the 24 after the onset; the first class less the second, within the strata; the two weighted means)')
    for k, lab in (('D_LS', 'LONG less SHORT, within airfield and calendar month'), ('D_MS', 'MIDDLE less SHORT'), ('D_LM', 'LONG less MIDDLE'), ('D_FN', 'FALLING less NOT FALLING'), ('E_LS', 'LONG less SHORT at equal depth (within depth and calendar month)'),
                   ('E_deep', 'falls of 12 hPa or more less falls of 2 to 5, at equal notice (within airfield, half-year and five classes of notice)')): out(f"   {k} ({lab}): {fm(F[k])}")
    out(f"   B_LS (the first bout, LONG less SHORT, within airfield and calendar month): {fm(B['D_LS'])}")
    halves = {h: figures(R, Wm, Wy, only=R['half'] == h, names=('D_LS',))['D_LS'] for h in (1, 0)}; quarters = {q: figures(R, Wm, Wy, only=R['q'] == q, names=('D_LS',))['D_LS'] for q in (1, 2, 3, 4)}
    fields = {st: V.diff(R, R['month'], L & (R['s'] == i), S & (R['s'] == i), R['w24'], Wm, Wy) for i, st in enumerate(kept)}
    R3 = rows(data, C, used, kept, shift=shift, rev=3); alt3 = figures(R3, Wm, Wy, names=('D_LS',))['D_LS']; alttop = figures(R, Wm, Wy, which='top', names=('D_LS',))['D_LS']
    J.update(halves={str(h): v for h, v in halves.items()}, quarters={QNAME[q]: v for q, v in quarters.items()}, fields=fields, alt3=alt3, alttop=alttop)
    out('\n(3) The lines')
    lines = {}
    def line(name, ok, what): lines[name] = bool(ok); out(f"   {name}: {'HELD' if ok else 'FAILED'}. {what}")
    line('L1', up(F['D_LS']), f"D_LS {fm(F['D_LS'])} (the line: above nought and clear)")
    line('L2', F['D_LS']['v'] >= 1.5, f"D_LS {F['D_LS']['v']:+.2f} (the line: 1.5 hours or more)")
    line('L3', up(F['D_MS']), f"D_MS {fm(F['D_MS'])} (the line: above nought and clear)")
    line('L4', up(F['D_LM']), f"D_LM {fm(F['D_LM'])} (the line: above nought and clear)")
    line('L5', up(F['D_FN']), f"D_FN {fm(F['D_FN'])} (the line: above nought and clear)")
    e = F['E_LS']; which6 = 'above nought and clear' if up(e) else ('below nought and clear' if down(e) else 'not clear'); lines['L6'] = which6
    out(f"   L6: {which6.upper()} (the chances were 0.40 above and clear, 0.25 below and clear, 0.35 not clear). E_LS {fm(e)}")
    line('L7', up(F['E_deep']), f"E_deep {fm(F['E_deep'])} (the line: above nought and clear)")
    line('L8', up(B['D_LS']), f"B_LS {fm(B['D_LS'])} (the line: above nought and clear)")
    line('L9', up(halves[1]) and up(halves[0]), f"April to September {fm(halves[1])}; October to March {fm(halves[0])} (the line: above nought and clear in each)")
    line('L10', all(quarters[q]['v'] > 0 for q in quarters) and all(floor(quarters[q]) for q in quarters), '; '.join(f"{QNAME[q]} {fm(quarters[q])}" for q in quarters) + f" (the line: the point value above nought in each of the four; the floor of {FLOOR} cases a class is {'met' if all(floor(quarters[q]) for q in quarters) else 'NOT met'} in each)")
    line('L11', all(fields[st]['v'] > 0 for st in kept), '; '.join(f"{NAME[st]} {fields[st]['v']:+.2f}" for st in kept) + ' (the line: above nought at each of the eleven)')
    line('L12', up(alt3) and up(alttop), f"with 3 hPa for 2: {fm(alt3)}; with the time since the top: {fm(alttop)} (the line: above nought and clear under both)")
    J['lines'] = lines; nh = sum(1 for k, v in lines.items() if v is True); out(f"\n   Held {nh} of the 11 lines with two outcomes; L6 came out '{lines['L6']}'.")
    out('\n(4) Printed beside, as the sheet promised (not scored)')
    fc = fine_class(R); labs = ['under 3 hours', '3 to under 6', '6 to under 12', '12 to under 24', '24 hours or more']; am = R['s'] * 12 + R['month']; beside = {}
    def plain(mask): w = R['w24'][mask]; b = R['bout'][mask]; return dict(n=int(mask.sum()), w24=float(w.mean()) if len(w) else float('nan'), bout=float(b.mean()) if len(b) else float('nan'), brief=float((w <= 2).mean()) if len(w) else float('nan'), long=float((w >= 12).mean()) if len(w) else float('nan'))
    out('   (a) Plain means, all cases of a class together: cases; mean wet hours of the 24; mean first bout; share with 2 wet hours or fewer; share with 12 or more')
    for lab, mask in [('NOT FALLING', N)] + [(f'falling, notice {labs[i]}', f & (fc == i)) for i in range(5)] + [('SHORT', S), ('MIDDLE', M), ('LONG', L)]:
        d = plain(mask); beside[lab] = d; out(f"      {lab:34s} {d['n']:6d}  {d['w24']:5.2f}  {d['bout']:5.2f}  {d['brief']:.3f}  {d['long']:.3f}")
    out('   (b) Each finer class of notice less the class under 3 hours, within airfield and calendar month')
    beside['steps'] = {}
    for i in range(1, 5): d = V.diff(R, am, f & (fc == i), f & (fc == 0), R['w24'], Wm, Wy); beside['steps'][labs[i]] = d; out(f"      {labs[i]:18s} {fm(d)}")
    out('   (c) Mean wet hours by class of notice (rows) and depth of the fall (columns: 2 or 3 hPa; 4 to 6; 7 to 11; 12 or more), plain, with cases')
    beside['table'] = {}
    for lab, mask in (('SHORT', S), ('MIDDLE', M), ('LONG', L)):
        cells = [(int((mask & (R['depth'] >= a) & (R['depth'] <= b)).sum()), float(R['w24'][mask & (R['depth'] >= a) & (R['depth'] <= b)].mean()) if (mask & (R['depth'] >= a) & (R['depth'] <= b)).any() else float('nan')) for a, b in ((2, 3), (4, 6), (7, 11), (12, 999))]
        beside['table'][lab] = cells; out(f"      {lab:7s} " + '; '.join(f"{m:5.2f} ({n})" for n, m in cells))
    out('   (d) D_LS apart: by half-year, by the quarter of the wind at the onset, by airfield (within calendar month), and for 2000 to 2012 and 2013 to 2025')
    for h, lab in ((1, 'April to September'), (0, 'October to March')): out(f"      {lab}: {fm(halves[h])}")
    for q in quarters: out(f"      wind in the {QNAME[q]}: {fm(quarters[q])}")
    for st in kept: out(f"      {NAME[st]:14s} {fm(fields[st])}")
    beside['periods'] = {}
    for lab, mask in (('2000 to 2012', R['year'] <= 12), ('2013 to 2025', R['year'] >= 13)): d = figures(R, Wm, Wy, only=mask, names=('D_LS',))['D_LS']; beside['periods'][lab] = d; out(f"      {lab}: {fm(d)}")
    out('   (e) D_LS on other onsets: after 3 dry hours, after 12, and on rain or drizzle only')
    beside['variants'] = {}
    for lab, kw in (('after 3 dry hours', dict(dry_hours=3)), ('after 12 dry hours', dict(dry_hours=12)), ('rain or drizzle only', dict(kind='rd'))):
        C2, used2, kept2 = E.select(data, **kw); R2 = rows(data, C2, used2, kept2, shift=shift); d = figures(R2, Wm, Wy, names=('D_LS',))['D_LS']; beside['variants'][lab] = d; out(f"      {lab} ({len(R2['s'])} cases at {len(kept2)} airfields): {fm(d)}")
    out('   (f) The RISING glass (no line): mean wet hours by the time since its sign, plain, with cases; and 24 hours or more less under 6 hours within airfield and calendar month')
    r = R['state'] == RISE; beside['rising'] = {}
    for i in range(5): d = plain(r & (fc == i)); beside['rising'][labs[i]] = d; out(f"      rising, since its sign {labs[i]:18s} {d['n']:6d}  {d['w24']:5.2f}")
    d = V.diff(R, am, r & (R['since'] >= EDGES[1]), r & (R['since'] < EDGES[0]), R['w24'], Wm, Wy); beside['rising']['long less short'] = d; out(f"      rising, 24 hours or more less under 6: {fm(d)}")
    J['beside'] = beside; return J

# ---------- small checks of the two functions on hand-made texts and series (run in every mode) ----------
def self_checks():
    res = []
    def chk(name, ok): res.append((name, bool(ok)))
    chk('Q group read', glass_of('EGLL 010050Z 25005KT 9999 FEW020 08/07 Q1019 NOSIG') == 1019)
    chk('Q group with = read', glass_of('EGLL 010050Z 25005KT 9999 FEW020 08/07 Q0987=') == 987)
    chk('no Q group', glass_of('EGLL 010050Z 25005KT 9999 FEW020 08/07 A3009') == -1)
    chk('Q after a trend not read', glass_of('EGLL 010050Z 25005KT 9999 FEW020 08/07 TEMPO Q1001') == -1)
    chk('slashes not read', glass_of('EGLL 010050Z 25005KT 9999 FEW020 08/07 Q////') == -1)
    chk('out of range not read', glass_of('EGLL 010050Z 25005KT 9999 08/07 Q0102') == -1)
    half = lambda vals: (np.arange(len(vals)) * 30, np.array(vals))
    tp, pp = half([1010, 1012, 1015, 1015, 1014, 1013, 1012, 1010]); chk('a plain fall: top at the later of two equal reports', notice_of(tp, pp, 210) == (FALL, 210 - 90, 5, 0, 60))
    tp, pp = half([1000] * 10); chk('steady inside the window is not known past the start of the record', notice_of(tp, pp, 270)[0] == UNKNOWN)
    tp, pp = half([1000] * 200); chk('steady for three days', notice_of(tp, pp, 199 * 30) == (STEADY, -1, 0, 0, -1))
    tp, pp = half([1005, 1004, 1003, 1002, 1003, 1004, 1005]); chk('a plain rise from the bottom', notice_of(tp, pp, 180) == (RISE, 90, 3, 0, 30))
    tp, pp = half([1020, 1016, 1016, 1017, 1017, 1016, 1015, 1015]); chk('a rise of one does not end the fall: the top is the first report', notice_of(tp, pp, 210)[0] == UNKNOWN)          # the record begins before the top is settled
    tp, pp = half([1010, 1020, 1016, 1016, 1017, 1017, 1016, 1015, 1015]); chk('a rise of one inside a fall is passed over', notice_of(tp, pp, 240) == (FALL, 240 - 30, 5, 0, 240 - 60))
    tp, pp = half([1010, 1020, 1016, 1018, 1018, 1016, 1015, 1015]); chk('a rise of two inside a fall begins a new fall', notice_of(tp, pp, 210) == (FALL, 210 - 120, 3, 0, 60))
    tp = np.array([0, 30, 60, 300, 330, 360]); pp = np.array([1010, 1020, 1019, 1016, 1015, 1014]); chk('a gap of four hours before the top is settled: not known', notice_of(tp, pp, 360)[0] == UNKNOWN)
    tp, pp = half([1020] + [1019] * 150 + [1017]); chk('the window ends the search (open); the fall began at the latest report at the top', notice_of(tp, pp, 151 * 30) == (FALL, 30, 2, 1, 0))
    tp, pp = half([1010, 1012, 1015, 1014, 1012]); chk('no report near the time: not known', notice_of(tp, pp, 120 + 90)[0] == UNKNOWN)
    tp, pp = half([1010, 1012, 1015, 1014, 1012]); chk('a report 30 minutes before the time serves', notice_of(tp, pp, 120 + 30) == (FALL, 90, 3, 0, 30))
    tp, pp = half([1010, 1016] + [1015] * 60 + [1014]); chk('a slow fall: the top long ago, the sign only now', notice_of(tp, pp, 62 * 30) == (FALL, 61 * 30, 2, 0, 0))
    w = np.zeros((6, 24), dtype=bool); w[1, 0] = True; w[2, [0, 1, 3, 4, 8]] = True; w[3, :] = True; w[4, [0, 3, 6, 9, 12, 15, 18, 21]] = True; w[5, 2] = True
    chk('bout: none, one hour, gaps of one forgiven and a gap of three ends it, wet throughout, never three dry in a row, a first wet hour after two dry', list(bout_of(w)) == [0, 1, 5, 24, 24, 3])
    return res

def count(out):
    out('Count mode: what the reports hold of pressure, and how long the glass had been falling at the onsets of rain. Nothing here says how long any rain lasted.')
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}")
    out('\n(1) The reports')
    data = read_real(out)
    out('\n(2) The pressure, airfield by airfield: the least and greatest; steps between successive reports with a pressure not more than 30 minutes apart; gaps')
    nwild = 0
    for st in STATIONS:
        tp, pp = series(data[st], screen=False); nwild += len(tp) - len(series(data[st])[0])
        if len(tp) < 2: out(f'   {st}: no pressure'); continue
        dt = np.diff(tp); dp = np.diff(pp); c = dt <= 30
        out(f"   {st}: {len(tp)} with a pressure, {int(pp.min())} to {int(pp.max())}; steps (reports not more than 30 minutes apart): nought {int((dp[c] == 0).sum())}, one {int((np.abs(dp[c]) == 1).sum())}, two {int((np.abs(dp[c]) == 2).sum())}, three or four {int(((np.abs(dp[c]) >= 3) & (np.abs(dp[c]) <= 4)).sum())}, five or more {int((np.abs(dp[c]) >= 5).sum())}; "
            f"gaps over 3 hours {int((dt > 180).sum())}, over 12 hours {int((dt > 720).sum())}")
        big = np.flatnonzero(c & (np.abs(dp) >= 5))
        spike = [k for k in big if k + 2 < len(pp) and tp[k + 2] - tp[k] <= 90 and abs(int(pp[k + 2]) - int(pp[k])) <= 1]
        out(f"        of the steps of five or more, {len(spike)} are a single report standing off both its neighbours (the report after it is back within one of the report before)")
    out(f'   single wild figures screened out in all (not used below): {nwild}')
    tp, pp = series(dict(t=np.arange(7) * 30, p=np.array([1010, 1010, 1061, 1011, 1011, 1005, 1011])), True); out(f"   check: the screen drops a single wild figure and keeps a step that lasts: {'passes' if list(pp) == [1010, 1010, 1011, 1011, 1005, 1011] or list(pp) == [1010, 1010, 1011, 1011, 1011] else 'FAILS'}")
    save_cache(data); out('   (the reports as read are saved in cache/data.npz for the other modes)')
    C, used, kept = E.select(data)
    out(f"\n(3) Onsets and cases as in east.py (an onset: a wet report after six dry hours; a case: an onset with reports through the next 24 hours). Kept airfields ({len(kept)}): " + ', '.join(NAME[s] for s in kept))
    for rev in (2, 3):
        R = notices(data, C, used, kept, rev=rev); n = len(R['t'])
        out(f"\n(4) The glass at the cases, a change counted from {rev} hectopascals: {n} cases; " + '; '.join(f"{SN[k]} {int((R['state'] == k).sum())} ({100 * (R['state'] == k).mean():.1f} in 100)" for k in range(4)))
        for i, st in enumerate(kept):
            m = R['s'] == i; out(f"   {NAME[st]:14s} cases {int(m.sum()):6d}: " + '; '.join(f"{SN[k]} {int((R['state'][m] == k).sum())}" for k in range(4)))
        out('   by year (all kept airfields): year, cases, not known')
        out('   ' + '; '.join(f"{Y0 + y} {int((R['year'] == y).sum())} {int(((R['year'] == y) & (R['state'] == UNKNOWN)).sum())}" for y in range(NY)))
        for state in (FALL, RISE):
            m = R['state'] == state; nt = R['notice'][m] / 60.0; dp = R['depth'][m]
            out(f"   {SN[state]} ({int(m.sum())}): hours since the turn: " + ', '.join(f"{int(q * 100)}th in 100: {np.percentile(nt, q * 100):.1f}" for q in (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95)) + f"; the search ended by the window: {int(R['open'][m].sum())}")
            edges = [0, 3, 6, 9, 12, 18, 24, 36, 48, 72.01]; out('      hours since the turn, cases: ' + '; '.join(f"{a:g} to {b:g}: {int(((nt >= a) & (nt < b)).sum())}" for a, b in zip(edges[:-1], edges[1:])))
            sn = R['since'][m] / 60.0
            out(f"      hours since the SIGN (the first report {rev} or more from the turn): " + ', '.join(f"{int(q * 100)}th in 100: {np.percentile(sn, q * 100):.1f}" for q in (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95)))
            out('      hours since the sign, cases: ' + f"nought: {int((sn == 0).sum())}; " + '; '.join(f"{a:g} to {b:g}: {int(((sn >= a) & (sn < b) & (sn > 0)).sum())}" for a, b in zip(edges[:-1], edges[1:])))
            out('      the change in hectopascals, cases: ' + '; '.join(f"{a}: {int((dp == a).sum())}" for a in range(rev, 8)) + f"; 8 to 11: {int(((dp >= 8) & (dp <= 11)).sum())}; 12 to 19: {int(((dp >= 12) & (dp <= 19)).sum())}; 20 or more: {int((dp >= 20).sum())}")
            if state == FALL:
                out('      falling cases by hours since the top (rows) and depth (columns: ' + f"{rev} or 3; 4 to 6; 7 to 11; 12 or more)")
                for a, b in ((0, 6), (6, 18), (18, 73)):
                    out(f"         {a:2d} to {b:2d} hours: " + '; '.join(str(int(((nt >= a) & (nt < b) & (dp >= lo) & (dp <= hi)).sum())) for lo, hi in ((rev, 3), (4, 6), (7, 11), (12, 999))))
                out('      falling cases by hours since the SIGN (rows) and depth (columns as above)')
                for a, b in ((0, 3), (3, 6), (6, 12), (12, 24), (24, 73)):
                    out(f"         {a:2d} to {b:2d} hours: " + '; '.join(str(int(((sn >= a) & (sn < b) & (dp >= lo) & (dp <= hi)).sum())) for lo, hi in ((rev, 3), (4, 6), (7, 11), (12, 999))))
                out('      falling cases by calendar month and hours since the SIGN (under 3; 3 to under 6; 6 to under 12; 12 to under 24; 24 or more):')
                for mo in range(12):
                    ms = m & (R['month'] == mo); x = R['since'][ms] / 60.0; out(f"         month {mo + 1:2d} " + ' '.join(f"{int(((x >= a) & (x < b)).sum()):6d}" for a, b in ((0, 3), (3, 6), (6, 12), (12, 24), (24, 73))))
                out('      falling cases by airfield and hours since the SIGN (the same five classes):')
                for i, st in enumerate(kept):
                    ms = m & (R['s'] == i); x = R['since'][ms] / 60.0; out(f"         {NAME[st]:14s} " + ' '.join(f"{int(((x >= a) & (x < b)).sum()):6d}" for a, b in ((0, 3), (3, 6), (6, 12), (12, 24), (24, 73))))
                out('      falling cases by airfield and class of notice (under 6 hours; 6 to under 18; 18 or more):')
                for i, st in enumerate(kept):
                    ms = m & (R['s'] == i); nts = R['notice'][ms] / 60.0; out(f"         {NAME[st]:14s} {int((nts < 6).sum()):6d} {int(((nts >= 6) & (nts < 18)).sum()):6d} {int((nts >= 18).sum()):6d}")
                out('      falling cases by calendar month and class of notice:')
                for mo in range(12):
                    ms = m & (R['month'] == mo); nts = R['notice'][ms] / 60.0; out(f"         month {mo + 1:2d} {int((nts < 6).sum()):6d} {int(((nts >= 6) & (nts < 18)).sum()):6d} {int((nts >= 18).sum()):6d}")

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    os.makedirs(B + 'out', exist_ok=True); lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    if mode == 'count':
        count(out); open(B + 'out/count.out', 'w').write('\n'.join(lines_) + '\n')
    elif mode == 'real':
        assert os.path.exists(B + 'SEALED-AT'), 'the sheet is not sealed: the real pairing is not reckoned'
        out('The real pairing: the rain beside the glass of its own hours. ' + open(B + 'SEALED-AT').read().strip() + ' is when the sheet was sealed.')
        J = score(out); open(B + 'out/real.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/real.json', 'w'), indent=1, default=float)
    elif mode == 'rehearse':
        k = int(sys.argv[2]); assert k != 0, 'a rehearsal is on the glass of another year'
        out(f'A DRESS REHEARSAL, not the real pairing: the rain beside the glass of {k:+d} years (365 days each) away.')
        J = score(out, shift=k * YEAR_MIN, nboot=400); open(B + 'out/rehearse.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/rehearse.json', 'w'), indent=1, default=float)
    elif mode == 'worlds':
        J = worlds(out); open(B + 'out/worlds.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/worlds.json', 'w'), indent=1)
    else: print('glass.py count | worlds | rehearse K | real'); sys.exit(2)
