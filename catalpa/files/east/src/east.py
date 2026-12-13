# east.py: "When the rain is from the east, it is for four-and-twenty hours, at least", scored as the sheet says (sheet/expectations-east.md, as mended).
# Written anew after the mend of the sheet, rule by rule from its words (the first version is kept as src/first-east.py).
#   east.py count        cases by airfield and year, the used years and kept stations; the wind is not counted          -> out/cases-by-year.out
#   east.py worlds [n]   the sheet's made-up worlds with their pass marks (n worlds each; the sheet's number is 1000)    -> out/worlds.out, worlds.json
#   east.py real         the reports of ~/seven/data/raw, scored (needs SEALED-AT)                                        -> out/real.out, real.json
# From ~/seven/src/seven.py come only the list of airfields, the span of years, the dates of summer time and the pattern of the time group.
import os, sys, csv, glob, json, re, datetime, multiprocessing
import numpy as np
H = os.path.expanduser; B = H('~/east/'); sys.path.insert(0, H('~/seven/src'))
import seven as S7
STATIONS = S7.STATIONS; Y0, Y1, NY, D0, NDAYS = S7.Y0, S7.Y1, S7.NY, S7.D0, S7.NDAYS; SEED_M, SEED_Y = 20261214, 20261215; NBOOT = 2000
QN = ['none', 'north', 'east', 'south', 'west']; NORTH, EAST, SOUTH, WEST = 1, 2, 3, 4; REST = [NORTH, SOUTH, WEST]
DATES = [D0 + datetime.timedelta(days=d) for d in range(NDAYS + 3)]; YEAR_OF = np.array([min(max(d.year - Y0, 0), NY - 1) for d in DATES]); MONTH_OF = np.array([d.month - 1 for d in DATES])
NAME = {'EGLL': 'Heathrow', 'EGKK': 'Gatwick', 'EGSS': 'Stansted', 'EGBB': 'Birmingham', 'EGNX': 'East Midlands', 'EGCC': 'Manchester', 'EGGP': 'Liverpool', 'EGNM': 'Leeds Bradford', 'EGNT': 'Newcastle', 'EGGD': 'Bristol', 'EGTE': 'Exeter', 'EGSH': 'Norwich', 'EGHI': 'Southampton'}

# ---------- the sheet's rules on one report ----------
TIMEG = re.compile(r'^\d{6}Z$'); WINDG = re.compile(r'^(\d{3}|VRB)(\d{2,3})(?:G\d{2,3})?KT$'); SIXD = re.compile(r'^\d{6}$')
FALLING = ('RA', 'DZ', 'SN', 'SG', 'PL', 'GR', 'GS', 'IC', 'UP'); NOGROUP, VRB = -1, -2
def parse(metar):
    """The text of a report -> (usable, direction, speed). Direction: degrees; NOGROUP (-1) if the token after the time group has not the form of a wind; VRB (-2).
    USABLE: the text not missing, no IEM_DS3505, no token of exactly two slashes, and an observation: the token after the time group (after AUTO or COR) is not NIL and not six digits."""
    if metar in ('', 'M') or 'IEM_DS3505' in metar: return False, NOGROUP, -1
    tok = metar.split()
    if '//' in tok: return False, NOGROUP, -1
    i = next((k for k, x in enumerate(tok) if TIMEG.match(x)), None)
    if i is None: return False, NOGROUP, -1          # no time group: it cannot be held to its own time
    j = i + 1
    while j < len(tok) and tok[j] in ('AUTO', 'COR'): j += 1
    nxt = tok[j] if j < len(tok) else ''
    if nxt.rstrip('=') == 'NIL' or SIXD.match(nxt): return False, NOGROUP, -1
    m = WINDG.match(nxt)
    if not m: return True, NOGROUP, -1
    return True, (VRB if m.group(1) == 'VRB' else int(m.group(1))), int(m.group(2))
def wet_of(wx, kinds=FALLING):
    """wxcodes -> wet: split on spaces, one leading + or - stripped, groups beginning VC, RE, DR or BL not counted, wet if a counted group contains any of the kinds."""
    if wx in ('', 'M'): return False
    for g in wx.split():
        if g[:1] in '+-': g = g[1:]
        if g.startswith(('VC', 'RE', 'DR', 'BL')): continue
        if any(k in g for k in kinds): return True
    return False
def quarter(deg):
    """NORTH above 315 or 001 to 045; EAST above 045 to 135; SOUTH above 135 to 225; WEST above 225 to 315; no quarter for VRB, 000, above 360, no group."""
    if deg <= 0 or deg > 360: return 0
    if deg > 315 or deg <= 45: return NORTH
    if deg <= 135: return EAST
    if deg <= 225: return SOUTH
    return WEST
QUARTER = np.array([quarter(d) for d in range(0, 1000)])
def quarters(deg): deg = np.asarray(deg); return np.where(deg > 0, QUARTER[np.clip(deg, 0, 999)], 0)

def read_real(out):
    """{station: dict(t universal minutes since 1 Jan 2000, wet / rd / ra (-1 unusable, 0 dry, 1 wet: falling water of every kind / rain or drizzle / groups with RA), deg, spd)}.
    The time is reckoned from the civil label (an hour less in summer time) and held to the Z group; rows of one station with one time are one report."""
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
                    usable, deg, spd = parse(metar); m = S7.ZG.search(metar); t = None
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
                    if usable and st == 'EGLL' and day in seen: usable = False          # Heathrow's 10 and 11 March 2015 (civil days), seen while looking at formats
                    v = (int(wet_of(wx)), int(wet_of(wx, ('RA', 'DZ'))), int(wet_of(wx, ('RA',))), deg, spd) if usable else (-1, -1, -1, NOGROUP, -1)
                    if t in rec:                                          # one report: wet if either is; the wind of the first that has one
                        o = rec[t]; rec[t] = v if o[0] < 0 else (o if v[0] < 0 else (max(o[0], v[0]), max(o[1], v[1]), max(o[2], v[2])) + ((o[3], o[4]) if o[3] != NOGROUP else (v[3], v[4])))
                    else: rec[t] = v
        assert nbad <= nall / 1000, (st, nbad, nall)
        ts = np.array(sorted(rec)); v = np.array([rec[t] for t in ts]); data[st] = dict(t=ts, wet=v[:, 0], rd=v[:, 1], ra=v[:, 2], deg=v[:, 3], spd=v[:, 4]); us = v[:, 0] >= 0
        out(f"   {st}: reports {len(ts)}; usable {int(us.sum())}; their time disagreed with their text {nbad}; of the usable: wet {int((v[:, 0] == 1).sum())}; a wind with a quarter {int((quarters(v[:, 3]) > 0)[us].sum())}, VRB {int((v[:, 3] == VRB)[us].sum())}, direction 000 {int((v[:, 3] == 0)[us].sum())}, no wind group {int((v[:, 3] == NOGROUP)[us].sum())}")
    return data

