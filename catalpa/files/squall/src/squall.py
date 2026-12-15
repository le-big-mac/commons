# squall.py: "When rise begins, after low, / Squalls expect and clear blow" (FitzRoy), counted for GUSTS on the half-hourly reports of English airfields.
#   squall.py count        -> out/count.out      how the reports give gusts, the strata of the usual gust share and their sizes, the events. NOTHING of a gust beside a turn.
#   squall.py worlds       -> out/worlds.out     made-up worlds: the real gusts beside the turns of ANOTHER year's barometer (sixty shifts), with nothing planted and with plants.
#   squall.py rehearse K   -> out/rehearse.out   everything the real mode prints, on the turns of the barometer K years away (K not 0).
#   squall.py real         -> out/real.out       the real pairing. It refuses to run until ~/squall/SEALED-AT exists.
# The turns of the barometer, the events and the windows are those of ~/blow/src/blow.py (sealed 14 December 2026), loaded BY PATH and not changed.
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread, before numpy is imported
import sys, json, re, csv, glob, datetime, importlib.util
import numpy as np
H = os.path.expanduser; B = H('~/squall/')
_spec = importlib.util.spec_from_file_location('blow_sealed', H('~/blow/src/blow.py')); BL = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(BL)
G = BL.G; E = BL.E; S7 = BL.S7; NAME = BL.NAME; NY = BL.NY; NDAYS = BL.NDAYS; YEAR_OF, MONTH_OF = BL.YEAR_OF, BL.MONTH_OF; DAY = BL.DAY
fm = BL.fm; clean = BL.clean; mean_of = BL.mean_of; less = BL.less; within = BL.within; up = BL.up; down = BL.down; hold = BL.hold
GW = re.compile(r'^(\d{3}|VRB)(\d{2,3})(?:G(\d{2,3}))?KT$'); THREE = ('Newcastle', 'Leeds Bradford', 'Liverpool')

# ---------- the gust of a report ----------
def gust_of(metar):
    """(gust speed in knots or -1 if the wind group has no gust; 1 if the report is marked AUTO, else 0) of a report that east.parse calls usable and that has a wind group."""
    tok = metar.split(); i = next(k for k, x in enumerate(tok) if E.TIMEG.match(x)); j = i + 1
    while j < len(tok) and tok[j] in ('AUTO', 'COR'): j += 1
    m = GW.match(tok[j]); return (int(m.group(3)) if m and m.group(3) else -1), int('AUTO' in tok[i + 1:j])
def read_gusts(out):
    """Every report read again as ~/glass/src/glass.py reads it (the same rules for the time, for what is usable, and for two rows with one time: the wind of the first that has
    one), keeping with the wind its gust and whether the report is marked AUTO. Returns for each station the times, directions, speeds, gusts (-1: none) and AUTO marks."""
    D0 = G.D0; data = {}; seen = [(datetime.date(2015, 3, 10) - D0).days, (datetime.date(2015, 3, 11) - D0).days]
    for st in G.STATIONS:
        rec = {}
        for f in sorted(glob.glob(H('~/seven/data/raw/') + f'{st}-*.csv')):
            with open(f, newline='', encoding='utf-8', errors='replace') as fh:
                r = csv.reader(fh); head = next(r); assert head[:4] == ['station', 'valid', 'wxcodes', 'metar'], head
                for row in r:
                    if len(row) < 4: continue
                    d = datetime.datetime.strptime(row[1], '%Y-%m-%d %H:%M'); day = (d.date() - D0).days
                    if not -1 <= day <= NDAYS: continue
                    tc = day * 1440 + d.hour * 60 + d.minute; metar = row[3]
                    usable, deg, spd = E.parse(metar); m = S7.ZG.search(metar); t = None
                    for off in (60, 0):
                        cand = tc - off; summer = any(a <= cand < b for a, b in S7.BST)
                        if summer != (off == 60): continue
                        u = S7.D0_DT + datetime.timedelta(minutes=cand)
                        if m and (int(m.group(1)), int(m.group(2)), int(m.group(3))) == (u.day, u.hour, u.minute): t = cand; break
                        if t is None: t = cand
                    if t is None: t = tc
                    if usable:
                        u = S7.D0_DT + datetime.timedelta(minutes=t)
                        if not m or (int(m.group(1)), int(m.group(2)), int(m.group(3))) != (u.day, u.hour, u.minute): usable = False
                    if usable and st == 'EGLL' and day in seen: usable = False
                    v = ((1, deg, spd) + (gust_of(metar) if deg != E.NOGROUP else (-1, 0))) if usable else (-1, E.NOGROUP, -1, -1, 0)
                    if t in rec:
                        o = rec[t]; rec[t] = v if o[0] < 0 else (o if v[0] < 0 else (o if o[1] != E.NOGROUP else (1,) + v[1:]))
                    else: rec[t] = v
        ts = np.array(sorted(rec)); v = np.array([rec[t] for t in ts]); data[st] = dict(t=ts, deg=v[:, 1], spd=v[:, 2], gst=v[:, 3], auto=v[:, 4])
        out(f"   {st}: reports {len(ts)}; with a mean speed {int((v[:, 2] >= 0).sum())}; of those, with a gust {int((v[:, 3] >= 0).sum())}; marked AUTO {int(((v[:, 4] == 1) & (v[:, 2] >= 0)).sum())}")
    return data
def save_cache(gd): os.makedirs(B + 'cache', exist_ok=True); np.savez_compressed(B + 'cache/gust.npz', mark=np.array(G.raw_mark()), **{f'{st}__{k}': v for st, d in gd.items() for k, v in d.items()})
def load_all(out):
    """The reports as ~/glass read them (its cache), with the gust and the AUTO mark of each from this program's own reading, held to be the same reports: times, directions and speeds equal one by one."""
    data = G.load_cache(out); z = np.load(B + 'cache/gust.npz'); assert str(z['mark']) == G.raw_mark(), 'the gust cache is not of these raw files: run the count mode again'
    for st in G.STATIONS:
        d = data[st]; assert np.array_equal(d['t'], z[f'{st}__t']) and np.array_equal(d['deg'], z[f'{st}__deg']) and np.array_equal(d['spd'], z[f'{st}__spd']), st; d['gst'] = z[f'{st}__gst']; d['auto'] = z[f'{st}__auto']
    return data