# ---------- onsets, cases, tables ----------
def cases(d, kind='wet', dry_hours=6, wind='onset', horizon=24, minspd=None):
    """The onsets of one station: arrays over the onsets that are CASES (t, quarter, deg, spd, wet[k], has[k] for the hours k = 1..horizon), and the counts of all onsets.
    ONSET: a usable wet report with at least 10 usable reports in the 360 minutes ending just before it (5 in 180, 20 in 720 for the reckonings beside), every one dry.
    Hour k: after t + 60(k - 1) up to and including t + 60k; wet if any usable report in it is wet. CASE: each of hours 1 to 24 holds a usable report and the 24 hold at least 40."""
    ok = d[kind] >= 0; tt = d['t'][ok]; ss = (d[kind][ok] == 1).astype(np.int64); dg = d['deg'][ok]; sp = d['spd'][ok]; cw = np.concatenate([[0], np.cumsum(ss)]); idx = np.flatnonzero(ss == 1)
    need = {3: 5, 6: 10, 12: 20}[dry_hours]; i0 = np.searchsorted(tt, tt[idx] - dry_hours * 60, 'left'); on = idx[((idx - i0) >= need) & ((cw[idx] - cw[i0]) == 0)]
    t0 = tt[on]; K = horizon; a = np.searchsorted(tt, t0[:, None] + 60 * np.arange(K)[None, :], 'right'); b = np.searchsorted(tt, t0[:, None] + 60 * (np.arange(K)[None, :] + 1), 'right')
    n = b - a; wet = (cw[b] - cw[a]) > 0; case = (n[:, :24] >= 1).all(axis=1) & (n[:, :24].sum(axis=1) >= 40)
    if wind == 'onset': wd, ws = dg[on], sp[on]
    else:                                                                 # the last usable report within the 60 minutes before the onset
        p = np.maximum(on - 1, 0); near = (on > 0) & (tt[p] >= t0 - 60); wd = np.where(near, dg[p], NOGROUP); ws = np.where(near, sp[p], -1)
    q = quarters(wd)
    if minspd is not None: q = np.where(ws >= minspd, q, 0)
    return dict(t=t0[case], q=q[case], deg=wd[case], spd=ws[case], wet=wet[case], has=(n[case] >= 1), n_onsets=int(len(on)), n_cases=int(case.sum()), on_t=t0, on_q=q, on_deg=wd)

def select(data, **kw):
    """Cases of every station (within the span of years), the used years (at least 30 cases, with or without a quarter), the kept stations (at least 10 used years)."""
    C = {}; used = {}
    for st, d in data.items():
        c = cases(d, **kw); day = np.clip(c['t'] // 1440, 0, NDAYS + 2); c['year'] = YEAR_OF[day]; c['month'] = MONTH_OF[day]; inspan = (c['t'] >= 0) & (c['t'] < NDAYS * 1440)
        for k in ('t', 'q', 'deg', 'spd', 'wet', 'has', 'year', 'month'): c[k] = c[k][inspan]
        used[st] = np.bincount(c['year'], minlength=NY) >= 30; C[st] = c
    kept = [st for st in C if used[st].sum() >= 10]
    return C, used, kept

def per_case(c):
    w = c['wet'][:, :24]; w24 = w.sum(axis=1); run = np.where(w.all(axis=1), 24, np.argmin(w, axis=1)); return w24, run, w[:, 23].astype(int)
def table(C, used, kept):
    """A[s, y, m, q, k] for the cases of the used years of the kept stations: k = 0 cases, 1 sum of w24, 2 sum of run, 3 sum of day, 4 cases with all 24 hours wet."""
    A = np.zeros((len(kept), NY, 12, 5, 5))
    for i, st in enumerate(kept):
        c = C[st]; sel = used[st][c['year']]; w24, run, day = (x[sel] for x in per_case(c))
        for k, val in enumerate((np.ones(len(w24)), w24, run, day, (w24 == 24).astype(int))): np.add.at(A[i, :, :, :, k], (c['year'][sel], c['month'][sel], c['q'][sel]), val)
    return A

# ---------- the figures ----------
def reduce(A, W, level):
    """The table summed into strata under the redrawing weights W [B, Y, 12] (None: as it stands). 'season': airfield and month of the year; 'place': airfield; 'all': no strata. -> [B, strata, 5, 5]"""
    if W is None: W = np.ones((1, NY, 12))
    if level == 'season': X = np.einsum('bym,symqk->bsmqk', W, A); return X.reshape(X.shape[0], -1, 5, 5)
    if level == 'place': return np.einsum('bym,symqk->bsqk', W, A)
    if level == 'all': return np.einsum('bym,symqk->bqk', W, A)[:, None]
    raise ValueError(level)
def contrast(X, q=EAST, rest=REST):
    """Quarter q against the quarters of rest: within each stratum the two means; combined with the weights n_q n_rest / (n_q + n_rest). Arrays over the redrawings."""
    e = X[:, :, q, :]; r = X[:, :, rest, :].sum(axis=2); ne, nr = e[..., 0], r[..., 0]; both = (ne > 0) & (nr > 0); wt = np.where(both, ne * nr / np.where(both, ne + nr, 1.0), 0.0); tot = wt.sum(axis=1); o = dict(strata=both.sum(axis=1))
    with np.errstate(divide='ignore', invalid='ignore'):
        for name, k in (('w', 1), ('run', 2), ('day', 3)): o[name + '_e'] = (wt * e[..., k] / np.where(ne > 0, ne, 1.0)).sum(axis=1) / tot; o[name + '_r'] = (wt * r[..., k] / np.where(nr > 0, nr, 1.0)).sum(axis=1) / tot
    return o
def contrast_month(A, W, q=EAST, rest=REST):
    """The same within airfield and calendar month (the 312 months apart). A month drawn twice counts twice: both counts double, so its weight doubles and its means stay."""
    e = A[:, :, :, q, :]; r = A[:, :, :, rest, :].sum(axis=3); ne, nr = e[..., 0], r[..., 0]; both = (ne > 0) & (nr > 0); wt = np.where(both, ne * nr / np.where(both, ne + nr, 1.0), 0.0)
    if W is None: W = np.ones((1, NY, 12))
    tot = np.einsum('bym,ym->b', W, wt.sum(axis=0)); o = dict(strata=np.array([int(both.sum())]))
    with np.errstate(divide='ignore', invalid='ignore'):
        for name, k in (('w', 1), ('run', 2), ('day', 3)):
            o[name + '_e'] = np.einsum('bym,ym->b', W, (wt * e[..., k] / np.where(ne > 0, ne, 1.0)).sum(axis=0)) / tot; o[name + '_r'] = np.einsum('bym,ym->b', W, (wt * r[..., k] / np.where(nr > 0, nr, 1.0)).sum(axis=0)) / tot
    return o
def weights_months(seed=SEED_M, nboot=None): rng = np.random.default_rng(seed); return rng.multinomial(NY * 12, np.full(NY * 12, 1.0 / (NY * 12)), size=nboot or NBOOT).astype(float).reshape(-1, NY, 12)
def weights_years(seed=SEED_Y, nboot=None): rng = np.random.default_rng(seed); return np.repeat(rng.multinomial(NY, np.full(NY, 1.0 / NY), size=nboot or NBOOT).astype(float)[:, :, None], 12, axis=2)
def r95(x): x = np.asarray(x, float); x = x[np.isfinite(x)]; return (float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))) if len(x) else (float('nan'), float('nan'))
def pack(f, m, y, key, ratio=False):
    """A figure with its two ranges (by months, by years) and the wider of the two (the one whose ends lie farther apart), which the lines use."""
    op = (lambda a, b: a / b) if ratio else (lambda a, b: a - b); rm = r95(op(m[key + '_e'], m[key + '_r'])); ry = r95(op(y[key + '_e'], y[key + '_r']))
    return dict(v=float(op(f[key + '_e'], f[key + '_r'])[0]), e=float(f[key + '_e'][0]), r=float(f[key + '_r'][0]), months=rm, years=ry, range=rm if not (ry[1] - ry[0]) > (rm[1] - rm[0]) else ry, strata=int(f['strata'][0]))
def holds(P, x=0.0): return P['range'][0] <= x <= P['range'][1]
def clear_above(P): return P['v'] > 0 and P['range'][0] > 0

def measures(A, Wm, Wy, extra=True):
    """The figures of the sheet. D, Q, Run_D, Day_D within airfield and month of the year; D_place; D_month; D_all (pooled, for the made-up worlds); D_ES, D_EW, D_EN."""
    M = dict(n=[float(A[:, :, :, q, 0].sum()) for q in range(5)], full=[float(A[:, :, :, q, 4].sum()) for q in range(5)])
    X = {lev: [reduce(A, W, lev) for W in (None, Wm, Wy)] for lev in (('season', 'place', 'all') if extra else ('season',))}
    ne = A[:, :, :, EAST, 0]; nr = A[:, :, :, REST, 0].sum(axis=3); carry = (ne.sum(axis=1) > 0) & (nr.sum(axis=1) > 0); yrs = (ne > 0).sum(axis=1)[carry]          # per stratum (airfield, month of the year) that carries weight: the years with an east case
    M['east_years'] = float(np.median(yrs)) if len(yrs) else float('nan'); M['east_years_low'] = float(np.percentile(yrs, 10)) if len(yrs) else float('nan')
    c3 = [contrast(x) for x in X['season']]; M['D'] = pack(*c3, 'w'); M['Q'] = pack(*c3, 'w', ratio=True); M['Run_D'] = pack(*c3, 'run'); M['Day_D'] = pack(*c3, 'day')
    if extra:
        M['D_place'] = pack(*[contrast(x) for x in X['place']], 'w'); M['D_all'] = pack(*[contrast(x) for x in X['all']], 'w'); M['D_month'] = pack(*[contrast_month(A, W) for W in (None, Wm, Wy)], 'w')
        for nm, q in (('D_ES', SOUTH), ('D_EW', WEST), ('D_EN', NORTH)): M[nm] = pack(*[contrast(x, EAST, [q]) for x in X['season']], 'w')
    return M

def reading(P, least, more, fewer, same):
    lo, hi = P['range']
    if not (lo <= 0 <= hi): return more if P['v'] > 0 else fewer
    return same if (lo >= -least and hi <= least) else 'these reports cannot tell'
def fmt(P, d=2, sign=True):
    s = '+' if sign else ''; return f"{P['v']:{s}.{d}f} (range {P['range'][0]:{s}.{d}f} to {P['range'][1]:{s}.{d}f}; by months {P['months'][0]:{s}.{d}f} to {P['months'][1]:{s}.{d}f}, by years {P['years'][0]:{s}.{d}f} to {P['years'][1]:{s}.{d}f})"

def lines_of(M, out=None, J=None):
    """The five lines, from the figures. Returns {line: held}."""
    L = dict(E2=clear_above(M['D']), E3=M['Q']['v'] >= 1.25, E4=clear_above(M['Run_D']), E5=clear_above(M['Day_D']), E6=all(M[k]['v'] > 0 for k in ('D_ES', 'D_EW', 'D_EN')))
    if out:
        what = dict(E2=f"D = {fmt(M['D'])} (the line: above nought, and the lower end of the range above nought)", E3=f"Q = {M['Q']['v']:.3f} (the line: at least 1.25)", E4=f"Run_D = {fmt(M['Run_D'])} (the line: above nought, the lower end above nought)",
                    E5=f"Day_D = {fmt(M['Day_D'], 3)} (the line: above nought, the lower end above nought)", E6='; '.join(f"{k} = {M[k]['v']:+.2f}" for k in ('D_ES', 'D_EW', 'D_EN')) + ' (the line: all three above nought)')
        for k in ('E2', 'E3', 'E4', 'E5', 'E6'): out(f"     {k}: {'HELD' if L[k] else 'FAILED'}. {what[k]}")
    return L