# ---------- strata, rows, and the like-with-like difference ----------
NS = 28; NSEC = 37
def speed_class(sp): sp = np.asarray(sp).astype(int); return np.where(sp <= 24, sp, np.where(sp <= 26, 25, np.where(sp <= 29, 26, 27)))          # single knots to 24; 25 to 26; 27 to 29; 30 or more
def sector(dg): dg = np.asarray(dg); return np.where((dg >= 10) & (dg <= 360), np.minimum((dg + 5) // 10, 36) - 1, 36)          # the direction as the report gives it, in tens of degrees (010 the first class, 360 the 36th); a calm and a variable wind together a 37th class
def twelfth(dg): dg = np.asarray(dg); return np.where((dg >= 10) & (dg <= 360), ((dg + 15) % 360) // 30, 12)          # for prints only: twelfths of the compass (350, 360, 010 the first)
def half_of(t): mo = MONTH_OF[np.clip(t // 1440, 0, NDAYS - 1)]; return ((mo >= 3) & (mo <= 8)).astype(int)
def raw_gusts(data, kept):
    """For each kept station: times, mean speeds, directions and gust flags (1 if the wind group carries a gust) of its usable reports with a mean speed."""
    Rg = {}
    for st in kept: d = data[st]; ok = (d['spd'] >= 0) & (d['t'] >= 0) & (d['t'] < NDAYS * 1440); Rg[st] = (d['t'][ok], d['spd'][ok].astype(float), d['deg'][ok], (d['gst'][ok] >= 0).astype(float))
    return Rg
def keys_of(Rg, kept, speeds=None):
    """The stratum of every report: (airfield, half-year, direction in tens of degrees, class of the mean speed), and the same without the direction."""
    K = {}
    for si, st in enumerate(kept):
        t, sp, dg, g = Rg[st]; sp = sp if speeds is None else speeds[st]; base = si * 2 + half_of(t); K[st] = ((base * NSEC + sector(dg)) * NS + speed_class(sp), base * NS + speed_class(sp))
    return K
WINS = ('before', 'at', 'after', 'atb', 'aftb')
def rows_of(R, Rg, kept, need=8, need_at=3):
    """Every report with a mean speed that stands in a window of an event, one row a (report, window, event): BEFORE (the six hours up to the eve), AT (the two hours up to and
    including the sign), AFTER (the six hours after the sign), ATB (the two hours up to and including the bottom), AFTB (the six hours after the bottom). A report that stands
    in windows of two events is a row of each. Also, for each event: whether BEFORE and AFTER each hold `need` reports (ok), whether AT holds `need_at` (ok_at), whether ATB
    holds `need_at` and AFTB `need` (ok_b)."""
    n = len(R['s']); cnt = {w: np.zeros(n, dtype=np.int64) for w in WINS}; ev, win, st_, ri = [], [], [], []
    for si, st in enumerate(kept):
        m = np.flatnonzero(R['s'] == si)
        if not len(m): continue
        t = Rg[st][0]; te = R['te'][m]; tb = R['tb'][m]; ts = R['ts'][m]
        for wi, (a, b) in enumerate(((te - 360, te), (ts - 120, ts), (ts, ts + 360), (tb - 120, tb), (tb, tb + 360))):
            i = np.searchsorted(t, a, 'right'); j = np.searchsorted(t, b, 'right'); L = j - i; cnt[WINS[wi]][m] = L; tot = int(L.sum())
            if tot == 0: continue
            ev.append(np.repeat(m, L)); win.append(np.full(tot, wi)); st_.append(np.full(tot, si)); ri.append(np.arange(tot) - np.repeat(np.cumsum(L) - L, L) + np.repeat(i, L))
    ok = (cnt['before'] >= need) & (cnt['after'] >= need); return dict(ev=np.concatenate(ev), win=np.concatenate(win), st=np.concatenate(st_), ri=np.concatenate(ri), ok=ok, ok_at=ok & (cnt['at'] >= need_at), ok_b=(cnt['atb'] >= need_at) & (cnt['aftb'] >= need), cnt=cnt)
def lay(P, Rg, kept, KEY, flags=None):
    """On the rows: the stratum (with the direction, and without) and the gust flag of each row's report. `flags` replace the reports' gust flags (for the plants and the made-up gusts)."""
    key = np.zeros(len(P['ev']), dtype=np.int64); key0 = np.zeros(len(P['ev']), dtype=np.int64); g = np.zeros(len(P['ev']))
    for si, st in enumerate(kept):
        m = P['st'] == si; r = P['ri'][m]; key[m] = KEY[st][0][r]; key0[m] = KEY[st][1][r]; g[m] = (Rg[st][3] if flags is None else flags[st])[r]
    return key, key0, g
def r95(x): return (float(np.nanpercentile(x, 2.5)), float(np.nanpercentile(x, 97.5)))
def sdiff(key, g, a, b, cell, Wm, Wy, w=None, keep=False):
    """The share of gust reports among the rows a less that among the rows b, within the strata `key`, the strata combined with the weights n_a n_b / (n_a + n_b) (only strata
    with rows on both sides carry weight); times 100. With a weight w for each row the counts are sums of weights. THE RANGE: 2,000 redrawings of the 312 months and of the 26
    years (each row with the month and year of its event's sign, `cell`), the middle 95 in 100 of each, from the lower of the two lower ends to the higher of the two upper ends."""
    m = a | b; nan = float('nan')
    if a.sum() == 0 or b.sum() == 0: return dict(v=nan, e=nan, r=nan, range=(nan, nan), strata=0, na=int(a.sum()), nb=int(b.sum()), wa=nan, wb=nan)
    u, inv = np.unique(key[m], return_inverse=True); ns = len(u); am = a[m]; bm = b[m]; ww = np.ones(int(m.sum())) if w is None else w[m]; both = (np.bincount(inv[am], minlength=ns) > 0) & (np.bincount(inv[bm], minlength=ns) > 0)
    if not both.any(): return dict(v=nan, e=nan, r=nan, range=(nan, nan), strata=0, na=int(a.sum()), nb=int(b.sum()), wa=0.0, wb=0.0)
    remap = np.cumsum(both) - 1; kk = both[inv]; ns2 = int(both.sum()); idx = remap[inv] * 312 + cell[m]; gm = g[m]
    T = np.stack([np.bincount(idx[am & kk], weights=ww[am & kk], minlength=ns2 * 312), np.bincount(idx[am & kk], weights=(ww * gm)[am & kk], minlength=ns2 * 312), np.bincount(idx[bm & kk], weights=ww[bm & kk], minlength=ns2 * 312), np.bincount(idx[bm & kk], weights=(ww * gm)[bm & kk], minlength=ns2 * 312)]).reshape(4, ns2, 312)
    def est(N1, S1, N2, S2):
        b_ = (N1 > 0) & (N2 > 0); wt = np.where(b_, N1 * N2 / np.where(b_, N1 + N2, 1.0), 0.0); tot = wt.sum(axis=-1)
        with np.errstate(divide='ignore', invalid='ignore'): return 100 * (wt * S1 / np.where(N1 > 0, N1, 1.0)).sum(axis=-1) / tot, 100 * (wt * S2 / np.where(N2 > 0, N2, 1.0)).sum(axis=-1) / tot
    e, r = est(*T.sum(axis=2)); Ty = T.reshape(4, ns2, NY, 12).sum(axis=3); reps = {}
    for lab, W, TT in (('months', Wm, T), ('years', Wy, Ty)):
        de = []; step = max(1, int(4e6 // max(ns2, 1)))
        for c0 in range(0, W.shape[0], step): eb, rb = est(*(W[c0:c0 + step] @ TT[j].T for j in range(4))); de.append(eb - rb)
        reps[lab] = np.concatenate(de)
    rm, ry = r95(reps['months']), r95(reps['years']); o = dict(v=float(e - r), e=float(e), r=float(r), range=(min(rm[0], ry[0]), max(rm[1], ry[1])), strata=ns2, na=int(a.sum()), nb=int(b.sum()), wa=float((am & kk).mean() / max(am.mean(), 1e-12)), wb=float((bm & kk).mean() / max(bm.mean(), 1e-12)))
    if keep: o['reps'] = reps
    return o
def kdiff(key, g, la, lb, ma, mb, cell, Wm, Wy, w=None, keep=False):
    """The like-with-like difference of the very low and low events (rows la less rows lb) less that of the middling events (rows ma less rows mb), stratum by stratum, the strata
    combined with the weights 1 / (1/n_la + 1/n_lb + 1/n_ma + 1/n_mb) (only strata with rows of all four kinds carry weight); times 100. Range as sdiff."""
    m = la | lb | ma | mb; nan = float('nan'); u, inv = np.unique(key[m], return_inverse=True); ns = len(u); ww = np.ones(int(m.sum())) if w is None else w[m]; sel = [x[m] for x in (la, lb, ma, mb)]
    both = np.ones(ns, dtype=bool)
    for x in sel: both &= np.bincount(inv[x], minlength=ns) > 0
    if not both.any(): return dict(v=nan, range=(nan, nan), strata=0)
    remap = np.cumsum(both) - 1; kk = both[inv]; ns2 = int(both.sum()); idx = remap[inv] * 312 + cell[m]; gm = g[m]; T = []
    for x in sel: T.append(np.bincount(idx[x & kk], weights=ww[x & kk], minlength=ns2 * 312)); T.append(np.bincount(idx[x & kk], weights=(ww * gm)[x & kk], minlength=ns2 * 312))
    T = np.stack(T).reshape(8, ns2, 312)
    def est(N1, S1, N2, S2, N3, S3, N4, S4):
        b_ = (N1 > 0) & (N2 > 0) & (N3 > 0) & (N4 > 0); sf = lambda N: np.where(b_, N, 1.0); v = np.where(b_, 1.0 / (1 / sf(N1) + 1 / sf(N2) + 1 / sf(N3) + 1 / sf(N4)), 0.0); tot = v.sum(axis=-1)
        with np.errstate(divide='ignore', invalid='ignore'): return 100 * (v * ((S1 / sf(N1) - S2 / sf(N2)) - (S3 / sf(N3) - S4 / sf(N4)))).sum(axis=-1) / tot
    val = est(*T.sum(axis=2)); Ty = T.reshape(8, ns2, NY, 12).sum(axis=3); reps = {}
    for lab, W, TT in (('months', Wm, T), ('years', Wy, Ty)):
        de = []; step = max(1, int(2e6 // max(ns2, 1)))
        for c0 in range(0, W.shape[0], step): de.append(est(*(W[c0:c0 + step] @ TT[j].T for j in range(8))))
        reps[lab] = np.concatenate(de)
    rm, ry = r95(reps['months']), r95(reps['years']); o = dict(v=float(val), range=(min(rm[0], ry[0]), max(rm[1], ry[1])), strata=ns2)
    if keep: o['reps'] = reps
    return o
def fmd(F, d=2): return 'no figure (no stratum with rows on both sides)' if not np.isfinite(F['v']) else f"{F['v']:+.{d}f} (range {F['range'][0]:+.{d}f} to {F['range'][1]:+.{d}f}" + (f"; gust reports in 100: {F['e']:.1f} against {F['r']:.1f}; strata {F['strata']}; rows {F['na']} and {F['nb']}" if 'e' in F else f"; strata {F['strata']}") + ')'
cl = lambda F: {k: v for k, v in F.items() if k != 'reps'}
upd = lambda F: np.isfinite(F['v']) and F['v'] > 0 and F['range'][0] > 0; downd = lambda F: np.isfinite(F['v']) and F['v'] < 0 and F['range'][1] < 0; holdd = lambda F: np.isfinite(F['v']) and F['range'][0] <= 0 <= F['range'][1]

# ---------- the figures and the deciding checks ----------
class Study:
    """The rows of the windows of one set of events, with their strata and gust flags, and the figures of the sheet on them."""
    def __init__(self, R, Rg, kept, KEY, Wm, Wy, flags=None, P=None):
        self.R = R; self.kept = kept; self.Wm = Wm; self.Wy = Wy; self.P = P if P is not None else rows_of(R, Rg, kept); P = self.P; self.key, self.key0, self.g = lay(P, Rg, kept, KEY, flags)
        self.pc = BL.pclass(R); ev = P['ev']; self.cell = R['cell'][ev]; self.rpc = self.pc[ev]; self.rok = P['ok'][ev]; self.rok_at = P['ok_at'][ev]; self.rok_b = P['ok_b'][ev]; self.win = P['win']; self.rst = P['st']
        blk = R['ts'] // 720; self.wb_ev = 1.0 / np.bincount(blk - blk.min())[blk - blk.min()]; self.wb = self.wb_ev[ev]; self.sc = self.key % NS; self.dirc = (self.key // NS) % NSEC
    def cls(self, name): return {'low': self.rpc <= 1, 'verylow': self.rpc == 0, 'onlylow': self.rpc == 1, 'mid': self.rpc == 2, 'high': self.rpc == 3}[name]
    def sides(self, fig, c, only=None):
        """The rows a and b of a figure for a class of bottoms: D (AFTER less BEFORE), E (AFTER less AT), F (the six hours after the bottom less the two hours up to it)."""
        m = self.cls(c) if only is None else self.cls(c) & only
        if fig == 'D': return m & self.rok & (self.win == 2), m & self.rok & (self.win == 0)
        if fig == 'E': return m & self.rok_at & (self.win == 2), m & self.rok_at & (self.win == 1)
        return m & self.rok_b & (self.win == 4), m & self.rok_b & (self.win == 3)
    def fig(self, fig, c, only=None, w=None, key=None, keep=False):
        a, b = self.sides(fig, c, only); o = sdiff(self.key if key is None else key, self.g, a, b, self.cell, self.Wm, self.Wy, w, keep); o['ev'] = int(len(np.unique(self.P['ev'][a]))); return o
    def K(self, only=None, w=None, keep=False):
        la, lb = self.sides('D', 'low', only); ma, mb = self.sides('D', 'mid', only); o = kdiff(self.key, self.g, la, lb, ma, mb, self.cell, self.Wm, self.Wy, w, keep); o['ev'] = int(len(np.unique(self.P['ev'][la]))); o['ev2'] = int(len(np.unique(self.P['ev'][ma]))); return o
    def any(self, name, only=None, w=None, keep=False):
        if name == 'K': return self.K(only, w, keep)
        f, c = name.split('_'); return self.fig(f, c, only, w, keep=keep)
    def figures(self): return {n: self.any(n) for n in FIGS}
    def checks(self, name, full=True):
        """For a figure: (a) with every half-day counted once; (b) with every airfield weighted alike (the figure made for each airfield by itself, the eleven averaged; in each
        redrawing the eleven are made anew); (c) with each airfield left out in turn; and each airfield's own figure; (e) the eight airfields other than the three together."""
        nst = len(self.kept); o = dict(once=self.any(name, w=self.wb)); each = {}; reps = {'months': [], 'years': []}
        for i in range(nst):
            d = self.any(name, only=self.rst == i, keep=True); each[NAME[self.kept[i]]] = cl(d)
            if 'reps' in d:
                for k in reps: reps[k].append(d['reps'][k])
        vals = [d['v'] for d in each.values() if np.isfinite(d['v'])]; rm, ry = r95(np.nanmean(reps['months'], axis=0)), r95(np.nanmean(reps['years'], axis=0)); o['alike'] = dict(v=float(np.mean(vals)), range=(min(rm[0], ry[0]), max(rm[1], ry[1])), n=len(vals)); o['each'] = each
        if full:
            o['left_out'] = {NAME[self.kept[i]]: self.any(name, only=self.rst != i) for i in range(nst)}; three = np.isin(self.rst, [i for i, st in enumerate(self.kept) if NAME[st] in THREE]); o['eight'] = self.any(name, only=~three); o['three'] = self.any(name, only=three)
        return o
FIGS = ('D_low', 'D_verylow', 'D_mid', 'E_low', 'F_low', 'K')
def clear_as(F, s): return bool(np.isfinite(F['v']) and ((upd(F) and s > 0) or (downd(F) and s < 0)))
def verdict_checks(Ck, floor=300, top=None, s=1):
    """The five checks on a figure whose sign is s (+1 or -1). (a) every half-day once, (b) airfields alike, (c) each airfield left out in turn, (e) the eight other airfields
    together: clear with the sign s. (d): of the airfields whose own figure rests on `floor` events or more (in a made-up world: the `top` airfields with the most events), at
    least four fifths (rounded up: eight of ten, nine of eleven) have a figure of the sign s, and none is clear the other way; None (void) if no airfield qualifies."""
    big = [n for n, d in Ck['each'].items() if d['ev'] >= floor] if top is None else sorted(Ck['each'], key=lambda n: -Ck['each'][n]['ev'])[:top]; ab = sum(s * Ck['each'][n]['v'] > 0 for n in big); need = int(np.ceil(0.8 * len(big)))
    d = None if not big else bool(ab >= need and not any(clear_as(Ck['each'][n], -s) for n in big))
    return dict(a=clear_as(Ck['once'], s), b=clear_as(Ck['alike'], s), c=bool(all(clear_as(x, s) for x in Ck['left_out'].values())), d=d, e=clear_as(Ck['eight'], s)), big, ab

# ---------- the usual share with the quarter in the cell (for the made-up gusts, and for a print) ----------
def usual_q(Rg, used, kept, KEY):
    """For each kept station: the share of gust reports among its reports of the used years in each stratum (half-year, direction in tens of degrees, speed class); where a stratum has fewer than 20
    such reports, the share of the same direction and speed class over both half-years; where that has fewer than 20, of the speed class at the airfield. For every report."""
    U = {}
    for si, st in enumerate(kept):
        t, sp, dg, g = Rg[st]; u = used[st][YEAR_OF[np.clip(t // 1440, 0, NDAYS - 1)]]; k = KEY[st][0] - si * 2 * NSEC * NS; k2 = k % (NSEC * NS); k3 = k % NS
        def tab(kk, size): n = np.bincount(kk[u], minlength=size); return np.bincount(kk[u], weights=g[u], minlength=size) / np.maximum(n, 1), n
        p1, n1 = tab(k, 2 * NSEC * NS); p2, n2 = tab(k2, NSEC * NS); p3, n3 = tab(k3, NS); U[st] = np.where(n1[k] >= 20, p1[k], np.where(n2[k2] >= 20, p2[k2], p3[k3]))
    return U
def anomaly_change(R, Rg, kept, U, P, Wm, Wy):
    """The other way of asking (printed): for each event the mean over its reports AFTER of (gust flag less the usual share of the report's stratum) less the same mean BEFORE; times 100."""
    n = len(R['s']); S = np.zeros((n, 5)); C = np.zeros((n, 5))
    for si, st in enumerate(kept):
        m = P['st'] == si; an = (Rg[st][3] - U[st])[P['ri'][m]]; np.add.at(S, (P['ev'][m], P['win'][m]), an); np.add.at(C, (P['ev'][m], P['win'][m]), 1.0)
    with np.errstate(divide='ignore', invalid='ignore'): M = S / C
    return 100 * (M[:, 2] - M[:, 0]), 100 * M

# ---------- made-up worlds ----------
SHIFTS = BL.SHIFTS; SEL_W = BOT_W = RG_W = KEY_W = WM_W = WY_W = UQ_W = R_TRUE = P_TRUE = None
def planted(R, Rg, kept, step):
    """The gust flags of every station with squalls planted: every report whose running number at its station is a multiple of `step`, and which stands in the six hours after
    the sign of a very low or low event, is made a gust report."""
    pc = BL.pclass(R); flags = {}
    for si, st in enumerate(kept):
        t, sp, dg, g = Rg[st]; g = g.copy(); mark = np.zeros(len(t), dtype=bool)
        for e in np.flatnonzero((R['s'] == si) & (pc <= 1)): i, j = np.searchsorted(t, [R['ts'][e], R['ts'][e] + 360], 'right'); mark[i:j] = True
        g[mark & (np.arange(len(t)) % step == 0)] = 1.0; flags[st] = g
    return flags
def one_world(job):
    k, off = job; C, used, kept = SEL_W; R = BL.events_from(BOT_W, used, kept, shift=(365 * k + off) * DAY); S = Study(R, RG_W, kept, KEY_W, WM_W, WY_W); o = dict(k=k, off=off, n=int(S.P['ok'].sum()))
    o['W0'] = {n_: cl(F) for n_, F in S.figures().items()}; Ck = S.checks('D_low'); vc, big, ab = verdict_checks(Ck, top=10); o['checks'] = dict(vc, above=ab, nbig=len(big), l1=bool(upd(o['W0']['D_low'])), all5=bool(upd(o['W0']['D_low']) and all(bool(x) for x in vc.values())))
    S1 = Study(R, RG_W, kept, KEY_W, WM_W, WY_W, flags=planted(R, RG_W, kept, 10), P=S.P); o['squalls'] = {n_: cl(S1.any(n_)) for n_ in ('D_low', 'E_low', 'D_mid')}
    S2 = Study(R, RG_W, kept, KEY_W, WM_W, WY_W, flags=planted(R, RG_W, kept, 100), P=S.P); o['one'] = dict(D_low=cl(S2.any('D_low')), once=cl(S2.any('D_low', w=S2.wb)))
    return o
def made_up(job):
    """The TRUE turns with MADE-UP gusts: every report's gust flag drawn anew with the chance of the usual share of its stratum (airfield, half-year, direction, speed class), which
    knows nothing of the barometer. kind 'null': as it is. 'gusty': the chance times 1.5 (at most 1) for every report in a window of any event. 'plant': 3 in 100 added to the
    chance (at most 1) of every report in the six hours after the sign of a very low or low event. No real gust is read beside a turn here."""
    kind, seed = job; C, used, kept = SEL_W; R = R_TRUE; P = P_TRUE; rng = np.random.default_rng(seed); pc = BL.pclass(R); flags = {}
    for si, st in enumerate(kept):
        p = UQ_W[st].copy(); m = P['st'] == si
        if kind == 'gusty': idx = np.unique(P['ri'][m]); p[idx] = np.minimum(1.0, 1.5 * p[idx])
        if kind == 'plant': idx = np.unique(P['ri'][m & (P['win'] == 2) & (pc[P['ev']] <= 1)]); p[idx] = np.minimum(1.0, p[idx] + 0.03)
        flags[st] = (rng.random(len(p)) < p).astype(float)
    S = Study(R, RG_W, kept, KEY_W, WM_W, WY_W, flags=flags, P=P); o = dict(kind=kind, seed=seed, F={n_: cl(F) for n_, F in S.figures().items()}); o['D0_low'] = cl(S.fig('D', 'low', key=S.key0)); o['once'] = cl(S.any('D_low', w=S.wb)); return o
def worlds(out, procs=4, nboot=None, ndraw=20):
    global SEL_W, BOT_W, RG_W, KEY_W, WM_W, WY_W, UQ_W, R_TRUE, P_TRUE
    import multiprocessing as mp
    out('Made-up worlds. PART ONE: the real gusts beside the turns of the barometer of ANOTHER year (the same airfield, 365 k days later or earlier, k from 1 to 10, each with a week added or taken away: sixty). PART TWO: the true turns with MADE-UP gusts. No real gust is set beside a true turn here.')
    okc = True
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}"); okc &= ok
    data = load_all(out); SEL_W = E.select(data); C, used, kept = SEL_W; BOT_W = BL.find_bottoms(data, kept); RG_W = raw_gusts(data, kept); KEY_W = keys_of(RG_W, kept); WM_W = BL.weights_months(nboot); WY_W = BL.weights_years(nboot); UQ_W = usual_q(RG_W, used, kept, KEY_W)
    assert all((365 * k + off) != 0 for k, off in SHIFTS)
    with mp.get_context('fork').Pool(procs) as pool: res = pool.map(one_world, SHIFTS)
    J = dict(worlds=res); n = len(res); allok = okc
    def verdict(name, ok, what):
        nonlocal allok
        allok &= bool(ok); out(f"   {name}: {'PASSES' if ok else 'FAILS'}: {what}"); J.setdefault('marks', {})[name] = bool(ok)
    out(f"\nPART ONE. {n} worlds; events with both windows from {min(o['n'] for o in res)} to {max(o['n'] for o in res)}")
    for o in res: out(f"   k={o['k']:+d} off={o['off']:+d}: " + '; '.join(f"{f_} {o['W0'][f_]['v']:+.2f} ({o['W0'][f_]['range'][0]:+.2f} to {o['W0'][f_]['range'][1]:+.2f})" for f_ in FIGS))
    verdict('the small checks', okc, 'all pass' if okc else 'one fails')
    def w0(tag, vals_F, n_, mark):
        for f_ in FIGS:
            Fs = [x[f_] for x in vals_F]; v = np.array([F['v'] for F in Fs]); h = sum(holdd(F) for F in Fs); se = v.std(ddof=1) / np.sqrt(n_); wd = np.mean([F['range'][1] - F['range'][0] for F in Fs])
            verdict(f'{tag} {f_}', h >= mark and abs(v.mean()) <= 3 * se, f"the range holds nought in {h} of {n_} (mark: {mark}); the mean of the values {v.mean():+.4f}, {v.mean() / se:+.1f} of its standard errors (mark: within 3; beyond 2 it is chased); their spread {v.std(ddof=1):.3f}; mean width of the range {wd:.2f}")
    w0('W0', [o['W0'] for o in res], n, 54)
    ck = [o['checks'] for o in res]
    out(f"   (printed, no mark) with nothing planted: L1 holds in {sum(c['l1'] for c in ck)} of {n} worlds; L1 with all five checks in {sum(c['all5'] for c in ck)}; check (a) passes in {sum(c['a'] for c in ck)}, (b) in {sum(c['b'] for c in ck)}, (c) in {sum(c['c'] for c in ck)}, (d) in {sum(c['d'] for c in ck)} (of the ten airfields with the most events in each world, eight above nought and none clear the other way), (e) in {sum(c['e'] for c in ck)}")
    dq = np.array([o['squalls']['D_low']['v'] - o['W0']['D_low']['v'] for o in res]); da = np.array([o['squalls']['E_low']['v'] - o['W0']['E_low']['v'] for o in res]); dm = np.array([o['squalls']['D_mid']['v'] - o['W0']['D_mid']['v'] for o in res]); c1 = sum(upd(o['squalls']['D_low']) for o in res)
    verdict('W1, squalls planted after the sign', dq.min() >= 8.5 and dq.max() <= 10.5 and da.min() >= 8.5 and da.max() <= 10.5 and c1 == n and np.abs(dm).max() <= 0.3, f"D_low rises by {dq.min():.2f} to {dq.max():.2f} and E_low by {da.min():.2f} to {da.max():.2f} (mark: each between 8.5 and 10.5; the FIRST FORM of this mark, between 8.0 and 10.0, is {'met' if dq.min() >= 8.0 and dq.max() <= 10.0 and da.min() >= 8.0 and da.max() <= 10.0 else 'NOT met'}: the sheet tells why it was replaced); D_low clear above nought in {c1} of {n} (mark: all); D_mid moves by {dm.min():+.2f} to {dm.max():+.2f} (mark: within 0.3 either way)")
    d1 = np.array([o['one']['D_low']['v'] - o['W0']['D_low']['v'] for o in res]); out(f"   (printed, no mark) with one report in 100 after the sign made a gust report (D_low rises by {d1.min():.2f} to {d1.max():.2f}), D_low is clear above nought in {sum(upd(o['one']['D_low']) for o in res)} of {n} worlds; with every half-day counted once in {sum(upd(o['one']['once']) for o in res)}")
    # part two
    R_TRUE = BL.events_from(BOT_W, used, kept); P_TRUE = rows_of(R_TRUE, RG_W, kept)
    jobs = [(kind, 20270000 + 1000 * ki + d) for ki, kind in enumerate(('null', 'gusty', 'plant')) for d in range(ndraw)]
    with mp.get_context('fork').Pool(procs) as pool: res2 = pool.map(made_up, jobs)
    J['made_up'] = res2; out(f"\nPART TWO. The true turns ({len(R_TRUE['s'])} events; {int(P_TRUE['ok'].sum())} with both windows), every report's gust drawn anew {ndraw} times from the usual share of its airfield, half-year, direction and speed class")
    for kind in ('null', 'gusty', 'plant'):
        rr = [o for o in res2 if o['kind'] == kind]; out(f"   {kind}: D_low " + ' '.join(f"{o['F']['D_low']['v']:+.2f}" for o in rr))
    nul = [o for o in res2 if o['kind'] == 'null']; w0('W3 (made-up gusts, nothing planted)', [o['F'] for o in nul], ndraw, 17)
    v0 = np.array([o['D0_low']['v'] for o in nul]); out(f"   (printed, no mark) in the same draws the figure WITHOUT the direction in its strata: mean {v0.mean():+.3f}, spread {v0.std(ddof=1):.3f}, from {v0.min():+.2f} to {v0.max():+.2f}; clear above nought in {sum(upd(o['D0_low']) for o in nul)}, clear below in {sum(downd(o['D0_low']) for o in nul)} of {ndraw}: what the swing of the wind alone would put into it")
    gus = [o for o in res2 if o['kind'] == 'gusty']; v = np.array([o['F']['D_low']['v'] for o in gus]); h = sum(holdd(o['F']['D_low']) for o in gus); se = v.std(ddof=1) / np.sqrt(ndraw)
    verdict('W4 (made-up gusts, the weather about every turn half as gusty again, alike before and after)', h >= 17 and abs(v.mean()) <= 3 * se, f"D_low: the range holds nought in {h} of {ndraw} (mark: 17); the mean {v.mean():+.4f}, {v.mean() / se:+.1f} of its standard errors (mark: within 3)")
    pla = [o for o in res2 if o['kind'] == 'plant']; v = np.array([o['F']['D_low']['v'] for o in pla]); c5 = sum(upd(o['F']['D_low']) for o in pla); vm = np.array([o['F']['D_mid']['v'] for o in pla]); pc_t = BL.pclass(R_TRUE); ch5 = {}
    for si, st in enumerate(kept): p = UQ_W[st].copy(); idx = np.unique(P_TRUE['ri'][(P_TRUE['st'] == si) & (P_TRUE['win'] == 2) & (pc_t[P_TRUE['ev']] <= 1)]); p[idx] = np.minimum(1.0, p[idx] + 0.03); ch5[st] = p
    exact = Study(R_TRUE, RG_W, kept, KEY_W, WM_W, WY_W, flags=ch5, P=P_TRUE).any('D_low')['v']; se5 = v.std(ddof=1) / np.sqrt(ndraw)
    verdict('W5 (made-up gusts, 3 in 100 added after the sign of the very low and low)', abs(v.mean() - exact) <= 3 * se5 and c5 == ndraw and 2.5 <= exact <= 3.0, f"D_low {v.min():.2f} to {v.max():.2f}, mean {v.mean():.3f}; what the planted chances give without drawing: {exact:.3f} (marks: that lies between 2.5 and 3.0; the mean of the draws within three of its standard errors of it: {(v.mean() - exact) / se5:+.1f}); clear above nought in {c5} of {ndraw} (mark: all); D_mid mean {vm.mean():+.3f}")
    # W6: a chance from a finer cell than the stratum (the 3-hour block of the day), put in place of the flag: what every figure would be on the mean of all drawings
    ch6 = {}
    for si, st in enumerate(kept):
        t_, sp_, dg_, g_ = RG_W[st]; u = used[st][YEAR_OF[np.clip(t_ // 1440, 0, NDAYS - 1)]]; band = np.digitize(sp_, [12, 17, 22]); cellh = ((half_of(t_) * 8 + (t_ % 1440) // 180) * 4 + band).astype(np.int64)
        obs = np.bincount(cellh[u], weights=g_[u], minlength=64); exp_ = np.bincount(cellh[u], weights=UQ_W[st][u], minlength=64); fac = np.where(exp_ > 0, obs / np.maximum(exp_, 1e-12), 1.0); ch6[st] = np.minimum(1.0, UQ_W[st] * fac[cellh])
    S6 = Study(R_TRUE, RG_W, kept, KEY_W, WM_W, WY_W, flags=ch6, P=P_TRUE); f6 = {n_: S6.any(n_)['v'] for n_ in FIGS}; d06 = S6.fig('D', 'low', key=S6.key0)['v']; S3x = Study(R_TRUE, RG_W, kept, KEY_W, WM_W, WY_W, flags=UQ_W, P=P_TRUE); f3 = {n_: S3x.any(n_)['v'] for n_ in FIGS}
    J['W6'] = f6; J['W3_exact'] = f3
    verdict('W6 (made-up gusts by the hour: the chance of the stratum times what the 3-hour block of the day commonly adds at that airfield, half-year and band of speed; the chance in place of the flag)', max(abs(x) for x in f6.values()) <= 0.10, 'the six figures: ' + '; '.join(f"{n_} {f6[n_]:+.3f}" for n_ in FIGS) + ' (mark: each within 0.10 of nought); the same with the stratum\'s own chance (nought by construction): ' + '; '.join(f"{n_} {f3[n_]:+.1e}" for n_ in FIGS) + f"; D0_low by the hour's chance {d06:+.2f}")
    out(f"\nALL MARKS {'PASS' if allok else 'DO NOT PASS'}"); J['all_pass'] = bool(allok); return J

# ---------- the scoring ----------
BANDS = BL.BANDS; CHK = ('a', 'b', 'c', 'd', 'e')
CHK_LAB = dict(a='every half-day counted once', b='every airfield weighted alike', c='each airfield left out in turn', d='the airfields one by one', e='the eight airfields other than Newcastle, Leeds Bradford and Liverpool together')
LAB = dict(D_low='AFTER less BEFORE, very low and low bottoms', D_verylow='the same, very low bottoms', D_mid='the same, middling bottoms', E_low='AFTER less AT, very low and low', F_low='the six hours after the bottom less the two hours up to it, very low and low', K='AFTER less BEFORE, very low and low less middling')
def score(out, shift=0, nboot=None):
    for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}")
    data = load_all(out); C, used, kept = E.select(data); bots = BL.find_bottoms(data, kept); Rg = raw_gusts(data, kept); KEY = keys_of(Rg, kept); Wm = BL.weights_months(nboot); Wy = BL.weights_years(nboot)
    R = BL.events_from(bots, used, kept, shift=shift); S = Study(R, Rg, kept, KEY, Wm, Wy); P = S.P; pc = S.pc; J = {}
    out(f"\n(1) The events: {len(R['s'])} at {len(kept)} airfields; IN (BEFORE and AFTER each of 8 reports or more): {int(P['ok'].sum())}; by class (very low, low, middling, high): " + ', '.join(str(int((P['ok'] & (pc == k)).sum())) for k in range(4)) + f"; in for E: {int(P['ok_at'].sum())}; in for F: {int(P['ok_b'].sum())}; rows: {len(P['ev'])}")
    F = S.figures(); J['figures'] = {k: cl(v) for k, v in F.items()}
    out('\n(2) The figures (like-with-like differences of the share of gust reports, in reports in 100)')
    for k in FIGS: out(f"   {k} ({LAB[k]}): {fmd(F[k])}; events {F[k]['ev']}" + (f" and {F[k]['ev2']}" if 'ev2' in F[k] else ''))
    out('\n(3) The lines'); lines = {}
    def line(name, key, what):
        okv = None if F[key]['ev'] < 300 else bool(upd(F[key])); lines[name] = okv; out(f"   {name}: {'NOT SCORED (under the floor)' if okv is None else ('HELD' if okv else 'FAILED')}. {key} {fmd(F[key])} (the line: above nought and clear{what})")
    line('L1', 'D_low', ''); line('L2', 'D_verylow', '; hangs on L1'); line('L3', 'E_low', ''); line('L3b', 'F_low', ''); line('L4', 'K', ''); line('L6', 'D_mid', '')
    J['lines'] = lines; out(f"\n   Held {sum(1 for v in lines.values() if v is True)} of {sum(1 for v in lines.values() if v is not None)} lines scored.")
    out('\n(4) The checks that decide, for each figure (its sign taken from the figure itself)'); J['checks'] = {}
    for k in FIGS:
        Ck = S.checks(k); s = 1 if F[k]['v'] > 0 else -1; vc, big, ab = verdict_checks(Ck, s=s); lo = Ck['left_out']; worst = min(lo, key=lambda n: s * lo[n]['v'])
        J['checks'][k] = dict(verdict=vc, once=cl(Ck['once']), alike=cl(Ck['alike']), each=Ck['each'], left_out={n: cl(d) for n, d in lo.items()}, eight=cl(Ck['eight']), three=cl(Ck['three']), big=big, same_sign=ab, sign=s)
        out(f"   {k} ({'above' if s > 0 else 'below'} nought{', clear' if (upd(F[k]) or downd(F[k])) else ', NOT clear'}):")
        out(f"      (a) {CHK_LAB['a']}: {'PASSES' if vc['a'] else 'FAILS'}: {fmd(Ck['once'])}")
        out(f"      (b) {CHK_LAB['b']}: {'PASSES' if vc['b'] else 'FAILS'}: {Ck['alike']['v']:+.2f} (range {Ck['alike']['range'][0]:+.2f} to {Ck['alike']['range'][1]:+.2f}; {Ck['alike']['n']} airfields)")
        out(f"      (c) {CHK_LAB['c']}: {'PASSES' if vc['c'] else 'FAILS'}: clear with the same sign in {sum(clear_as(d, s) for d in lo.values())} of {len(lo)}; the weakest without {worst}: {lo[worst]['v']:+.2f} (range {lo[worst]['range'][0]:+.2f} to {lo[worst]['range'][1]:+.2f}); all: " + '; '.join(f"{n} {d['v']:+.2f} ({d['range'][0]:+.2f} to {d['range'][1]:+.2f})" for n, d in lo.items()))
        out(f"      (d) {CHK_LAB['d']}: {'VOID (no airfield with 300 events)' if vc['d'] is None else ('PASSES' if vc['d'] else 'FAILS')}: of {len(big)} airfields with 300 events or more, {ab} have the sign of the whole; clear the other way: {sum(clear_as(Ck['each'][n], -s) for n in big)}; each: " + '; '.join(f"{n} {Ck['each'][n]['v']:+.2f} ({Ck['each'][n]['range'][0]:+.2f} to {Ck['each'][n]['range'][1]:+.2f}; events {Ck['each'][n]['ev']})" if Ck['each'][n]['ev'] >= 300 else f"{n}: under the floor ({Ck['each'][n]['ev']} events)" for n in Ck['each']))
        out(f"      (e) {CHK_LAB['e']}: {'PASSES' if vc['e'] else 'FAILS'}: {fmd(Ck['eight'])}; the three together: {fmd(Ck['three'])}")
    out('\n(5) Printed beside, as the sheet promised (not scored)'); beside = {}
    def fl(Fx): return fmd(Fx) + f"; events {Fx['ev']}" if Fx['ev'] >= 300 else f"under the floor ({Fx['ev']} events): no figure"
    out('   (a) By class and by finer band of the bottom: D (AFTER less BEFORE), D0 (the same without the direction in the stratum), E (AFTER less AT), F (from the bottom)'); beside['classes'] = {}
    pbr = R['pb'][P['ev']]
    for lab, m in [('very low', S.cls('verylow')), ('low (983 to 995)', S.cls('onlylow')), ('middling', S.cls('mid')), ('high', S.cls('high')), ('very low and low', S.cls('low'))] + [(lab, (pbr >= a) & (pbr <= b)) for lab, a, b in BANDS]:
        def f_(fig, key=None):
            mm = m & (S.rok if fig == 'D' else (S.rok_at if fig == 'E' else S.rok_b)); a_ = mm & (S.win == (4 if fig == 'F' else 2)); b_ = mm & (S.win == {'D': 0, 'E': 1, 'F': 3}[fig]); o = sdiff(S.key if key is None else key, S.g, a_, b_, S.cell, Wm, Wy); o['ev'] = int(len(np.unique(P['ev'][a_]))); return o
        d = dict(D=f_('D'), D0=f_('D', S.key0), E=f_('E'), F=f_('F')); beside['classes'][lab] = {k: cl(v) for k, v in d.items()}
        out(f"      {lab}: D {fl(d['D'])} | D0 {fl(d['D0'])} | E {fl(d['E'])} | F {fl(d['F'])}")
    out('   (b) D_low, E_low, F_low (very low and low) and D_mid (middling) apart'); beside['splits'] = {}
    def split(lab, rmask):
        d = dict(D_low=S.any('D_low', only=rmask), E_low=S.any('E_low', only=rmask), F_low=S.any('F_low', only=rmask), D_mid=S.any('D_mid', only=rmask)); beside['splits'][lab] = {k: cl(v) for k, v in d.items()}
        out(f"      {lab}: D_low {fl(d['D_low'])} | E_low {fl(d['E_low'])} | F_low {fl(d['F_low'])} | D_mid {fl(d['D_mid'])}")
    ev = P['ev']; three = np.isin(S.rst, [i for i, st in enumerate(kept) if NAME[st] in THREE]); split('Newcastle, Leeds Bradford and Liverpool together', three); split('the other eight airfields together', ~three)
    for h, lab in ((1, 'April to September'), (0, 'October to March')): split(lab, R['half'][ev] == h)
    split('2000 to 2012', R['year'][ev] <= 12); split('2013 to 2025', R['year'][ev] >= 13); split('sign before noon', (R['ts'][ev] % 1440) < 720); split('sign after noon', (R['ts'][ev] % 1440) >= 720)
    lag = (R['ts'] - R['tb'])[ev]
    for lab, m_ in (('the sign under 2 hours after the bottom', lag < 120), ('2 to 4 hours', (lag >= 120) & (lag <= 240)), ('over 4 hours', lag > 240)): split(lab, m_)
    split('falls of 8 hPa or more only', R['fall'][ev] >= 8)
    out('   (c) Where the weight of D_low lies (the share of the strata\' weights n_a n_b / (n_a + n_b)), and D_low on parts of the rows')
    a_, b_ = S.sides('D', 'low'); m = a_ | b_; u, inv = np.unique(S.key[m], return_inverse=True); na = np.bincount(inv[a_[m]], minlength=len(u)); nb = np.bincount(inv[b_[m]], minlength=len(u)); wt = np.where((na > 0) & (nb > 0), na * nb / np.maximum(na + nb, 1), 0.0); dir_u = (u // NS) % NSEC; sc_u = u % NS
    tw_u = np.where(dir_u < 36, (((dir_u + 1) * 10 + 15) % 360) // 30, 12); nm = ['360', '030', '060', '090', '120', '150', '180', '210', '240', '270', '300', '330', 'calm or variable']; w12 = wt * (sc_u >= 12); deg_u = (dir_u + 1) * 10
    out('      by mean speed, in 100: ' + '; '.join(f"{lab} {100 * wt[(sc_u >= a) & (sc_u <= b)].sum() / wt.sum():.1f}" for lab, a, b in (('under 12 knots', 0, 11), ('12 to 16', 12, 16), ('17 to 21', 17, 21), ('22 or more', 22, 27))))
    out('      of the weight at 12 knots or more, by twelfth of the compass, in 100: ' + ' '.join(f"{nm[k]}:{100 * w12[tw_u == k].sum() / w12.sum():.1f}" for k in range(13)) + f"; on winds from 200 to 250 degrees {100 * w12[(dir_u < 36) & (deg_u >= 200) & (deg_u <= 250)].sum() / w12.sum():.0f}; from 290 round to 040 {100 * w12[(dir_u < 36) & ((deg_u >= 290) | (deg_u <= 40))].sum() / w12.sum():.0f}")
    beside['weights'] = dict(by_speed=[float(wt[(sc_u >= a) & (sc_u <= b)].sum() / wt.sum()) for a, b in ((0, 11), (12, 16), (17, 21), (22, 27))], by_twelfth_12=[float(w12[tw_u == k].sum() / w12.sum()) for k in range(13)]); beside['parts'] = {}
    def part(lab, rmask):
        d = dict(D_low=S.any('D_low', only=rmask), D_mid=S.any('D_mid', only=rmask)); beside['parts'][lab] = {k: cl(v) for k, v in d.items()}; out(f"      rows {lab}: D_low {fl(d['D_low'])} | D_mid {fl(d['D_mid'])}")
    part('of 12 knots or more', S.sc >= 12); part('of 17 knots or more', S.sc >= 17); part('under 12 knots', S.sc < 12); dgr = (S.dirc + 1) * 10; isd = S.dirc < 36
    for lab, mk in (('from 150 to 200 degrees', isd & (dgr >= 150) & (dgr <= 200)), ('from 210 to 250', isd & (dgr >= 210) & (dgr <= 250)), ('from 260 to 280', isd & (dgr >= 260) & (dgr <= 280)), ('from 290 round to 040', isd & ((dgr >= 290) | (dgr <= 40)))): part(lab, mk)
    out('   (d) Plain shares (nothing held equal)'); beside['plain'] = {}
    for lab, c_ in (('very low and low', 'low'), ('very low', 'verylow'), ('middling', 'mid'), ('high', 'high')):
        cm = S.cls(c_) & S.rok; sh = [100 * S.g[cm & (S.win == w_)].mean() for w_ in (0, 1, 2)]; sp_ = []
        evs = np.flatnonzero(P['ok'] & {'low': pc <= 1, 'verylow': pc == 0, 'mid': pc == 2, 'high': pc == 3}[c_]); anyg = np.zeros((len(R['s']), 3)); np.add.at(anyg, (ev[cm & (S.win <= 2)], S.win[cm & (S.win <= 2)]), S.g[cm & (S.win <= 2)])
        pb_, pa_ = 100 * (anyg[evs, 0] > 0).mean(), 100 * (anyg[evs, 2] > 0).mean(); pl = mean_of(100 * ((anyg[:, 2] > 0).astype(float) - (anyg[:, 0] > 0)), R['cell'], np.isin(np.arange(len(R['s'])), evs), Wm, Wy)
        beside['plain'][lab] = dict(before=sh[0], at=sh[1], after=sh[2], ev_before=pb_, ev_after=pa_, P=clean(pl)); out(f"      {lab}: gust reports in 100 rows BEFORE {sh[0]:.1f}, AT {sh[1]:.1f}, AFTER {sh[2]:.1f}; events in 100 with a gust report BEFORE {pb_:.1f}, AFTER {pa_:.1f}; their difference {fm(pl)} (where nothing is there it leans by +1.0)")
    out('   (e) The curves: hour by hour from 12 hours before to 12 after, the plain share of gust reports in 100 rows, and the mean of (gust flag less the all-weather share of the report\'s stratum) in 100; first about the bottom, then about the sign'); beside['curves'] = {}
    UQ = usual_q(Rg, used, kept, KEY)
    for lab, cm in (('very low and low', pc <= 1), ('middling', pc == 2)):
        for t0n, t0 in (('bottom', R['tb']), ('sign', R['ts'])):
            sg = np.zeros(24); sa = np.zeros(24); sn = np.zeros(24)
            for si, st in enumerate(kept):
                t, sp_, dg_, g_ = Rg[st]; c0 = lambda x: np.concatenate([[0.0], np.cumsum(x)]); cg = c0(g_); ca = c0(g_ - UQ[st]); m_ = np.flatnonzero((R['s'] == si) & cm & P['ok'])
                for k in range(24):
                    i_ = np.searchsorted(t, t0[m_] + 60 * (k - 12), 'right'); j_ = np.searchsorted(t, t0[m_] + 60 * (k - 11), 'right'); sg[k] += (cg[j_] - cg[i_]).sum(); sa[k] += (ca[j_] - ca[i_]).sum(); sn[k] += (j_ - i_).sum()
            beside['curves'][f'{lab}, {t0n}'] = dict(share=[float(100 * a / b) for a, b in zip(sg, sn)], anomaly=[float(100 * a / b) for a, b in zip(sa, sn)])
            out(f"      {lab}, about the {t0n}: share " + ' '.join(f"{100 * a / b:.1f}" for a, b in zip(sg, sn)) + ' | less the usual ' + ' '.join(f"{100 * a / b:+.1f}" for a, b in zip(sa, sn)))
    J['beside'] = beside; return J

# ---------- count ----------
def count(out):
    out('Count mode: how the reports give gusts, in all weather; the strata; the rows of the windows. Nothing here sets a gust beside a turn of the barometer.')
    if not os.path.exists(B + 'cache/gust.npz'): gd = read_gusts(out); save_cache(gd)
    data = load_all(out); C, used, kept = E.select(data); Rg = raw_gusts(data, kept); KEY = keys_of(Rg, kept)
    out(f"\n(1) Airfields kept and years used as in the study of the couplet's other form ({len(kept)}): " + ', '.join(NAME[s] for s in kept))
    tot = totg = 0; per = {}; bysc = np.zeros((NS, 2)); west = {}; south = {}
    for si, st in enumerate(kept):
        t, sp, dg, g = Rg[st]; u = used[st][YEAR_OF[np.clip(t // 1440, 0, NDAYS - 1)]]; per[st] = (int(u.sum()), float(g[u].sum())); tot += int(u.sum()); totg += g[u].sum(); sc = speed_class(sp)
        bysc[:, 0] += np.bincount(sc[u], minlength=NS); bysc[:, 1] += np.bincount(sc[u], weights=g[u], minlength=NS); b = u & (sp >= 15) & (sp <= 19)
        west[st] = (int((b & (dg >= 240) & (dg <= 290)).sum()), float(g[b & (dg >= 240) & (dg <= 290)].sum())); south[st] = (int((b & (dg >= 150) & (dg <= 230)).sum()), float(g[b & (dg >= 150) & (dg <= 230)].sum()))
    out(f"\n(2) Reports of the used years with a mean speed: {tot}; with a gust {int(round(totg))} ({100 * totg / tot:.2f} in 100). A gust is given when it is 10 knots or more above the mean speed.")
    out('   by airfield, in 100: ' + '; '.join(f"{NAME[st]} {100 * per[st][1] / per[st][0]:.2f}" for st in kept))
    labs = [str(k) for k in range(25)] + ['25-26', '27-29', '30+']; out('   by class of the mean speed, in 100 (reports): ' + '; '.join(f"{labs[k]}: {100 * bysc[k, 1] / max(bysc[k, 0], 1):.1f} ({int(bysc[k, 0])})" for k in range(NS)))
    out('   THE QUARTER OF THE WIND, in all weather: gust reports in 100 at a mean speed of 15 to 19 knots, from the west (240 to 290 degrees) and from the south (150 to 230): ' + '; '.join(f"{NAME[st]} {100 * west[st][1] / max(west[st][0], 1):.1f} ({west[st][0]}) and {100 * south[st][1] / max(south[st][0], 1):.1f} ({south[st][0]})" for st in kept))
    ncell = 0; thin = 0
    for si, st in enumerate(kept):
        t = Rg[st][0]; u = used[st][YEAR_OF[np.clip(t // 1440, 0, NDAYS - 1)]]; n = np.bincount(KEY[st][0][u] - si * 2 * NSEC * NS, minlength=2 * NSEC * NS); ncell += int((n > 0).sum()); thin += int(n[n < 20].sum())
    out(f"   the strata (airfield x half-year x direction in tens of degrees, with a class for calm and variable winds, x speed class): {len(kept)} x 2 x {NSEC} x {NS} = {len(kept) * 2 * NSEC * NS}, of which {ncell} hold a report; reports in strata of fewer than 20: {thin} ({100 * thin / tot:.2f} in 100)")
    bots = BL.find_bottoms(data, kept); R = BL.events_from(bots, used, kept); pc = BL.pclass(R); P = rows_of(R, Rg, kept)
    out(f"\n(3) The events are those of the other study (its count, sealed): {len(R['s'])}; by class (very low, low, middling, high): " + ', '.join(str(int((pc == k).sum())) for k in range(4)))
    out(f"   with BEFORE and AFTER each of 8 reports or more: {int(P['ok'].sum())}; by class: " + ', '.join(str(int((P['ok'] & (pc == k)).sum())) for k in range(4)) + f"; of those, with AT of 3 reports or more: {int(P['ok_at'].sum())}; with the two hours up to the bottom of 3 and the six after it of 8: {int(P['ok_b'].sum())}")
    low = pc <= 1; out('   very low and low events with both windows, by airfield: ' + '; '.join(f"{NAME[st]} {int((P['ok'] & low & (R['s'] == i)).sum())}" for i, st in enumerate(kept)) + '; middling: ' + '; '.join(f"{NAME[st]} {int((P['ok'] & (pc == 2) & (R['s'] == i)).sum())}" for i, st in enumerate(kept)))
    out('   (4) THE ROWS (reports in windows; speeds and directions only, which the other study has seen; no gust):')
    key = np.zeros(len(P['ev']), dtype=np.int64); key0 = key.copy(); spd = np.zeros(len(P['ev'])); sec = np.zeros(len(P['ev']), dtype=np.int64)
    for si, st in enumerate(kept): m = P['st'] == si; r = P['ri'][m]; key[m] = KEY[st][0][r]; key0[m] = KEY[st][1][r]; spd[m] = Rg[st][1][r]; sec[m] = twelfth(Rg[st][2][r])
    rpc = pc[P['ev']]; rok = P['ok'][P['ev']]
    for lab, cm in (('very low and low', rpc <= 1), ('very low', rpc == 0), ('middling', rpc == 2)):
        a = cm & rok & (P['win'] == 2); b = cm & rok & (P['win'] == 0)
        for kk, kl in ((key, 'with the direction'), (key0, 'without it')):
            ua = np.unique(kk[a]); ub = np.unique(kk[b]); both = np.intersect1d(ua, ub); ia = np.isin(kk[a], both); ib = np.isin(kk[b], both)
            out(f"      {lab}: rows AFTER {int(a.sum())}, BEFORE {int(b.sum())}; strata {kl}: {len(both)} hold rows of both; in them lie {100 * ia.mean():.0f} in 100 of the rows AFTER and {100 * ib.mean():.0f} in 100 of the rows BEFORE; of the rows of 12 knots or more: {100 * ia[spd[a] >= 12].mean():.0f} and {100 * ib[spd[b] >= 12].mean():.0f}")
    a = (rpc <= 1) & rok & (P['win'] == 2); b = (rpc <= 1) & rok & (P['win'] == 0); nm = ['360', '030', '060', '090', '120', '150', '180', '210', '240', '270', '300', '330', 'calm or variable']
    out('      very low and low, rows of 12 knots or more by twelfth of the compass, in 100: AFTER ' + ' '.join(f"{nm[k]}:{100 * ((sec[a] == k) & (spd[a] >= 12)).sum() / max((spd[a] >= 12).sum(), 1):.0f}" for k in range(13)) + ' | BEFORE ' + ' '.join(f"{nm[k]}:{100 * ((sec[b] == k) & (spd[b] >= 12)).sum() / max((spd[b] >= 12).sum(), 1):.0f}" for k in range(13)))
    a = (rpc <= 1) & rok & (P['win'] == 2); b = (rpc <= 1) & rok & (P['win'] == 0); m = a | b; u, inv = np.unique(key[m], return_inverse=True); na = np.bincount(inv[a[m]], minlength=len(u)); nb = np.bincount(inv[b[m]], minlength=len(u)); wt = np.where((na > 0) & (nb > 0), na * nb / np.maximum(na + nb, 1), 0.0)
    dir_u = (u // NS) % NSEC; sc_u = u % NS; deg_u = (dir_u + 1) * 10; w12 = wt * (sc_u >= 12)
    out('      WHAT WINDS THE CHIEF FIGURE WILL SPEAK FOR (the strata\'s weights n_a n_b / (n_a + n_b) of the very low and low, from counts of rows alone): by mean speed, in 100: ' + '; '.join(f"{lab} {100 * wt[(sc_u >= a_) & (sc_u <= b_)].sum() / wt.sum():.1f}" for lab, a_, b_ in (('under 12 knots', 0, 11), ('12 to 16', 12, 16), ('17 to 21', 17, 21), ('22 or more', 22, 27)))
        + f"; of the weight at 12 knots or more: on winds from 150 to 190 degrees {100 * w12[(dir_u < 36) & (deg_u >= 150) & (deg_u <= 190)].sum() / w12.sum():.0f} in 100; from 200 to 250 {100 * w12[(dir_u < 36) & (deg_u >= 200) & (deg_u <= 250)].sum() / w12.sum():.0f}; from 260 to 280 {100 * w12[(dir_u < 36) & (deg_u >= 260) & (deg_u <= 280)].sum() / w12.sum():.0f}; from 290 round to 040 {100 * w12[(dir_u < 36) & ((deg_u >= 290) | (deg_u <= 40))].sum() / w12.sum():.0f}")
    dg_r = np.zeros(len(P['ev']))
    for si, st in enumerate(kept): m_ = P['st'] == si; dg_r[m_] = Rg[st][2][P['ri'][m_]]
    hi = spd >= 12; out(f"      of the rows AFTER of 12 knots or more, {100 * ((dg_r[a & hi] >= 290) | ((dg_r[a & hi] >= 10) & (dg_r[a & hi] <= 40))).mean():.0f} in 100 blow from 290 round to 040; of the rows BEFORE, {100 * ((dg_r[b & hi] >= 290) | ((dg_r[b & hi] >= 10) & (dg_r[b & hi] <= 40))).mean():.0f}")
    out('   (no report\'s gust has been looked at beside any turn)')

# ---------- small checks ----------
def self_checks():
    res = []
    def chk(name, ok): res.append((name, bool(ok)))
    chk('the gust of a wind group: 24015G27KT gives 27, 24015KT none, VRB03KT none', gust_of('EGLL 010050Z 24015G27KT 9999') == (27, 0) and gust_of('EGLL 010050Z 24015KT 9999') == (-1, 0) and gust_of('EGLL 010050Z AUTO VRB03KT 9999') == (-1, 1))
    chk('speed classes: 0 and 24 their own; 25 and 26 one; 27 to 29 one; 30 and 45 one', list(speed_class([0, 24, 25, 26, 27, 29, 30, 45])) == [0, 24, 25, 25, 26, 26, 27, 27])
    key = np.array([5, 5, 5, 5, 7, 7, 9]); g = np.array([1, 0, 1, 1, 0, 1, 1.0]); a_ = np.array([1, 1, 0, 0, 1, 0, 1], dtype=bool); cell = np.zeros(7, dtype=np.int64); W1 = np.ones((3, 312)); W2 = np.ones((3, NY))
    d = sdiff(key, g, a_, ~a_, cell, W1, W2); chk('the like-with-like difference: two strata with both sides (weights 1 and 1/2), a third with one side left out: (1 x (50 - 100) + 1/2 x (0 - 100)) / 1.5 = -66.67', abs(d['v'] + 200 / 3) < 1e-9 and d['strata'] == 2 and abs(d['e'] - 100 / 3) < 1e-9 and abs(d['r'] - 100) < 1e-9)
    d = sdiff(key, g, a_, ~a_, cell, W1, W2, w=np.array([1, 1, 1, 1, 1, 1, 1.0]) * 2); chk('the same with every weight doubled: the same', abs(d['v'] + 200 / 3) < 1e-9)
    k4 = np.array([1, 1, 1, 1, 2, 2, 2]); g4 = np.array([1, 0, 0, 0, 1, 1, 1.0]); la = np.array([1, 0, 0, 0, 1, 0, 0], dtype=bool); lb = np.array([0, 1, 0, 0, 0, 1, 0], dtype=bool); ma = np.array([0, 0, 1, 0, 0, 0, 1], dtype=bool); mb = np.array([0, 0, 0, 1, 0, 0, 0], dtype=bool)
    d = kdiff(k4, g4, la, lb, ma, mb, cell, W1, W2); chk('low less middling: only the stratum with rows of all four kinds counts: (100 - 0) - (0 - 0) = 100', abs(d['v'] - 100) < 1e-9 and d['strata'] == 1)
    chk('directions: 010 the first class, 020 the second, 350 the 35th, 360 the 36th; a calm and a variable wind a class of their own', list(sector(np.array([10, 20, 350, 360, 0, -2]))) == [0, 1, 34, 35, 36, 36])
    return res

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    os.makedirs(B + 'out', exist_ok=True); lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    if mode == 'count':
        for name, ok in self_checks(): out(f"   check: {name}: {'passes' if ok else 'FAILS'}")
        count(out); open(B + 'out/count.out', 'w').write('\n'.join(lines_) + '\n')
    elif mode == 'worlds':
        J = worlds(out); open(B + 'out/worlds.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/worlds.json', 'w'), indent=1, default=float)
    elif mode == 'rehearse':
        k = int(sys.argv[2]); assert k != 0, 'a rehearsal is on the barometer of another year'
        out(f'A DRESS REHEARSAL, not the real pairing: the gusts beside the turns of the barometer {k:+d} years (365 days each) away.')
        J = score(out, shift=365 * k * DAY, nboot=400); open(B + 'out/rehearse.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/rehearse.json', 'w'), indent=1, default=float)
    elif mode == 'real':
        assert os.path.exists(B + 'SEALED-AT'), 'the sheet is not sealed: the real pairing is not reckoned'
        out('The real pairing: the gusts beside the turns of the barometer of their own hours. The sheet was sealed at ' + open(B + 'SEALED-AT').read().strip() + '.')
        J = score(out); open(B + 'out/real.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/real.json', 'w'), indent=1, default=float)
    else: print('squall.py count | worlds | rehearse K | real'); sys.exit(2)