def score(data, out, Wm=None, Wy=None, beside=True):
    Wm = weights_months() if Wm is None else Wm; Wy = weights_years() if Wy is None else Wy; C, used, kept = select(data); J = {}
    out(f"   kept stations ({len(kept)} of {len(data)}): " + ', '.join(f"{st} ({int(used[st].sum())} years, {int(used[st][C[st]['year']].sum())} cases)" for st in kept) + ('; not kept: ' + ', '.join(st for st in data if st not in kept) if len(kept) < len(data) else ''))
    J['kept'] = {st: int(used[st].sum()) for st in kept}; A = table(C, used, kept); n = [int(A[:, :, :, q, 0].sum()) for q in range(5)]; ncase = sum(n)
    kinds = {'VRB': 0, 'direction 000': 0, 'no wind group': 0, 'above 360': 0}; non = 0; onk = dict(kinds)
    for st in kept:
        c = C[st]; sel = used[st][c['year']] & (c['q'] == 0); dg = c['deg'][sel]; kinds['VRB'] += int((dg == VRB).sum()); kinds['direction 000'] += int((dg == 0).sum()); kinds['no wind group'] += int((dg == NOGROUP).sum()); kinds['above 360'] += int((dg > 360).sum())
        non += c['n_onsets']; dg = c['on_deg'][c['on_q'] == 0]; onk['VRB'] += int((dg == VRB).sum()); onk['direction 000'] += int((dg == 0).sum()); onk['no wind group'] += int((dg == NOGROUP).sum()); onk['above 360'] += int((dg > 360).sum())
    out(f"   onsets at the kept stations {non}, of them with no quarter {sum(onk.values())} ({', '.join(f'{k} {v}' for k, v in onk.items())})")
    out(f"   cases (used years of kept stations): {ncase}; by the onset's quarter: north {n[1]}, east {n[2]}, south {n[3]}, west {n[4]}; with no quarter, set aside from the lines {n[0]} ({', '.join(f'{k} {v}' for k, v in kinds.items())})")
    J.update(ncase=ncase, by_quarter=dict(zip(QN, n)), no_quarter_cases=kinds, onsets=non, no_quarter_onsets=onk)
    east_by = {st: int(A[i, :, :, EAST, 0].sum()) for i, st in enumerate(kept)}; n30 = sum(v >= 30 for v in east_by.values()); J['east_by_station'] = east_by; J['floor'] = bool(n[EAST] >= 500 and n30 >= 6)
    out(f"   the floor: east cases {n[EAST]} (at least 500 wanted); airfields with 30 east cases or more {n30} (at least 6 wanted): " + ('met' if J['floor'] else 'NOT MET: by the sheet the lines are not scored and the page gives counts only'))
    if not J['floor']: return J
    M = measures(A, Wm, Wy); J['M'] = M; full = M['full']
    out(f"   to the letter (printed, not scored): east cases with all 24 hours wet {int(full[EAST])} of {n[EAST]} ({full[EAST] / n[EAST]:.4f}); the rest {int(sum(full[q] for q in REST))} of {sum(n[q] for q in REST)} ({sum(full[q] for q in REST) / sum(n[q] for q in REST):.4f})")
    out(f"   wet hours of the next 24, within airfield and month of the year ({M['D']['strata']} of {len(kept) * 12} strata carry weight): east {M['D']['e']:.2f}, the rest {M['D']['r']:.2f}; D = {fmt(M['D'])}; Q = {fmt(M['Q'], 3, False)}")
    out(f"   in the median stratum the east cases come from {M['east_years']:.0f} of the 26 years (in the lowest tenth of strata, from {M['east_years_low']:.0f} or fewer); the made-up worlds V1 and V4a to V4c show how the ranges do at such counts")
    out(f"   the first run of wet hours: east {M['Run_D']['e']:.2f}, the rest {M['Run_D']['r']:.2f}; Run_D = {fmt(M['Run_D'])}")
    out(f"   hour 24 wet: east {M['Day_D']['e']:.3f}, the rest {M['Day_D']['r']:.3f}; Day_D = {fmt(M['Day_D'], 3)}")
    out(f"   within airfield only: east {M['D_place']['e']:.2f}, the rest {M['D_place']['r']:.2f}; D_place = {fmt(M['D_place'])}")
    out(f"   within airfield and calendar month ({M['D_month']['strata']} strata carry weight): east {M['D_month']['e']:.2f}, the rest {M['D_month']['r']:.2f}; D_month = {fmt(M['D_month'])}")
    out(f"   the east against each quarter alone: " + '; '.join(f"{k} = {fmt(M[k])}" for k in ('D_ES', 'D_EW', 'D_EN')))
    out('   THE LINES:'); J['lines'] = lines_of(M, out)
    out('   THE READING, by the sheet\'s rules:'); R = {}
    R['E2'] = reading(M['D'], 0.5, 'more wet hours in the next 24', 'fewer wet hours in the next 24', 'no more and no fewer'); R['E4'] = reading(M['Run_D'], 0.5, 'the rain that began went on longer', 'the rain that began was sooner over', 'no longer and no shorter'); R['E5'] = reading(M['Day_D'], 0.03, 'more often wet a day later', 'less often wet a day later', 'no more and no less often')
    cl = lambda k: not holds(M[k]); out(f"     E2: {R['E2']}; E4: {R['E4']}; E5: {R['E5']}")
    if cl('D_place') and not cl('D'): out('     D_place is clear and D is not: "more wet hours, but no more than other rain of the same season"' if M['D_place']['v'] > 0 else '     D_place is clear (below nought) and D is not')
    if cl('D') and not cl('D_month'): out('     D is clear and D_month is not: "more than other rain of the same season, but no more than other rain of the same month: the east wind marks the long wet spells; it does not lengthen the rain inside them"' if M['D']['v'] > 0 else '     D is clear (below nought) and D_month is not')
    if J['lines']['E2'] and not J['lines']['E4']: out('     E2 holds and E4 does not: "the east wind brought a wetter day, not shown to be a longer rain"')
    if J['lines']['E4'] and not J['lines']['E2']: out('     E4 holds and E2 does not: "a longer first rain, not shown to be a wetter day"')
    three = [(k, nm) for k, nm in (('D_ES', 'south'), ('D_EW', 'west'), ('D_EN', 'north'))]
    if J['lines']['E6']: unclear = [nm for k, nm in three if holds(M[k])]; out('     E6: "the east is the quarter of the longest rain"' if not unclear else f"     E6: \"the east comes out longest, and cannot be told apart from the {' or the '.join(unclear)}\"")
    else: out('     E6: beaten by ' + '; '.join(f"the {nm} ({fmt(M[k])})" for k, nm in three if M[k]['v'] <= 0))
    J['reading'] = R
    if beside:
        out('   PRINTED BESIDE (these score nothing):'); Bs = {}; J['beside'] = Bs
        parts = {k: [] for k in ('w24', 'run', 'q', 'deg')}
        for st in kept:
            c = C[st]; sel = used[st][c['year']]; w24, rn, dy = per_case(c); parts['w24'].append(w24[sel]); parts['run'].append(rn[sel]); parts['q'].append(c['q'][sel]); parts['deg'].append(c['deg'][sel])
        allc = {k: np.concatenate(v) for k, v in parts.items()}
        for lab, m in (('east', allc['q'] == EAST), ('the rest', (allc['q'] > 0) & (allc['q'] != EAST))):
            w, rn = allc['w24'][m], allc['run'][m]; Bs['spread ' + lab] = dict(n=int(m.sum()), mean_w24=float(w.mean()), median_w24=float(np.median(w)), median_run=float(np.median(rn)), none=float((w == 0).mean()), twelve=float((w >= 12).mean()))
            out(f"     {lab} ({int(m.sum())} cases, all together): mean of w24 {w.mean():.2f}, median {np.median(w):.0f}; median of run {np.median(rn):.0f}; no wet hour among the 24: {(w == 0).mean():.3f}; 12 wet hours or more: {(w >= 12).mean():.3f}")
        C3, u3, k3 = select(data, horizon=36); cur = {}
        for lab, sel in (('east', lambda q: q == EAST), ('rest', lambda q: (q > 0) & (q != EAST))):
            tot = np.zeros(36); den = np.zeros(36)
            for st in k3: c = C3[st]; m = sel(c['q']) & u3[st][c['year']]; tot += (c['wet'][m] & c['has'][m]).sum(axis=0); den += c['has'][m].sum(axis=0)
            cur[lab] = (tot / den).tolist(); cur[lab + '_n'] = den.tolist()
        out('     the curve: the share of cases whose hour k is wet, k = 1 to 36 (of the cases whose hour k holds a usable report): east ' + ' '.join(f'{x:.2f}' for x in cur['east'])); out('       the rest ' + ' '.join(f'{x:.2f}' for x in cur['rest'])); Bs['curve'] = cur
        for lab, kw in (('the wind of the last usable report within the 60 minutes before the onset', dict(wind='before')), ('a dry stretch of 3 hours (at least 5 usable reports)', dict(dry_hours=3)), ('a dry stretch of 12 hours (at least 20)', dict(dry_hours=12)), ('onsets under 4 knots set aside', dict(minspd=4)), ('wet as rain or drizzle only', dict(kind='rd')), ('wet as groups containing RA only', dict(kind='ra'))):
            C2, u2, k2 = select(data, **kw); M2 = measures(table(C2, u2, k2), Wm, Wy); L2 = lines_of(M2); Bs[lab] = dict(M=M2, lines=L2)
            out(f"     {lab}: east cases {int(M2['n'][EAST])} of {int(sum(M2['n'][1:]))}; D = {fmt(M2['D'])}; Q = {M2['Q']['v']:.3f}; Run_D = {M2['Run_D']['v']:+.2f} (from {M2['Run_D']['range'][0]:+.2f}); Day_D = {M2['Day_D']['v']:+.3f} (from {M2['Day_D']['range'][0]:+.3f}); " + ', '.join(f"{k} {M2[k]['v']:+.2f}" for k in ('D_ES', 'D_EW', 'D_EN')) + '; lines held: ' + (' '.join(k for k in L2 if L2[k]) or 'none'))
        ok = allc['deg'] > 0; p8 = (((allc['deg'][ok] % 360) + 22.5) // 45).astype(int) % 8; w = allc['w24'][ok]; PT = ('N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'); Bs['points'] = {nm: (int((p8 == k).sum()), float(w[p8 == k].mean()) if (p8 == k).any() else float('nan')) for k, nm in enumerate(PT)}
        out('     the eight points (cases; mean of w24, all together; the counts are not comparable: five tens and four tens in turn): ' + '; '.join(f"{nm} {Bs['points'][nm][0]}, {Bs['points'][nm][1]:.2f}" for nm in PT))
        for lab, months in (('April to September', list(range(3, 9))), ('October to March', [0, 1, 2, 9, 10, 11])):
            Am = np.zeros_like(A); Am[:, :, months] = A[:, :, months]; Mm = measures(Am, Wm, Wy); Bs[lab] = Mm; out(f"     {lab}: east cases {int(Mm['n'][EAST])} of {int(sum(Mm['n'][1:]))}; D = {fmt(Mm['D'])}; Q = {Mm['Q']['v']:.3f}; Run_D = {Mm['Run_D']['v']:+.2f} (from {Mm['Run_D']['range'][0]:+.2f}); Day_D = {Mm['Day_D']['v']:+.3f}")
        for i, st in enumerate(kept):
            Ms = measures(A[i:i + 1], Wm, Wy); Bs[st] = Ms; out(f"     {NAME[st]:15s} east cases {int(Ms['n'][EAST])} of {int(sum(Ms['n'][1:]))} with a quarter ({Ms['n'][EAST] / sum(Ms['n'][1:]):.3f}); D_place = {fmt(Ms['D_place'])}")
    return J

# ---------- made-up worlds: rain in spells, chance drawn spell by spell ----------
T_ALL = np.sort(np.concatenate([np.arange(NDAYS * 24) * 60 + 20, np.arange(NDAYS * 24) * 60 + 50])); DAY_ALL = np.clip(T_ALL // 1440, 0, NDAYS - 1); NBLOCK = NDAYS * 2; BLOCK_ALL = T_ALL // 720
P0 = np.array([0.20, 0.15, 0.30, 0.35]); DEG4 = np.array([360, 90, 180, 270]); RATE = 0.6                # north, east, south, west; spells a day
def more_east(p_east): p = P0 * (1 - p_east) / (1 - P0[1]); p[1] = p_east; return p
def wet_from_spells(starts, lengths):
    diff = np.zeros(len(T_ALL) + 1); ia = np.searchsorted(T_ALL, starts, 'left'); ie = np.searchsorted(T_ALL, starts + lengths, 'left'); np.add.at(diff, ia, 1); np.add.at(diff, ie, -1); return (np.cumsum(diff[:-1]) > 0).astype(np.int64)
def wrap(s, deg): return dict(t=T_ALL.copy(), wet=s, rd=s.copy(), ra=s.copy(), deg=deg.astype(np.int64), spd=np.full(len(T_ALL), 10, dtype=np.int64))
def world(kind, seed, nst=6):
    """V1 nothing there; V2 places and seasons; V3 / V3b east spells 2 / 1.4 times as long; V4a V4b V4c weather in runs of days (mean 5, 12, 40); V6 wet months with their own wind."""
    rng = np.random.default_rng(seed); data = {}
    if kind.startswith('V4'):
        mean_run = {'V4a': 5, 'V4b': 12, 'V4c': 40}[kind]; flip = rng.random(NDAYS) < 1.0 / mean_run; flip[0] = False; chg = np.cumsum(flip); state = (chg + rng.integers(2)) % 2
        und = np.flatnonzero(state == 1); nsp = rng.poisson(2 * RATE, len(und)); st0 = np.repeat(und, nsp) * 1440 + rng.random(nsp.sum()) * 1440; ln0 = rng.exponential(180, nsp.sum())
        deg_all = DEG4[rng.choice(4, size=chg.max() + 1, p=P0)[chg[DAY_ALL]]]                                # one wind for all stations, a new quarter with every run
        for i in range(nst): data[STATIONS[i]] = wrap(wet_from_spells(st0 + 60 * i, ln0), deg_all)
        return data
    month_day = MONTH_OF[:NDAYS]; winter_day = (month_day <= 2) | (month_day >= 9); ym_day = YEAR_OF[:NDAYS] * 12 + month_day
    wetmonth = rng.random(NY * 12) < 1 / 3 if kind == 'V6' else None
    for i in range(nst):
        wetter = kind == 'V2' and i < 2; p = more_east(0.45) if wetter else P0; qb = rng.choice(4, size=NBLOCK, p=p); bday = np.arange(NBLOCK) // 2
        if kind == 'V2': qb = np.where(winter_day[bday] & (rng.random(NBLOCK) < 0.25), 1, qb)                # from October to March a quarter of the half-day runs are turned to the east
        if kind == 'V6': qb = np.where(wetmonth[ym_day[bday]], rng.choice(4, size=NBLOCK, p=more_east(0.45)), qb)
        deg = DEG4[qb][BLOCK_ALL]; nsp = rng.poisson(RATE * NDAYS); st = np.sort(rng.random(nsp) * NDAYS * 1440); sday = np.clip((st // 1440).astype(int), 0, NDAYS - 1); mean = np.full(nsp, 180.0)
        if kind == 'V2': mean = np.where(winter_day[sday], 270.0, 180.0) * (1.6 if wetter else 1.0)
        if kind in ('V3', 'V3b'): mean = np.where(deg[np.clip(np.searchsorted(T_ALL, st, 'left'), 0, len(T_ALL) - 1)] == 90, 180.0 * (2.0 if kind == 'V3' else 1.4), 180.0)
        if kind == 'V6': mean = np.where(wetmonth[ym_day[sday]], 360.0, 180.0)
        data[STATIONS[i]] = wrap(wet_from_spells(st, rng.exponential(mean)), deg)
    return data
def world_v5():
    days = np.arange(0, NDAYS, 2); st = days * 1440 + 9 * 60 + 20; s = wet_from_spells(st.astype(float), np.full(len(st), 181.0)); dom = np.array([(D0 + datetime.timedelta(days=int(d))).day for d in range(NDAYS)]); deg = np.where(dom[DAY_ALL] % 2 == 1, 90, 270)
    return {STATIONS[i]: wrap(s.copy(), deg) for i in range(6)}, days, dom

WM_W = WY_W = None
def one_world(job):
    """One made-up world -> the few numbers the pass marks need."""
    kind, seed, truth = job; C, u, k = select(world(kind, seed)); A = table(C, u, k); M = measures(A, WM_W, WY_W); L = lines_of(M); r = dict(lines=L)
    for key in ('D', 'Run_D', 'Day_D', 'D_place', 'D_month', 'D_all'):
        P = M[key]; r[key] = dict(holds=holds(P), above=clear_above(P), lo=P['range'][0] > 0, hi=P['range'][1] < 0, m=P['months'][0] <= 0 <= P['months'][1], y=P['years'][0] <= 0 <= P['years'][1], width=P['range'][1] - P['range'][0], v=P['v'])
    r['e6clear'] = all(clear_above(M[x]) for x in ('D_ES', 'D_EW', 'D_EN')); r['east_years'] = M['east_years']
    if truth: r['truth'] = {key: (holds(M[key], truth[key]), M[key]['range'][0] > truth[key], M[key]['range'][1] < truth[key]) for key in ('D', 'Q', 'Run_D')}
    return r
def truth_part(seed): C, u, k = select(world('V3', seed)); return table(C, u, k).sum(axis=1, keepdims=True)

def v5_texts():
    """Hand-made report texts, each with the answer the sheet's words give: (text, usable, quarter or kind)."""
    T = [('EGLL 010920Z 04005KT 9999 FEW020 10/08 Q1012', True, 'north'), ('EGLL 010920Z 04505KT 9999', True, 'north'), ('EGLL 010920Z 05005KT 9999', True, 'east'), ('EGLL 010920Z 13005KT 9999', True, 'east'), ('EGLL 010920Z 13505KT 9999', True, 'east'),
         ('EGLL 010920Z 14005KT 9999', True, 'south'), ('EGLL 010920Z 22505KT 9999', True, 'south'), ('EGLL 010920Z 23005KT 9999', True, 'west'), ('EGLL 010920Z 31505KT 9999', True, 'west'), ('EGLL 010920Z 32005KT 9999', True, 'north'),
         ('EGLL 010920Z 36005KT 9999', True, 'north'), ('EGLL 010920Z 01005KT 9999', True, 'north'), ('EGLL 010920Z VRB03KT 9999', True, 'VRB'), ('EGLL 010920Z 00000KT 9999', True, 'calm'), ('EGLL 010920Z /////KT 9999', True, 'no group'),
         ('EGLL 010920Z 27015G25KT 9999', True, 'west'), ('EGLL 010920Z AUTO 09010KT 9999', True, 'east'), ('COR EGLL 010920Z 18010KT 9999', True, 'south'), ('EGLL 010920Z COR 18010KT 9999', True, 'south'), ('METAR EGLL 010920Z 09010KT 240V300 9999', True, 'east'),
         ('EGLL 010920Z 9999 FEW020 10/08 Q1012 TEMPO 09015KT', True, 'no group'), ('EGLL 010920Z 9999 BECMG 24015KT', True, 'no group'), ('EGLL 010920Z NIL', False, None), ('EGLL 010920Z NIL=', False, None), ('EGLL 010500Z 010615 09010KT 9999 SCT020', False, None),
         ('EGLL 010920Z 09010KT 9999 // FEW020', False, None), ('EGLL 010920Z 09010KT IEM_DS3505', False, None), ('M', False, None), ('EGLL 09010KT 9999', False, None), ('EGLL 010920Z 090100KT 9999', True, 'east'), ('EGLL 010920Z 37005KT 9999', True, 'no group')]
    bad = []
    for text, us, want in T:
        u, deg, spd = parse(text); got = None if not u else ('VRB' if deg == VRB else 'calm' if deg == 0 else 'no group' if (deg == NOGROUP or deg > 360) else QN[quarter(deg)])
        if u != us or got != want: bad.append((text, u, got, want))
    W = [('RA', 1), ('-RA', 1), ('+SHRA', 1), ('DZ', 1), ('SN', 1), ('-SN', 1), ('RASN', 1), ('VCSH', 0), ('VCRA', 0), ('RERA', 0), ('BLSN', 0), ('DRSN', 0), ('BR', 0), ('FG', 0), ('', 0), ('M', 0), ('BR -DZ', 1), ('VCSH BR', 0), ('GR', 1), ('UP', 1), ('TS', 0), ('FZFG', 0), ('HZ', 0), ('SHGS', 1), ('PL', 1), ('SG', 1), ('IC', 1), ('TSRA', 1), ('-FZDZ', 1)]
    for wx, want in W:
        if int(wet_of(wx)) != want: bad.append((wx, int(wet_of(wx)), want))
    for wx, rd, ra in (('SN', 0, 0), ('DZ', 1, 0), ('RADZ', 1, 1), ('-SHRA', 1, 1), ('GR', 0, 0), ('RASN', 1, 1)):
        if int(wet_of(wx, ('RA', 'DZ'))) != rd or int(wet_of(wx, ('RA',))) != ra: bad.append((wx, 'rd/ra'))
    return len(T) + len(W) + 6, bad
def v5_stretches():
    """Hand-made stretches of reports at 20 and 50 past, each on days of its own, with the answer the sheet's words give."""
    n = 40 * 48; t = np.arange(n) * 30 + 20; wet = np.zeros(n, dtype=np.int64); deg = np.full(n, 90, dtype=np.int64); res = []
    def at(day, hh, mm): return (day * 1440 + hh * 60 + mm - 20) // 30
    def run(d): c = cases(d); return c
    # a: wet 09:20 only; wet again at 14:50 (5 h 30 after: not an onset) -- and, on another day, 6 h 30 after (an onset)
    wet[at(2, 9, 20)] = 1; wet[at(2, 14, 50)] = 1; wet[at(5, 9, 20)] = 1; wet[at(5, 15, 50)] = 1
    # b: an onset with 9 usable reports before it (three of the twelve made unusable): not an onset
    wet[at(8, 9, 20)] = 1; wet[[at(8, 5, 20), at(8, 6, 20), at(8, 7, 20)]] = -1
    # c: a case with one empty hour (both reports of hour 7 unusable): not a case
    wet[at(11, 9, 20)] = 1; wet[[at(11, 15, 50), at(11, 16, 20)]] = -1
    # d: 39 reports in the 24 hours (nine hours with one report), then on another day 40 (eight hours with one)
    wet[at(14, 9, 20)] = 1; wet[[at(14, 9 + k, 50) for k in range(1, 10)]] = -1; wet[at(17, 9, 20)] = 1; wet[[at(17, 9 + k, 50) for k in range(1, 9)]] = -1
    # e: a spell of 30 hours
    wet[at(20, 9, 20):at(20, 9, 20) + 61] = 1
    # f: two hours, a gap of three, two more
    i = at(24, 9, 20); wet[i:i + 5] = 1; wet[i + 11:i + 15] = 1
    # g: the quarter is the onset report's own, and beside it the last report's within the hour before; a slow wind
    i = at(28, 9, 20); wet[i] = 1; deg[i] = 270; deg[i - 1] = 180; i2 = at(31, 9, 20); wet[i2] = 1; wet[i2 - 1] = -1; wet[i2 - 2] = -1
    spd = np.full(n, 10, dtype=np.int64); spd[at(34, 9, 20)] = 3; wet[at(34, 9, 20)] = 1
    d = dict(t=t, wet=wet, rd=wet.copy(), ra=wet.copy(), deg=deg, spd=spd); c = cases(d); ct = {int(x): k for k, x in enumerate(c['t'])}; on = set(int(x) for x in c['on_t']); tm = lambda day, hh, mm: day * 1440 + hh * 60 + mm
    w24, rn, dy = per_case(c)
    def chk(name, ok): res.append((name, bool(ok)))
    chk('5 h 30 after the last wet report is not an onset', tm(2, 14, 50) not in on and tm(2, 9, 20) in on); chk('6 h 30 after is an onset', tm(5, 15, 50) in on and tm(5, 15, 50) in ct)
    chk('9 usable reports before: not an onset', tm(8, 9, 20) not in on); chk('one empty hour: an onset, not a case', tm(11, 9, 20) in on and tm(11, 9, 20) not in ct)
    chk('39 reports: not a case', tm(14, 9, 20) in on and tm(14, 9, 20) not in ct); chk('40 reports: a case', tm(17, 9, 20) in ct)
    k = ct.get(tm(20, 9, 20)); chk('30 hours: w24 = run = 24, day = 1', k is not None and w24[k] == 24 and rn[k] == 24 and dy[k] == 1)
    k = ct.get(tm(24, 9, 20)); chk('two hours, a gap of three, two more: w24 = 4, run = 2, day = 0', k is not None and w24[k] == 4 and rn[k] == 2 and dy[k] == 0 and tm(24, 14, 50) not in on)
    k = ct.get(tm(2, 9, 20)); chk('one wet report, and another 5 h 30 on: w24 = 1, run = 0', k is not None and w24[k] == 1 and rn[k] == 0)
    k = ct.get(tm(28, 9, 20)); cb = cases(d, wind='before'); kb = {int(x): j for j, x in enumerate(cb['t'])}
    chk("the onset's own wind (west), not the report's before (south)", k is not None and c['q'][k] == WEST and cb['q'][kb[tm(28, 9, 20)]] == SOUTH)
    chk('no usable report in the 60 minutes before: no quarter in the reckoning beside', cb['q'][kb[tm(31, 9, 20)]] == 0 and c['q'][ct[tm(31, 9, 20)]] == EAST)
    cs = cases(d, minspd=4); ks = {int(x): j for j, x in enumerate(cs['t'])}; chk('an onset at 3 knots is set aside in the reckoning beside, one at 10 is not', cs['q'][ks[tm(34, 9, 20)]] == 0 and c['q'][ct[tm(34, 9, 20)]] == EAST and cs['q'][ks[tm(5, 15, 50)]] == EAST)
    return res

def worlds(out, n=1000, procs=6):
    global WM_W, WY_W
    WM_W = weights_months(nboot=400); WY_W = weights_years(nboot=400); res = {}; ok_all = True; lo, hi = int(round(0.93 * n)), int(round(0.98 * n))
    def verdict(name, ok, what):
        nonlocal ok_all; ok_all &= bool(ok); out(f"   >>> {name}: {'PASS' if ok else 'FAIL'}. {what}"); res[name] = dict(ok=bool(ok), what=what)
    BASE = dict(V1=100000, V2=200000, V3=350000, V3b=360000, V4a=400000, V4b=410000, V4c=420000, V6=600000)
    with multiprocessing.get_context('fork').Pool(procs) as pool:
        def run(kind, truth=None): return pool.map(one_world, [(kind, BASE[kind] + k, truth) for k in range(n)], chunksize=4)
        def cnt(R, key, f='holds'): return sum(r[key][f] for r in R)
        def nought(R, keys): return '; '.join(f"{k}: {cnt(R, k)} (above {cnt(R, k, 'lo')}, below {cnt(R, k, 'hi')}; by months alone {cnt(R, k, 'm')}, by years alone {cnt(R, k, 'y')})" for k in keys)
        for kind, title in (('V1', 'nothing there: spells at random, the wind in runs of half a day and nothing to do with the rain'), ('V4a', 'weather in runs of days (mean 5), one wind for all stations changing with the runs, spells crossing the stations an hour apart; nothing between wind and rain'), ('V4b', 'the same with runs of mean 12 days'), ('V4c', 'the same with runs of mean 40 days')):
            out(f'{kind}, {title} ({n} worlds)'); R = run(kind); keys = ('D', 'Run_D', 'Day_D')
            out(f"   the range (the wider of the two) holds nought in: {nought(R, keys)}"); out(f"   the mean width of D's range: {np.mean([r['D']['width'] for r in R]):.3f} wet hours; lines that \"held\": " + ', '.join(f"{k} {sum(r['lines'][k] for r in R)}" for k in ('E2', 'E3', 'E4', 'E5', 'E6')) + f"; all three differences of E6 clear and above nought: {sum(r['e6clear'] for r in R)}")
            out(f"   in a stratum (station and month of the year) the east cases come from {np.mean([r['east_years'] for r in R]):.1f} of the 26 years (the median stratum, averaged over the worlds)"); res[kind + ' ladder'] = dict(D=cnt(R, 'D'), Run_D=cnt(R, 'Run_D'), Day_D=cnt(R, 'Day_D'), east_years=float(np.mean([r['east_years'] for r in R])), width=float(np.mean([r['D']['width'] for r in R])), e2=sum(r['lines']['E2'] for r in R))
            ok = all(lo <= cnt(R, k) <= hi for k in keys)
            if kind == 'V1': ok = ok and sum(r['e6clear'] for r in R) < 0.02 * n
            if kind in ('V1', 'V4a'): verdict(kind, ok, f"pass: {lo} to {hi} of {n} for each of D, Run_D, Day_D" + ('; all three of E6 clear in fewer than 20 in 1,000' if kind == 'V1' else ''))
            else: out(f"   {kind} has no pass mark (a rung of the ladder): " + ('within' if ok else 'OUTSIDE') + f" {lo} to {hi}")
            out()
        out(f'V2, places and seasons: two stations with spells 1.6 times as long and the east wind at 0.45; winter with spells 1.5 times as long and a quarter of the half-day runs turned to the east ({n} worlds)'); R = run('V2')
        out(f"   the pooled difference (all cases together): mean {np.mean([r['D_all']['v'] for r in R]):+.3f} hours, its range clear of nought and above in {cnt(R, 'D_all', 'above')}; D_place: mean {np.mean([r['D_place']['v'] for r in R]):+.3f}, clear and above in {cnt(R, 'D_place', 'above')}"); out(f"   the range holds nought in: {nought(R, ('D', 'Run_D', 'Day_D', 'D_month'))}")
        verdict('V2', cnt(R, 'D_all', 'above') >= 0.95 * n and lo <= cnt(R, 'D') <= hi, f"pass: the pooled difference clear in at least {int(0.95 * n)}; D's range holds nought in {lo} to {hi}"); out()
        out('V3, an effect of known size: spells that begin with the wind in the east are twice as long'); tot = sum(pool.map(truth_part, [300000 + k for k in range(77)]))
        f = contrast(reduce(tot, np.ones((1, 1, 12)), 'season')); truth = dict(D=float(f['w_e'][0] - f['w_r'][0]), Q=float(f['w_e'][0] / f['w_r'][0]), Run_D=float(f['run_e'][0] - f['run_r'][0])); out(f"   the truth from 2,002 years: D = {truth['D']:+.3f}, Q = {truth['Q']:.3f}, Run_D = {truth['Run_D']:+.3f}"); R = run('V3', truth)
        th = {k: (sum(r['truth'][k][0] for r in R), sum(r['truth'][k][1] for r in R), sum(r['truth'][k][2] for r in R)) for k in ('D', 'Q', 'Run_D')}; ncl = cnt(R, 'D', 'above')
        out('   the range holds the truth in: ' + '; '.join(f"{k}: {v[0]} (the range above it {v[1]}, below it {v[2]})" for k, v in th.items()) + f"; D clear and above nought in {ncl}; E3 (Q at least 1.25) held in {sum(r['lines']['E3'] for r in R)}")
        verdict('V3', all(lo <= th[k][0] <= hi for k in th) and ncl >= 0.99 * n, f"pass: {lo} to {hi} for each of D, Q, Run_D; D clear in at least {int(0.99 * n)}"); out()
        out('V3b (no pass mark), an effect of about the size I guessed: east spells 1.4 times as long'); R = run('V3b'); res['V3b'] = dict(clear=cnt(R, 'D', 'above'), meanD=float(np.mean([r['D']['v'] for r in R])), e3=sum(r['lines']['E3'] for r in R), e4=sum(r['lines']['E4'] for r in R), e5=sum(r['lines']['E5'] for r in R))
        out(f"   D: mean {res['V3b']['meanD']:+.3f} hours; clear and above nought in {res['V3b']['clear']} of {n}; E3 held in {res['V3b']['e3']}, E4 in {res['V3b']['e4']}, E5 in {res['V3b']['e5']}"); out()
        out(f'V6, wet spells of weeks with their own wind: in a third of the calendar months spells are twice as long and the east wind three times as likely; no link inside a month ({n} worlds)'); R = run('V6')
        out(f"   D_place: mean {np.mean([r['D_place']['v'] for r in R]):+.3f}, clear and above nought in {cnt(R, 'D_place', 'above')}; D: mean {np.mean([r['D']['v'] for r in R]):+.3f}, clear and above in {cnt(R, 'D', 'above')}; D_month: mean {np.mean([r['D_month']['v'] for r in R]):+.3f}"); out(f"   the range holds nought in: {nought(R, ('D_month',))}")
        verdict('V6', cnt(R, 'D_place', 'above') >= 0.95 * n and cnt(R, 'D', 'above') >= 0.95 * n and lo <= cnt(R, 'D_month') <= hi, f"pass: D_place and D clear in at least {int(0.95 * n)} each; D_month's range holds nought in {lo} to {hi}"); out()
    out('V5, the definitions. Part one: one spell of three hours every second day from 09:20, the wind in the east on odd days of the month'); d5, days, dom = world_v5(); C, u, kp = select(d5); c = C[STATIONS[0]]; w24, rn, dy = per_case(c)
    exp_n = int(((days * 1440 + 560 + 24 * 60) < NDAYS * 1440).sum()); east_share = float((c['q'] == EAST).mean()); want = float((dom[(c['t'] // 1440)] % 2 == 1).mean())
    verdict('V5 part one', c['n_onsets'] == len(days) and abs(len(c['t']) - exp_n) <= 1 and (w24 == 3).all() and (rn == 3).all() and not dy.any() and abs(east_share - want) < 1e-12 and (c['t'] % 1440 == 560).all() and set(np.unique(c['q'])) == {EAST, WEST},
            f"spells {len(days)}, onsets {c['n_onsets']}, cases {len(c['t'])}; w24 is 3 for all: {(w24 == 3).all()}; run is 3 for all: {(rn == 3).all()}; hour 24 dry for all: {not dy.any()}; every onset at 09:20: {(c['t'] % 1440 == 560).all()}; the share of east cases {east_share:.4f} (the share of odd days among them {want:.4f})")
    nt, bad = v5_texts(); verdict('V5 part two, texts', not bad, f"{nt} hand-made texts and weather groups, each with its expected answer: {'all as expected' if not bad else 'NOT as expected: ' + repr(bad)}")
    st = v5_stretches(); verdict('V5 part two, stretches', all(ok for _, ok in st), '; '.join(f"{nm}: {'yes' if ok else 'NO'}" for nm, ok in st))
    out(); out('ALL WORLDS PASS' if ok_all else 'A WORLD FAILED: the program or the sheet is to be mended and all run again before the seal'); res['all'] = bool(ok_all); return res

if __name__ == '__main__':
    mode = sys.argv[1]; lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    if mode == 'worlds':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 1000; out(f"The scoring program on the sheet's made-up worlds ({n} of each; ranges from 400 redrawings of months and 400 of years, the wider used)."); res = worlds(out, n); tag = '' if n == 1000 else f'-{n}'
        json.dump(res, open(B + f'out/worlds{tag}.json', 'w'), indent=1, default=float); open(B + f'out/worlds{tag}.out', 'w').write('\n'.join(lines_) + '\n')
    elif mode == 'count':
        out('Cases by airfield and year, counted before the seal. No case is sorted by its wind here: a case is an onset of falling water after six dry hours with reports through the next 24.'); data = read_real(out); C, used, kept = select(data)
        out(); out('   cases by year, 2000 to 2025 (a year is used with 30 or more):')
        for st in data: by = np.bincount(C[st]['year'], minlength=NY); out(f"   {NAME[st]:15s} " + ' '.join(f'{int(x):3d}' for x in by) + f"   onsets {C[st]['n_onsets']}, cases {int(by.sum())}, used years {int(used[st].sum())}" + ('' if st in kept else '   NOT KEPT'))
        out(); out(f"   kept: {len(kept)} of {len(data)}; cases in the used years of the kept stations: {sum(int(used[st][C[st]['year']].sum()) for st in kept)}"); open(B + 'out/cases-by-year.out', 'w').write('\n'.join(lines_) + '\n')
    elif mode == 'real':
        sealed = open(B + 'SEALED-AT').read().strip(); out(f'The sheet and this program were fingerprinted at {sealed}. The reports, scored.'); data = read_real(out)
        res = score(data, out); json.dump(res, open(B + 'out/real.json', 'w'), indent=1, default=float); open(B + 'out/real.out', 'w').write('\n'.join(lines_) + '\n')
