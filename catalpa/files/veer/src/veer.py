# veer.py: "A veering wind indicates fair weather, a backing wind foul weather", scored as the sheet says (sheet/expectations-veer.md, as mended).
# Written after the mend of the sheet, rule by rule from its words.
#   veer.py count        looks of each kind by airfield and year, the used years and kept stations; no turn set beside rain   -> out/looks-by-year.out
#   veer.py worlds [n]   the sheet's made-up worlds with their pass marks (n worlds each; the sheet's number is 600)         -> out/worlds.out, worlds.json
#   veer.py real         the reports of ~/seven/data/raw, scored (needs SEALED-AT)                                           -> out/real.out, real.json
# The reading of one report (time, usable, wet, wind) is the sealed east-wind study's, by its own functions (~/east/src/east.py).
import os, sys, csv, glob, json, datetime, multiprocessing
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread a process: the machine is shared
import numpy as np
H = os.path.expanduser; B = H('~/veer/'); sys.path.insert(0, H('~/east/src'))
import east as E
S7 = E.S7; STATIONS = E.STATIONS; NY, NDAYS, Y0, D0 = E.NY, E.NDAYS, E.Y0, E.D0; YEAR_OF, MONTH_OF = E.YEAR_OF, E.MONTH_OF; NAME = E.NAME
SEED_M, SEED_Y = 20261216, 20261217; NBOOT = 2000
BACK, VEER, STEADY, SLIGHT, NOTURN = 0, 1, 2, 3, 4; CLASS = ['backed', 'veered', 'steady', 'slight', 'no turn']
NONE, DRY, JUSTDRY, WET = 0, 1, 2, 3; KIND = ['of no kind', 'dry', 'just dry', 'wet']

# ---------- the reports ----------
def recent_of(metar):
    """The text of a report -> it carries a group of recent falling water: a token of letters beginning RE and naming one of the kinds of WET (RERA, RESHRA, REDZ, RESN ...).
    Read from the text because the archive's wxcodes column carries no such group (counted before the seal: none in 5.5 million rows)."""
    for g in metar.split():
        g = g.rstrip('=')
        if g.startswith('RE') and g.isalpha() and any(k in g[2:] for k in E.FALLING): return True
    return False
def read_real(out):
    """As east.read_real (the same rules for time, usable, wet and wind, by the same functions), with one mark more: re, a group of recent falling water."""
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
                    for off in (60, 0):
                        cand = tc - off; summer = any(a <= cand < b for a, b in S7.BST)
                        if summer != (off == 60): continue
                        u = S7.D0_DT + datetime.timedelta(minutes=cand)
                        if m and (int(m.group(1)), int(m.group(2)), int(m.group(3))) == (u.day, u.hour, u.minute): t = cand; break
                        if t is None: t = cand
                    if t is None: t = tc
                    if usable:
                        u = S7.D0_DT + datetime.timedelta(minutes=t)
                        if not m or (int(m.group(1)), int(m.group(2)), int(m.group(3))) != (u.day, u.hour, u.minute): usable = False; nbad += 1
                    if usable and st == 'EGLL' and day in seen: usable = False
                    v = (int(E.wet_of(wx)), int(E.wet_of(wx, ('RA', 'DZ'))), int(recent_of(metar)), deg, spd) if usable else (-1, -1, 0, E.NOGROUP, -1)
                    if t in rec:
                        o = rec[t]; rec[t] = v if o[0] < 0 else (o if v[0] < 0 else (max(o[0], v[0]), max(o[1], v[1]), max(o[2], v[2])) + ((o[3], o[4]) if o[3] != E.NOGROUP else (v[3], v[4])))
                    else: rec[t] = v
        assert nbad <= nall / 1000, (st, nbad, nall)
        ts = np.array(sorted(rec)); v = np.array([rec[t] for t in ts]); data[st] = dict(t=ts, wet=v[:, 0], rd=v[:, 1], re=v[:, 2], deg=v[:, 3], spd=v[:, 4]); us = v[:, 0] >= 0
        out(f"   {st}: reports {len(ts)}; usable {int(us.sum())}; wet {int((v[:, 0] == 1).sum())}; with a group of recent falling water {int((v[:, 2] == 1).sum())}; a direction of 001 to 360 {int(((v[:, 3] >= 1) & (v[:, 3] <= 360))[us].sum())}")
    return data

# ---------- looks ----------
def turn_of(d_now, d_then):
    """The direction now less the direction then, the shorter way round, positive clockwise; 180 for a difference of exactly 180 (no sense)."""
    x = (np.asarray(d_now) - np.asarray(d_then) + 180) % 360 - 180; return np.where(x == -180, 180, x)
def class_of(turn, has, thr=30):
    """BACKED -thr or beyond; VEERED +thr or beyond; STEADY -10 to +10; SLIGHT more than 10 and less than thr either way; NOTURN where the turn is not defined or exactly 180."""
    c = np.full(len(turn), SLIGHT); c[turn <= -thr] = BACK; c[turn >= thr] = VEER; c[np.abs(turn) <= 10] = STEADY; c[(~has) | (np.abs(turn) == 180)] = NOTURN; return c
def nearest(tt, target, near=20):
    """Index of the usable report nearest to the target time and within `near` minutes of it (of two equally near, the earlier); found or not."""
    j = np.searchsorted(tt, target, 'left'); lo = np.clip(j - 1, 0, len(tt) - 1); hi = np.clip(j, 0, len(tt) - 1); dlo = np.abs(tt[lo] - target); dhi = np.abs(tt[hi] - target)
    return np.where(dhi < dlo, hi, lo), np.minimum(dlo, dhi) <= near

def looks(d, kind='wet', span=180, minspd=4, thr=30, turn='ends', recent=False, ahead=24):
    """The looks of one station: the first usable report of each clock hour. Arrays over all its looks.
    turn: 'ends' (now less then, the shorter way), 'steps' (the sum of the steps from report to report), 'lasting' (two three-hour halves of one sense)."""
    ok = d[kind] >= 0; tt = d['t'][ok]; ss = (d[kind][ok] == 1).astype(np.int64); dg = d['deg'][ok]; sp = d['spd'][ok]; cw = np.concatenate([[0], np.cumsum(ss)])
    _, idx = np.unique(tt // 60, return_index=True); t = tt[idx]; good = (dg >= 1) & (dg <= 360) & (sp >= minspd)
    then, found = nearest(tt, t - span); has = found & good[idx] & good[then]; tn = turn_of(dg[idx], dg[then])
    if turn == 'ends': cls = class_of(tn, has, thr)
    elif turn == 'steps':
        step = np.zeros(len(tt), dtype=np.int64); bad = np.ones(len(tt), dtype=np.int64); s1 = turn_of(dg[1:], dg[:-1]); g1 = good[1:] & good[:-1] & (np.abs(s1) != 180); step[1:] = np.where(g1, s1, 0); bad[1:] = (~g1).astype(np.int64)
        cs = np.cumsum(step); cb = np.cumsum(bad); tn = cs[idx] - cs[then]; has = found & (then < idx) & ((cb[idx] - cb[then]) == 0); cls = class_of(np.clip(tn, -179, 179), has, thr)
    elif turn == 'lasting':
        t0 = tt[then]; then2, found2 = nearest(tt, t - 2 * span); has2 = has & found2 & good[then2] & (np.abs(tn) != 180); t2 = turn_of(dg[then], dg[then2]); has2 &= np.abs(t2) != 180
        cls = np.full(len(t), SLIGHT); cls[(tn <= -20) & (t2 <= -20)] = BACK; cls[(tn >= 20) & (t2 >= 20)] = VEER; cls[(np.abs(tn) <= 10) & (np.abs(t2) <= 10)] = STEADY; cls[~has2] = NOTURN; has = has2
    else: raise ValueError(turn)
    cwo = cw if not recent else np.concatenate([[0], np.cumsum(((ss == 1) | (d['re'][ok] == 1)).astype(np.int64))])          # the hours AFTER a look only
    a = np.searchsorted(tt, t[:, None] + 60 * np.arange(ahead + 1)[None, :], 'right'); n = np.diff(a, axis=1)          # ahead = 12 in the made-up worlds, which need no look through 24 hours
    wet = np.diff(cwo[a], axis=1) > 0; c12 = (n[:, :12] >= 1).all(axis=1); c24 = (n >= 1).all(axis=1)
    i0 = np.searchsorted(tt, t - 180, 'left'); nb = idx - i0; wb = cw[idx] - cw[i0]; look = np.full(len(t), NONE)          # the three hours before: from t - 180, itself included, to just before t
    look[c12 & (ss[idx] == 0) & (nb >= 5) & (wb == 0)] = DRY; look[c12 & (ss[idx] == 0) & (wb >= 1)] = JUSTDRY; look[c12 & (ss[idx] == 1)] = WET
    return dict(t=t, cls=cls, turn=np.where(has, tn, 0), deg=np.where(good[idx], dg[idx], 0), deg_then=np.where(found & good[then], dg[then], 0), spd=sp[idx], c12=c12, c24=c24, look=look, wet=wet)

def used_years(L):
    """A station-year is USED if each of the eight stretches of the day has at least 300 complete looks in it."""
    t = L['t']; ins = (t >= 0) & (t < NDAYS * 1440) & L['c12']; y = YEAR_OF[np.clip(t[ins] // 1440, 0, NDAYS - 1)]; st = (t[ins] % 1440) // 180
    return (np.bincount(y * 8 + st, minlength=NY * 8).reshape(NY, 8) >= 300).all(axis=1)
def select(data, ahead=24):
    """The looks of every station by the sheet's own definitions; the used years; the kept stations (at least 10 used years)."""
    L = {st: looks(d, ahead=ahead) for st, d in data.items()}; used = {st: used_years(L[st]) for st in L}; kept = [st for st in L if used[st].sum() >= 10]; return L, used, kept
def flat(L, used, kept):
    """One row a look, for the looks of the used years of the kept stations."""
    P = {k: [] for k in ('s', 'cell', 'month', 'hour', 'spdc', 'd10', 'd10t', 'cls', 'look', 'turn', 'c12', 'c24', 'deg', 'deg_then', 'rain6', 'rain12', 'rain24', 'w12', 'dry24')}
    for i, st in enumerate(kept):
        l = L[st]; t = l['t']; ins = (t >= 0) & (t < NDAYS * 1440); day = np.clip(t // 1440, 0, NDAYS - 1); y = YEAR_OF[day]; m = MONTH_OF[day]; sel = ins & used[st][y]; w = l['wet'][sel]
        sp = l['spd'][sel]; spdc = np.where(sp >= 15, 3, np.where(sp >= 10, 2, np.where(sp >= 7, 1, 0)))
        for k, v in (('s', np.full(int(sel.sum()), i)), ('cell', (y * 12 + m)[sel]), ('month', m[sel]), ('hour', ((t % 1440) // 60)[sel]), ('spdc', spdc), ('d10', (l['deg'][sel] + 9) // 10), ('d10t', (l['deg_then'][sel] + 9) // 10), ('cls', l['cls'][sel]), ('look', l['look'][sel]), ('turn', l['turn'][sel]), ('c12', l['c12'][sel]), ('c24', l['c24'][sel]), ('deg', l['deg'][sel]), ('deg_then', l['deg_then'][sel]),
                     ('rain6', w[:, :6].any(axis=1).astype(float)), ('rain12', w[:, :12].any(axis=1).astype(float)), ('rain24', w.any(axis=1).astype(float)), ('w12', w[:, :12].sum(axis=1).astype(float)), ('dry24', (~w.any(axis=1)).astype(float))): P[k].append(v)
    P = {k: np.concatenate(v) for k, v in P.items()}; P['half'] = ((P['month'] >= 3) & (P['month'] <= 8)).astype(np.int64); P['stretch'] = P['hour'] // 3; P['nst'] = len(kept); return P

# ---------- the figures ----------
def weights_months(seed=SEED_M, nboot=None): rng = np.random.default_rng(seed); return rng.multinomial(NY * 12, np.full(NY * 12, 1.0 / (NY * 12)), size=nboot or NBOOT).astype(float)          # [B, 312]
def weights_years(seed=SEED_Y, nboot=None): rng = np.random.default_rng(seed); return rng.multinomial(NY, np.full(NY, 1.0 / NY), size=nboot or NBOOT).astype(float)                                  # [B, 26]
r95 = E.r95
def diff(P, strata, m1, m2, val, Wm, Wy, ratio=False):
    """Class 1 less class 2 of `val`, within the strata, combined with the weights n1 n2 / (n1 + n2); the two weighted means; the range (from the lower of the two
    lower ends to the higher of the two upper ends: redrawings of months, of years). Only strata that hold both classes can carry weight."""
    u, inv = np.unique(strata[m1 | m2], return_inverse=True); s1 = inv[m1[m1 | m2]]; s2 = inv[m2[m1 | m2]]; ns = len(u)
    if ns == 0 or m1.sum() == 0 or m2.sum() == 0: nan = float('nan'); return dict(v=nan, e=nan, r=nan, q=nan, months=(nan, nan), years=(nan, nan), range=(nan, nan), qrange=(nan, nan), strata=0, n1=int(m1.sum()), n2=int(m2.sum()))
    both = (np.bincount(s1, minlength=ns) > 0) & (np.bincount(s2, minlength=ns) > 0); remap = np.cumsum(both) - 1; k1 = both[s1]; k2 = both[s2]; ns2 = int(both.sum())
    if ns2 == 0: nan = float('nan'); return dict(v=nan, e=nan, r=nan, q=nan, months=(nan, nan), years=(nan, nan), range=(nan, nan), qrange=(nan, nan), strata=0, n1=int(m1.sum()), n2=int(m2.sum()))
    c1 = P['cell'][m1][k1]; c2 = P['cell'][m2][k2]; i1 = remap[s1[k1]] * 312 + c1; i2 = remap[s2[k2]] * 312 + c2; v1 = val[m1][k1]; v2 = val[m2][k2]
    T = np.stack([np.bincount(i1, minlength=ns2 * 312), np.bincount(i1, weights=v1, minlength=ns2 * 312), np.bincount(i2, minlength=ns2 * 312), np.bincount(i2, weights=v2, minlength=ns2 * 312)]).reshape(4, ns2, 312).astype(np.float64)
    def est(N1, S1, N2, S2):
        b = (N1 > 0) & (N2 > 0); wt = np.where(b, N1 * N2 / np.where(b, N1 + N2, 1.0), 0.0); tot = wt.sum(axis=-1)
        with np.errstate(divide='ignore', invalid='ignore'): return (wt * S1 / np.where(N1 > 0, N1, 1.0)).sum(axis=-1) / tot, (wt * S2 / np.where(N2 > 0, N2, 1.0)).sum(axis=-1) / tot, b.sum(axis=-1)
    e, r, k = est(*T.sum(axis=2)); o = dict(v=float(e - r), e=float(e), r=float(r), q=float(e / r) if r else float('nan'), strata=int(k), n1=int(m1.sum()), n2=int(m2.sum()))
    Ty = T.reshape(4, ns2, NY, 12).sum(axis=3); res = {}
    for lab, W, TT in (('months', Wm, T), ('years', Wy, Ty)):
        de = []; qq = []; step = max(1, int(5e6 // max(ns2, 1)))
        for a in range(0, W.shape[0], step):
            Wc = W[a:a + step]; eb, rb, _ = est(*(Wc @ TT[j].T for j in range(4))); de.append(eb - rb)
            with np.errstate(divide='ignore', invalid='ignore'): qq.append(eb / rb)
        res[lab] = r95(np.concatenate(de)); res['q' + lab] = r95(np.concatenate(qq))
    o['months'], o['years'] = res['months'], res['years']; o['range'] = (min(res['months'][0], res['years'][0]), max(res['months'][1], res['years'][1])); o['qrange'] = (min(res['qmonths'][0], res['qyears'][0]), max(res['qmonths'][1], res['qyears'][1]))
    return o
def holds(F, x=0.0): return F['range'][0] <= x <= F['range'][1]
def above(F): return F['v'] > 0 and F['range'][0] > 0
def below(F): return F['v'] < 0 and F['range'][1] < 0
def sign(F): return '+' if above(F) else ('-' if below(F) else '0')

def measures(P, Wm, Wy, which=None):
    """The scored figures of the sheet (and F_then, the plain differences and F_BS, F_VS, G_VS without the speed, which are printed)."""
    S = P['nst']; cls, look = P['cls'], P['look']; Bk, Vr, St = cls == BACK, cls == VEER, cls == STEADY; dry, jd, wl = look == DRY, look == JUSTDRY, look == WET
    smh = (P['s'] * 12 + P['month']) * 24 + P['hour']; smhs = smh * 4 + P['spdc']; shd = ((P['s'] * 2 + P['half']) * 24 + P['hour']) * 37 + P['d10']; shdt = ((P['s'] * 2 + P['half']) * 24 + P['hour']) * 37 + P['d10t']
    ssd = ((P['s'] * 2 + P['half']) * 8 + P['stretch']) * 37 + P['d10']; one = np.zeros(len(cls), dtype=np.int64); night = (P['hour'] >= 3) & (P['hour'] <= 5); r12, w12 = P['rain12'], P['w12']
    spec = dict(F_BV=(smh, dry & Bk, dry & Vr, r12), F_night=(smh, dry & Bk & night, dry & Vr & night, r12), F_BS=(smhs, dry & Bk, dry & St, r12), F_VS=(smhs, dry & Vr, dry & St, r12), F_dir=(shd, dry & Bk, dry & Vr, r12), F_then=(shdt, dry & Bk, dry & Vr, r12),
                C_VB=(smh, jd & Vr, jd & Bk, r12), G_VB=(smh, wl & Vr, wl & Bk, w12), G_VS=(smhs, wl & Vr, wl & St, w12), G_dir=(ssd, wl & Vr, wl & Bk, w12),
                F_plain=(one, dry & Bk, dry & Vr, r12), F_BS_nospeed=(smh, dry & Bk, dry & St, r12), F_VS_nospeed=(smh, dry & Vr, dry & St, r12), G_VS_nospeed=(smh, wl & Vr, wl & St, w12))
    return {k: diff(P, *spec[k], Wm, Wy) for k in (which or spec)}
LINES = ('F1', 'F1n', 'F2', 'F3', 'F4', 'F5', 'C1', 'W1', 'W2', 'W3')
def lines_of(M):
    return dict(F1=above(M['F_BV']), F1n=above(M['F_night']), F2=above(M['F_BS']), F3=below(M['F_VS']), F4=bool(M['F_BV']['q'] >= 1.25), F5=above(M['F_dir']), C1=below(M['C_VB']), W1=below(M['G_VB']), W2=below(M['G_VS']), W3=below(M['G_dir']))
def by_stretch(P, Wm, Wy):
    cls, look = P['cls'], P['look']; smh = (P['s'] * 12 + P['month']) * 24 + P['hour']; return [diff(P, smh, (look == DRY) & (cls == BACK) & (P['stretch'] == k), (look == DRY) & (cls == VEER) & (P['stretch'] == k), P['rain12'], Wm, Wy) for k in range(8)]

def fmt(F, d=3): return f"{F['v']:+.{d}f} (range {F['range'][0]:+.{d}f} to {F['range'][1]:+.{d}f}; by months {F['months'][0]:+.{d}f} to {F['months'][1]:+.{d}f}, by years {F['years'][0]:+.{d}f} to {F['years'][1]:+.{d}f}); means {F['e']:.{d}f} and {F['r']:.{d}f}; looks {F['n1']} and {F['n2']}; strata with weight {F['strata']}"
def notclear(F, least, same, unit=''):
    lo, hi = F['range']; return same if (lo >= -least and hi <= least) else f"these reports cannot tell (range {lo:+.3f} to {hi:+.3f}{unit})"
def floor_ok(P, m1, m2):
    """Each class has at least 2,000 looks in all and at least 100 at each of 6 airfields."""
    return all(m.sum() >= 2000 and (np.bincount(P['s'][m], minlength=P['nst']) >= 100).sum() >= 6 for m in (m1, m2))

def score(data, out, Wm=None, Wy=None, beside=True):
    Wm = weights_months() if Wm is None else Wm; Wy = weights_years() if Wy is None else Wy; L, used, kept = select(data); J = {}
    out(f"   kept stations ({len(kept)} of {len(data)}): " + ', '.join(f"{st} ({int(used[st].sum())} years)" for st in kept) + ('; not kept: ' + ', '.join(st for st in data if st not in kept) if len(kept) < len(data) else '')); J['kept'] = {st: int(used[st].sum()) for st in kept}
    P = flat(L, used, kept); cls, look = P['cls'], P['look']; N = len(cls); J['looks'] = N; J['by_kind'] = {KIND[k]: int((look == k).sum()) for k in range(4)}; J['by_class'] = {CLASS[c]: int((cls == c).sum()) for c in range(5)}
    out(f"   looks in the used years of the kept stations: {N}; " + ', '.join(f"{KIND[k]} {J['by_kind'][KIND[k]]}" for k in (1, 2, 3, 0)) + '; by the turn: ' + ', '.join(f"{CLASS[c]} {J['by_class'][CLASS[c]]}" for c in range(5)))
    out('   the plain shares and means, all looks of a class together (looks; the share with rain12 for dry and for just-dry looks; the mean of w12 for wet looks):'); J['plain'] = {}
    for c in range(5):
        d_, j_, w_ = (look == DRY) & (cls == c), (look == JUSTDRY) & (cls == c), (look == WET) & (cls == c); J['plain'][CLASS[c]] = dict(dry=(int(d_.sum()), float(P['rain12'][d_].mean())), justdry=(int(j_.sum()), float(P['rain12'][j_].mean())), wet=(int(w_.sum()), float(P['w12'][w_].mean())))
        out(f"     {CLASS[c]:8s} dry {int(d_.sum()):7d} {P['rain12'][d_].mean():.3f}; just dry {int(j_.sum()):6d} {P['rain12'][j_].mean():.3f}; wet {int(w_.sum()):6d} {P['w12'][w_].mean():.2f}")
    Bk, Vr = cls == BACK, cls == VEER; fl = {k: floor_ok(P, (look == kd) & Bk, (look == kd) & Vr) for k, kd in (('dry', DRY), ('just dry', JUSTDRY), ('wet', WET))}; J['floor'] = fl
    out('   the floor (2,000 looks in each class and 100 at each of 6 airfields), backed and veered: ' + ', '.join(f"{k} looks {'met' if v else 'NOT MET'}" for k, v in fl.items()))
    if not all(fl.values()): out('   a floor is not met: by the sheet the lines on that kind of look are not scored and the page gives counts only'); return J
    M = measures(P, Wm, Wy); J['M'] = M
    for k, lab, d in (('F_BV', 'dry looks, backed less veered, within airfield, month and hour', 3), ('F_night', 'the same on the looks of 03 to 05 h', 3), ('F_BS', 'dry looks, backed less steady, with the speed now in the strata', 3), ('F_VS', 'dry looks, veered less steady, with the speed', 3),
                      ('F_dir', 'dry looks, backed less veered, within airfield, half-year, hour and the direction NOW in tens', 3), ('F_then', 'the same with the direction THEN (printed, not scored)', 3), ('C_VB', 'just-dry looks, veered less backed', 3),
                      ('G_VB', 'wet looks, w12, veered less backed', 2), ('G_VS', 'wet looks, w12, veered less steady, with the speed', 2), ('G_dir', 'wet looks, w12, veered less backed, within airfield, half-year, stretch and the direction now in tens', 2)):
        out(f"   {k} ({lab}): {fmt(M[k], d)}")
    out(f"   Q_BV, the ratio of the two weighted shares of F_BV: {M['F_BV']['q']:.3f} (range {M['F_BV']['qrange'][0]:.3f} to {M['F_BV']['qrange'][1]:.3f})")
    out(f"   printed, not scored: the plain difference backed less veered, all dry looks together: {fmt(M['F_plain'])}"); out(f"   printed, not scored: without the speed in the strata: F_BS {fmt(M['F_BS_nospeed'])}"); out(f"     F_VS {fmt(M['F_VS_nospeed'])}"); out(f"     G_VS {fmt(M['G_VS_nospeed'], 2)}")
    Ln = lines_of(M); J['lines'] = Ln; out('   THE LINES:')
    what = dict(F1=f"F_BV = {M['F_BV']['v']:+.3f}, range from {M['F_BV']['range'][0]:+.3f} (the line: above nought, the lower end above nought)", F1n=f"F_night = {M['F_night']['v']:+.3f}, range from {M['F_night']['range'][0]:+.3f} (above nought, the lower end too)", F2=f"F_BS = {M['F_BS']['v']:+.3f}, range from {M['F_BS']['range'][0]:+.3f} (above nought, the lower end too)",
                F3=f"F_VS = {M['F_VS']['v']:+.3f}, range to {M['F_VS']['range'][1]:+.3f} (below nought, the upper end too)", F4=f"Q_BV = {M['F_BV']['q']:.3f} (the line: at least 1.25)", F5=f"F_dir = {M['F_dir']['v']:+.3f}, range from {M['F_dir']['range'][0]:+.3f} (above nought, the lower end too)",
                C1=f"C_VB = {M['C_VB']['v']:+.3f}, range to {M['C_VB']['range'][1]:+.3f} (below nought, the upper end too)", W1=f"G_VB = {M['G_VB']['v']:+.2f}, range to {M['G_VB']['range'][1]:+.2f} (below nought, the upper end too)", W2=f"G_VS = {M['G_VS']['v']:+.2f}, range to {M['G_VS']['range'][1]:+.2f} (below nought, the upper end too)", W3=f"G_dir = {M['G_dir']['v']:+.2f}, range to {M['G_dir']['range'][1]:+.2f} (below nought, the upper end too)")
    for k in LINES: out(f"     {k}: {'HELD' if Ln[k] else 'FAILED'}. {what[k]}")
    Fs = by_stretch(P, Wm, Wy); J['stretches'] = Fs; out('   F_BV in each stretch of the day (universal time):')
    for k, F in enumerate(Fs): out(f"     {3 * k:02d} to {3 * k + 2:02d} h: {fmt(F)}")
    out('   THE READING, by the sheet\'s rules:'); R = {}; J['reading'] = R; F = M['F_BV']
    R['F1'] = 'more often after the wind had backed than after it had veered, taking all hours together' if above(F) else ('less often' if below(F) else notclear(F, 0.02, 'no more and no less often')); out(f"     F1: {R['F1']}" + (' (by less than the least size worth the name)' if Ln['F1'] and abs(F['v']) < 0.02 else ''))
    if all(above(Fs[k]) for k in (2, 3)) and all(below(Fs[k]) for k in (6, 7)): R['hours'] = 'the difference changes sign with the hour: that is the wind\'s daily round on settled days (a veer by morning, a backing by evening), not the passing of fronts'
    elif all(Fk['v'] > 0 for Fk in Fs) and Ln['F1n']: R['hours'] = 'it holds at every hour'
    else: R['hours'] = 'the eight figures are told as they are'
    out(f"     the hours: {R['hours']}"); R['F1n'] = 'in the dead of night, where the wind\'s daily round is least, the backed wind was still the worse news' if Ln['F1n'] else ('all hours together the saying holds; without the daily round it is not shown' if Ln['F1'] else notclear(M['F_night'], 0.02, 'no more and no less often')); out(f"     F1n: {R['F1n']}")
    nine = {('+', '-'): 'both halves hold: against a steady wind of the same strength a backed wind is worse news and a veered wind better', ('+', '0'): 'backing is a warning; of veering: ' + notclear(M['F_VS'], 0.02, 'no more and no less often'), ('0', '-'): 'veering is a comfort; of backing: ' + notclear(M['F_BS'], 0.02, 'no more and no less often'),
            ('+', '+'): 'a wind that has turned, either way, is worse news than a steady one of the same strength', ('-', '-'): 'a wind that has turned, either way, is better news than a steady one of the same strength', ('-', '+'): 'against a steady wind the saying is turned round',
            ('0', '0'): 'of backing: ' + notclear(M['F_BS'], 0.02, 'no more and no less often') + '; of veering: ' + notclear(M['F_VS'], 0.02, 'no more and no less often'), ('0', '+'): 'veering is a warning; of backing: ' + notclear(M['F_BS'], 0.02, 'no more and no less often'), ('-', '0'): 'backing is a comfort; of veering: ' + notclear(M['F_VS'], 0.02, 'no more and no less often')}
    R['F2F3'] = nine[(sign(M['F_BS']), sign(M['F_VS']))]; out(f"     F2 and F3 ({sign(M['F_BS'])}, {sign(M['F_VS'])}): {R['F2F3']}")
    R['F4'] = f"Q_BV {M['F_BV']['q']:.3f} (range {M['F_BV']['qrange'][0]:.3f} to {M['F_BV']['qrange'][1]:.3f}); I had guessed at least 1.25" + ('' if Ln['F1'] else '; F1 fails, so F4 says nothing'); out(f"     F4: {R['F4']}")
    within = lambda Fk, least: Fk['range'][0] >= -least and Fk['range'][1] <= least; Fd, Ft = M['F_dir'], M['F_then']
    R['F5'] = ('the turn tells more than either place, where the wind stands and where it stood' if above(Fd) and above(Ft) else 'it is the place the wind has come to, not the turn' if within(Fd, 0.02) and not holds(Ft) else 'it is the place the wind has left' if within(Ft, 0.02) and not holds(Fd) else f"these reports cannot tell the turn from the place (F_dir {Fd['range'][0]:+.3f} to {Fd['range'][1]:+.3f}; F_then {Ft['range'][0]:+.3f} to {Ft['range'][1]:+.3f})")
    out(f"     F5 with F_then: {R['F5']}" + ('; F5 holds while F1 fails: among winds from the same direction the backed wind was the worse news, though not all winds together' if Ln['F5'] and not Ln['F1'] else ''))
    R['C1'] = 'when rain had stopped within the last three hours, it came back within 12 hours less often after a veer than after a backing' if Ln['C1'] else ('more often' if above(M['C_VB']) else notclear(M['C_VB'], 0.02, 'no more and no less often')); out(f"     C1: {R['C1']}")
    R['W1'] = 'when it was raining, fewer wet hours followed a veer than a backing' if Ln['W1'] else ('more wet hours' if above(M['G_VB']) else notclear(M['G_VB'], 0.5, 'no more and no fewer', ' hours')); out(f"     W1: {R['W1']}")
    R['W2'] = 'fewer wet hours followed a veer than a steady wind of the same strength' if Ln['W2'] else ('more wet hours' if above(M['G_VS']) else notclear(M['G_VS'], 0.5, 'no more and no fewer', ' hours')); out(f"     W2: {R['W2']}")
    R['W3'] = 'and that is more than the place: among winds now in the same direction the veered wind\'s rain was sooner over' if Ln['W3'] else ('that is where the wind stands, not the turn' if within(M['G_dir'], 0.5) else ('among winds now in the same direction the veered wind\'s rain lasted longer' if above(M['G_dir']) else 'whether that is the turn or only where the wind stands, these reports cannot tell')); out(f"     W3: {R['W3']}")
    if beside: J['beside'] = beside_of(data, L, used, kept, P, M, Ln, Wm, Wy, out)
    return J

def beside_of(data, L, used, kept, P, M, Ln, Wm, Wy, out):
    out('   PRINTED BESIDE (these score nothing):'); Bs = {}; cls, look = P['cls'], P['look']; smh = (P['s'] * 12 + P['month']) * 24 + P['hour']; dry, wl = look == DRY, look == WET
    Bs['speed'] = [diff(P, smh, dry & (cls == BACK) & (P['spdc'] == k), dry & (cls == VEER) & (P['spdc'] == k), P['rain12'], Wm, Wy) for k in range(4)]
    out('     F_BV within each class of the speed now: ' + '; '.join(f"{lab} {F['v']:+.3f} ({F['range'][0]:+.3f} to {F['range'][1]:+.3f}; looks {F['n1']} and {F['n2']})" for lab, F in zip(('4 to 6 knots', '7 to 9', '10 to 14', '15 or more'), Bs['speed'])))
    tn = P['turn']; has = cls != NOTURN; edges = [('-90 or beyond', tn <= -90), ('beyond -50 to above -90', (tn < -50) & (tn > -90)), ('-30 to -50', (tn <= -30) & (tn >= -50)), ('slight backing', (tn < -10) & (tn > -30)), ('steady', np.abs(tn) <= 10), ('slight veering', (tn > 10) & (tn < 30)), ('+30 to +50', (tn >= 30) & (tn <= 50)), ('beyond +50 to below +90', (tn > 50) & (tn < 90)), ('+90 or beyond', tn >= 90)]
    out('     by the size of the turn (dry looks and the share with rain12; just-dry looks and the share; wet looks and the mean of w12):'); Bs['size'] = {}
    for lab, m in edges:
        m = m & has; d_, j_, w_ = m & dry, m & (look == JUSTDRY), m & wl; Bs['size'][lab] = dict(dry=(int(d_.sum()), float(P['rain12'][d_].mean())), justdry=(int(j_.sum()), float(P['rain12'][j_].mean())), wet=(int(w_.sum()), float(P['w12'][w_].mean())))
        out(f"       {lab:24s} dry {int(d_.sum()):7d} {P['rain12'][d_].mean():.3f}; just dry {int(j_.sum()):6d} {P['rain12'][j_].mean():.3f}; wet {int(w_.sum()):6d} {P['w12'][w_].mean():.2f}")
    qn, qt = E.quarters(P['deg']), E.quarters(P['deg_then']); out('     from which quarter to which (then -> now: dry looks, the share with rain12; wet looks, the mean of w12):'); Bs['pairs'] = {}
    for a in (1, 2, 3, 4):
        row = []
        for b in (1, 2, 3, 4):
            m = has & (qt == a) & (qn == b); d_, w_ = m & dry, m & wl; Bs['pairs'][f'{E.QN[a]}->{E.QN[b]}'] = (int(d_.sum()), float(P['rain12'][d_].mean()) if d_.any() else float('nan'), int(w_.sum()), float(P['w12'][w_].mean()) if w_.any() else float('nan')); row.append(f"{E.QN[b]} {int(d_.sum())} {P['rain12'][d_].mean() if d_.any() else float('nan'):.3f}, {int(w_.sum())} {P['w12'][w_].mean() if w_.any() else float('nan'):.2f}")
        out(f"       from the {E.QN[a]}: " + '; '.join(row))
    def variant(lab, P2):
        M2 = measures(P2, Wm, Wy, which=('F_BV', 'F_night', 'F_BS', 'F_VS', 'F_dir', 'C_VB', 'G_VB', 'G_VS', 'G_dir')); L2 = lines_of(M2); Bs[lab] = dict(M=M2, lines=L2)
        out(f"     {lab}: " + '; '.join(f"{k} {M2[k]['v']:+.3f} ({M2[k]['range'][0]:+.3f} to {M2[k]['range'][1]:+.3f})" for k in ('F_BV', 'F_night', 'F_BS', 'F_VS', 'F_dir', 'C_VB')) + '; ' + '; '.join(f"{k} {M2[k]['v']:+.2f} ({M2[k]['range'][0]:+.2f} to {M2[k]['range'][1]:+.2f})" for k in ('G_VB', 'G_VS', 'G_dir')) + f"; Q_BV {M2['F_BV']['q']:.3f}; looks backed, veered: dry {M2['F_BV']['n1']}, {M2['F_BV']['n2']}; wet {M2['G_VB']['n2']}, {M2['G_VB']['n1']}; lines held: " + (' '.join(k for k in LINES if L2[k]) or 'none'))
        return M2, L2
    P6 = dict(P); P6['rain12'] = P['rain6']; variant('rain within 6 hours in place of 12', P6)
    P24 = {k: (v[P['c24']] if isinstance(v, np.ndarray) else v) for k, v in P.items()}; P24['rain12'] = P24['rain24']; variant('rain within 24 hours (looks complete through 24 hours)', P24)
    rec = None
    for lab, kw in (('the turn over 6 hours in place of 3', dict(span=360)), ('the turn as the sum of the steps from report to report', dict(turn='steps')), ('a lasting turn (two three-hour halves of 20 or beyond in one sense)', dict(turn='lasting')), ('no floor on the speed', dict(minspd=0)), ('a floor of 8 knots', dict(minspd=8)),
                    ('wet as rain or drizzle only', dict(kind='rd')), ('a turn of 40 or beyond', dict(thr=40)), ('a turn of 60 or beyond', dict(thr=60)), ('an hour after a look also wet on a group of recent falling water', dict(recent=True))):
        P2 = flat({st: looks(data[st], **kw) for st in kept}, used, kept); M2, L2 = variant(lab, P2)
        if 'recent' in kw: rec = L2
    for k in ('F1', 'C1', 'W1'):
        if Ln[k] and not rec[k]: out(f"     RECENT RAIN: {k} holds as scored and not with the groups of recent rain counted: it may rest on showers that fall between two reports")
    for lab, hv in (('April to September', 1), ('October to March', 0)): variant(lab, {k: (v[P['half'] == hv] if isinstance(v, np.ndarray) else v) for k, v in P.items()})
    out('     airfield by airfield (F_BV; G_VB):'); Bs['stations'] = {}
    for i, st in enumerate(kept):
        Pi = {k: (v[P['s'] == i] if isinstance(v, np.ndarray) else v) for k, v in P.items()}; Mi = measures(Pi, Wm, Wy, which=('F_BV', 'G_VB')); Bs['stations'][st] = Mi; out(f"       {NAME[st]:15s} F_BV {Mi['F_BV']['v']:+.3f} ({Mi['F_BV']['range'][0]:+.3f} to {Mi['F_BV']['range'][1]:+.3f}); G_VB {Mi['G_VB']['v']:+.2f} ({Mi['G_VB']['range'][0]:+.2f} to {Mi['G_VB']['range'][1]:+.2f})")
    fz = P['c24'] & (P['hour'] >= 15) & (P['hour'] <= 20) & (P['deg_then'] >= 200) & (P['deg_then'] <= 240) & has; a_ = fz & (P['deg'] >= 250) & (P['deg'] <= 330); b_ = fz & (P['deg'] >= 200) & (P['deg'] <= 240); sh = (P['s'] * 12 + P['month']) * 24 + P['hour']
    Ff = diff(P, sh, a_, b_, P['dry24'], Wm, Wy); Bs['fitzroy'] = dict(F=Ff, plain=(int(a_.sum()), float(P['dry24'][a_].mean()), int(b_.sum()), float(P['dry24'][b_].mean())))
    out(f"     Fitzroy's case (looks at 15 to 20 h, the wind then 200 to 240): no wet hour in the next 24 after a veer to 250 to 330: {P['dry24'][a_].mean():.3f} of {int(a_.sum())}; with the wind still at 200 to 240: {P['dry24'][b_].mean():.3f} of {int(b_.sum())}; within airfield, month and hour: {fmt(Ff)}")
    return Bs

# ---------- made-up worlds ----------
NT = NDAYS * 48; T_ALL = np.sort(np.concatenate([np.arange(NDAYS * 24) * 60 + 20, np.arange(NDAYS * 24) * 60 + 50])); TOD = T_ALL % 1440; DAY_ALL = T_ALL // 1440; NST = 4
def runs_of_days(rng, mean): flip = rng.random(NDAYS) < 1.0 / mean; flip[0] = False; return (np.cumsum(flip) + rng.integers(2)) % 2          # 0/1 by day, in runs of that mean length
def spells_from(rng, rate_day, afternoon=False):
    """Common spells: starts (minutes) and lengths; rate_day: spells a day for each day; afternoon: twice as often between 12 and 18 h as at other hours."""
    nsp = rng.poisson(rate_day); day = np.repeat(np.arange(NDAYS), nsp); u = rng.random(len(day))
    if afternoon: u = np.where(u < 0.4, 0.5 + 0.25 * u / 0.4, np.where(u < 0.8, 0.5 * (u - 0.4) / 0.4, 0.75 + 0.25 * (u - 0.8) / 0.2))          # density 0.8 outside 12 to 18 h, 1.6 inside
    return day * 1440.0 + u * 1440.0, rng.exponential(180.0, len(day))
def wet_at(starts, lengths, lag):
    diff_ = np.zeros(NT + 1); ia = np.searchsorted(T_ALL, starts + lag, 'left'); ie = np.searchsorted(T_ALL, starts + lag + lengths, 'left'); np.add.at(diff_, ia, 1); np.add.at(diff_, ie, -1); return (np.cumsum(diff_[:-1]) > 0).astype(np.int64)
def ramp(starts, ends, height):
    """A common offset of the direction: for each pair, a ramp from 0 at the start to `height` at the end, staying there; the sum over the pairs, at every report time."""
    o = np.zeros(NT)
    if len(starts) == 0: return o
    for a, b in zip(np.array_split(starts, max(1, len(starts) // 20000)), np.array_split(ends, max(1, len(starts) // 20000))):
        ia = np.searchsorted(T_ALL, a, 'left'); ib = np.maximum(np.searchsorted(T_ALL, b, 'left'), ia + 1); rate = height / (ib - ia); d1 = np.zeros(NT + 2); np.add.at(d1, np.minimum(ia + 1, NT), rate); np.add.at(d1, np.minimum(ib + 1, NT + 1), -rate); o += np.cumsum(np.cumsum(d1))[:NT]
    return o
def daily_round(days_on):
    """+60 degrees between 06 and 12 h, held to 18 h, back to nought by 24 h, on the days that are on."""
    h = TOD / 60.0; r = np.where(h < 6, 0.0, np.where(h < 12, (h - 6) * 10.0, np.where(h < 18, 60.0, (24 - h) * 10.0))); return r * days_on[np.clip(DAY_ALL, 0, NDAYS - 1)]
def walk(rng, step_p=(1 / 3, 1 / 3, 1 / 3), jump_days=3.0, size=10, every=1):
    st = rng.choice([-size, 0, size], size=NT, p=step_p)
    if every > 1: st = np.where(rng.random(NT) < 1.0 / every, st, 0)
    if jump_days: st = st + np.where(rng.random(NT) < 1.0 / (jump_days * 48), rng.integers(0, 36, NT) * 10, 0)
    return np.cumsum(st)
def home_wind(rng):
    """V4: a wind with a home at 240 and no memory: each half hour it stays (0.9), steps 10 towards 240 (0.04) or away (0.02), or jumps to a fresh direction (0.04; half of them within 60 of 240)."""
    u = rng.random(NT); ev = np.flatnonzero(u >= 0.9); d = np.empty(NT, dtype=np.int64); cur = int(rng.integers(1, 37)) * 10; last = 0; fresh = rng.integers(1, 37, len(ev)) * 10; near = (240 + rng.integers(-6, 7, len(ev)) * 10 - 1) % 360 + 1; coin = rng.random(len(ev)) < 0.5
    for j, i in enumerate(ev):
        d[last:i] = cur; x = u[i]; off = (cur - 240 + 180) % 360 - 180
        if x < 0.94: cur = cur if off == 0 else (cur - 10 if off > 0 else cur + 10)
        elif x < 0.96: cur = cur + 10 if off >= 0 else cur - 10
        else: cur = int(near[j]) if coin[j] else int(fresh[j])
        cur = (cur - 1) % 360 + 1; last = i
    d[last:] = cur; return d
def order_wind(rng):
    """V4b: south (mean 12 hours), a veer to the west within three hours, west (12), a veer to the north (3), north (12), then back by way of the west to the south over nine hours."""
    d = np.empty(NT); i = 0; pos = 180.0
    while i < NT:
        for target, hours in ((180, None), (270, 3), (270, None), (360, 3), (360, None), (180, 9)):
            n = max(1, int(round((rng.exponential(12.0) if hours is None else hours) * 2))); j = min(NT, i + n)
            d[i:j] = target if hours is None else pos + (target - pos) * (np.arange(1, j - i + 1) / n); pos = target; i = j
            if i >= NT: break
    return d
def world(kind, seed):
    """One made-up world of four stations with one weather: station k sees the wind and the spells k hours later, with a wobble of its own."""
    rng = np.random.default_rng(seed); speed = np.full(NT, 10, dtype=np.int64); accept = None
    if kind in ('V1', 'V2a', 'V3', 'V3b'):
        reg = runs_of_days(rng, 12); rate = np.where(reg == 1, 1.0, 0.2); base = walk(rng).astype(float); st, ln = spells_from(rng, rate, afternoon=(kind == 'V2a'))
        if kind == 'V2a': base = base + daily_round(np.ones(NDAYS))
        if kind in ('V3', 'V3b'):
            her = np.ones(len(st), bool) if kind == 'V3' else rng.random(len(st)) < 1 / 3; a, l = st[her], ln[her]; base = base + ramp(a - 360.0, a, -90.0) + ramp(a + np.maximum(l - 60.0, 0.0), a + l, 90.0)
    elif kind == 'V2b':
        settled = runs_of_days(rng, 5); base = walk(rng).astype(float) + daily_round(settled.astype(float)); st, ln = spells_from(rng, np.where(settled == 1, 0.0, 1.2))
    elif kind in ('V4', 'V4b'):
        base = home_wind(rng).astype(float) if kind == 'V4' else order_wind(rng); st, ln = spells_from(rng, np.full(NDAYS, 1.4)); b0 = base[np.clip(np.searchsorted(T_ALL, st, 'left'), 0, NT - 1)] % 360
        inside = ((b0 >= 120) & (b0 <= 210)) if kind == 'V4' else ((b0 >= 150) & (b0 <= 210)); keep = inside | (rng.random(len(st)) < 0.25); st, ln = st[keep], ln[keep]
    elif kind == 'V6':
        quiet = runs_of_days(rng, 5); q = quiet[np.clip(DAY_ALL, 0, NDAYS - 1)] == 1; sa = rng.choice([-20, 0, 20], size=NT); sb = np.where(rng.random(NT) < 0.25, rng.choice([-10, 0, 10], size=NT), 0); base = np.cumsum(np.where(q, sa, sb)).astype(float)
        speed = np.where(q, 6, 15).astype(np.int64); st, ln = spells_from(rng, np.where(quiet == 1, 0.0, 1.2))
    else: raise ValueError(kind)
    data = {}
    for k in range(NST):
        sh = 2 * k; bk = np.concatenate([np.full(sh, base[0]), base[:NT - sh]]) if sh else base; sk = np.concatenate([np.full(sh, speed[0]), speed[:NT - sh]]) if sh else speed
        deg = (np.round(bk / 10.0).astype(np.int64) * 10 + rng.choice([-10, 0, 10], size=NT) - 1) % 360 + 1; w = wet_at(st, ln, 60.0 * k); lost = rng.random(NT) < 0.03
        if k == NST - 1: lost |= (YEAR_OF[np.clip(DAY_ALL, 0, NDAYS - 1)] == 3) | (YEAR_OF[np.clip(DAY_ALL, 0, NDAYS - 1)] == 4)
        w = np.where(lost, -1, w); data[STATIONS[k]] = dict(t=T_ALL.copy(), wet=w, rd=w.copy(), re=np.zeros(NT, dtype=np.int64), deg=deg, spd=sk)
    return data

WM_W = WY_W = None; FIGS = ('F_BV', 'F_night', 'F_BS', 'F_VS', 'F_dir', 'F_then', 'C_VB', 'G_VB', 'G_VS', 'G_dir', 'F_plain', 'F_BS_nospeed', 'F_VS_nospeed', 'G_VS_nospeed')
def one_world(job):
    """One made-up world -> the few numbers the pass marks need. job: (kind, seed, the figures wanted, F_BV by stretch or not, the truth run or not: then no ranges are needed)."""
    kind, seed, which, want_stretch, truth = job; Wm, Wy = (WM_W[:2], WY_W[:2]) if truth else (WM_W, WY_W); L, used, kept = select(world(kind, seed), ahead=12); P = flat(L, used, kept); M = measures(P, Wm, Wy, which=which)
    r = {k: (M[k]['v'], M[k]['range'][0], M[k]['range'][1], M[k]['months'][0], M[k]['months'][1], M[k]['years'][0], M[k]['years'][1]) for k in which}; r['kept'] = len(kept); r['used_last'] = int(used[STATIONS[NST - 1]].sum())
    if 'F_BV' in which: r['Q'] = (M['F_BV']['q'], M['F_BV']['qrange'][0], M['F_BV']['qrange'][1])
    if all(k in which for k in ('F_BV', 'F_night', 'F_BS', 'F_VS', 'F_dir', 'C_VB', 'G_VB', 'G_VS', 'G_dir')): r['lines'] = lines_of(M)
    if want_stretch: Fs = by_stretch(P, Wm, Wy); r['stretch'] = [(F['v'], F['range'][0], F['range'][1]) for F in Fs]
    return r

def v5_checks():
    """Hand-made stretches of reports at 20 and 50 past, each case on days of its own, with the answer the sheet's words give."""
    n = 120 * 48; t = np.arange(n) * 30 + 20; wet = np.zeros(n, dtype=np.int64); deg = np.full(n, 200, dtype=np.int64); spd = np.full(n, 10, dtype=np.int64); re = np.zeros(n, dtype=np.int64); res = []
    def at(day, hh, mm): return (day * 1440 + hh * 60 + mm - 20) // 30
    def tm(day, hh, mm): return day * 1440 + hh * 60 + mm
    # the turns: the look at 12:20, the report then at 09:20
    for day, a, b in ((2, 350, 20), (3, 20, 350), (4, 90, 270), (5, 200, 220), (6, 200, 225), (7, 45, 45), (8, 200, 260), (9, 200, 140)): deg[at(day, 9, 20)] = a; deg[at(day, 12, 20)] = b
    deg[at(10, 9, 20)] = E.VRB; deg[at(11, 12, 20)] = 0; spd[at(12, 9, 20)] = 3; spd[at(13, 12, 20)] = 3; deg[at(12, 12, 20)] = 260; deg[at(13, 12, 20)] = 260; deg[at(10, 12, 20)] = 260; deg[at(11, 9, 20)] = 140
    # the report then: at 21 minutes off (none) and at 20 (found): shift report times
    t = t.copy(); deg[at(15, 9, 20)] = 140; wet[[at(15, 8, 50), at(15, 9, 50)]] = -1; t[at(15, 9, 20)] += 21          # look 12:20, then-target 09:20; the nearest usable report stands at 09:41: 21 off
    deg[at(16, 9, 20)] = 140; wet[[at(16, 8, 50), at(16, 9, 50)]] = -1; t[at(16, 9, 20)] += 20                         # 09:40: 20 off: found
    deg[at(17, 9, 20)] = 0; wet[at(17, 9, 20)] = -1; deg[at(17, 8, 50)] = 140; deg[at(17, 9, 50)] = 260                 # two equally near (30 off): not within 20: no turn
    t[at(18, 8, 50)] += 15; t[at(18, 9, 50)] -= 15; wet[at(18, 9, 20)] = -1; deg[at(18, 8, 50)] = 140; deg[at(18, 9, 50)] = 260          # 09:05 and 09:35: equally near (15): the earlier (140): veered by 60
    wet[at(19, 12, 20)] = -1; deg[at(19, 12, 50)] = 260; deg[at(19, 9, 50)] = 200                                       # the first usable report of the clock hour is at 12:50; its then-target is 09:50
    # dry and just-dry: a look at 12:20
    wet[at(22, 9, 20)] = 1; wet[at(24, 9, 50)] = 1; wet[at(26, 8, 50)] = 1                                              # exactly 180 before (just dry); 150 before (just dry); 210 before (dry)
    wet[[at(28, 9, 20), at(28, 9, 50), at(28, 10, 20)]] = -1; wet[[at(30, 9, 20), at(30, 9, 50)]] = -1                  # 3 of 6 left (of no kind); 4 of 6 left (of no kind); and day 31: 5 of 6
    wet[at(31, 9, 50)] = -1
    wet[at(33, 0, 20)] = 1; wet[at(35, 0, 20)] = 1; t[at(35, 0, 20)] += 1                                                # a look at 12:20 of day 32 with a wet report at t + 720 (rain12 = 1); day 34: at t + 721 only (rain12 = 0, rain24 = 1)
    wet[[at(36, 15, 50), at(36, 16, 20)]] = -1                                                                          # day 36: hour 4 after 12:20 has no usable report: not complete
    wet[[at(39, 3, 50), at(39, 4, 20)]] = -1                                                                            # day 38: complete through 12 hours, not through 24 (hour 16 empty)
    i = at(40, 12, 20); wet[i:i + 11] = 1                                                                               # wet reports from 12:20 through 17:20: a wet look with w12 = 5
    re[at(44, 14, 50)] = 1                                                                                               # day 44: a group of recent rain in hour 3 after the look at 12:20
    deg[at(53, 9, 20)] = 200; deg[at(53, 10, 50)] = E.VRB; deg[at(53, 12, 20)] = 260                                   # day 53: VRB between the two ends
    spd[at(46, 12, 20)] = 6; spd[at(47, 12, 20)] = 7; spd[at(48, 12, 20)] = 9; spd[at(49, 12, 20)] = 10; spd[at(50, 12, 20)] = 14; spd[at(51, 12, 20)] = 15
    o = np.argsort(t, kind='stable'); d = dict(t=t[o], wet=wet[o], rd=wet[o].copy(), re=re[o], deg=deg[o], spd=spd[o]); L = looks(d); look_at = {int(x): k for k, x in enumerate(L['t'])}
    def chk(name, ok): res.append((name, bool(ok)))
    def g(day, hh=12, mm=20): return look_at.get(tm(day, hh, mm))
    cl = lambda day, hh=12, mm=20: L['cls'][g(day, hh, mm)]; tn = lambda day: L['turn'][g(day)]; lk = lambda day, hh=12, mm=20: L['look'][g(day, hh, mm)]
    chk('350 then 020: +30, veered', cl(2) == VEER and tn(2) == 30); chk('020 then 350: -30, backed', cl(3) == BACK and tn(3) == -30); chk('090 then 270: no sense, set aside', cl(4) == NOTURN)
    chk('a turn of 20: slight', cl(5) == SLIGHT); chk('a turn of 25: slight', cl(6) == SLIGHT and tn(6) == 25); chk('045 then 045: steady, and counted with the ten above (050)', cl(7) == STEADY and (45 + 9) // 10 == 5)
    chk('200 then 260: veered; 200 then 140: backed', cl(8) == VEER and cl(9) == BACK); chk('VRB then, calm now, 3 knots then, 3 knots now: no turn', all(cl(x) == NOTURN for x in (10, 11, 12, 13)))
    chk('the report then 21 minutes off: no turn', cl(15) == NOTURN); chk('20 minutes off: a turn (veered by 60)', cl(16) == VEER and tn(16) == 60); chk('two equally near but 30 off: no turn', cl(17) == NOTURN)
    chk('two equally near at 15 off: the earlier (140 then 200: veered by 60)', cl(18) == VEER and tn(18) == 60); chk('the report at twenty past unusable: the look is the report at ten to (200 then 260: veered)', g(19) is None and cl(19, 12, 50) == VEER)
    chk('a wet report exactly 180 minutes before: just dry', lk(22) == JUSTDRY); chk('150 minutes before: just dry', lk(24) == JUSTDRY); chk('210 minutes before: a dry look', lk(26) == DRY)
    chk('3 usable reports of the three hours before, none wet: of no kind', lk(28) == NONE); chk('4 usable: of no kind', lk(30) == NONE); chk('5 of 6: a dry look', lk(31) == DRY)
    k = g(32); chk('a wet report at t + 720: rain12 = 1', L['wet'][k, :12].any() and L['wet'][k, 11]); k = g(34); chk('a wet report at t + 721 only: rain12 = 0, rain within 24 = 1', (not L['wet'][k, :12].any()) and L['wet'][k].any())
    chk('an hour among the 12 with no usable report: not complete, of no kind', (not L['c12'][g(36)]) and lk(36) == NONE); k = g(38); chk('complete through 12 hours and not through 24', L['c12'][k] and not L['c24'][k])
    k = g(40); chk('wet through 5 hours, then dry: a wet look with w12 = 5', lk(40) == WET and L['wet'][k, :12].sum() == 5 and L['wet'][k, :5].all()); chk('the first look of the data: no turn', L['cls'][0] == NOTURN)
    Lr = looks(d, recent=True); k = g(44); chk('a group of recent rain in an hour after: wet in that reckoning only', (not L['wet'][k, :12].any()) and Lr['wet'][k, 2] and Lr['wet'][k, :12].sum() == 1 and Lr['look'][k] == DRY)
    chk('a group of recent rain is read from the text: RERA, RESHRA, RETSRA and RESN are; RETS, RA and REDZ= with the mark are as they should be', all(recent_of(f'EGLL 010920Z 24010KT 9999 SCT020 10/08 Q1012 {x}') for x in ('RERA', 'RESHRA', 'RETSRA', 'RESN', 'REDZ=')) and not any(recent_of(f'EGLL 010920Z 24010KT 9999 -RA SCT020 10/08 Q1012 {x}') for x in ('RETS', 'NOSIG', 'RE', 'R27/190095')))
    sc = lambda s: 3 if s >= 15 else 2 if s >= 10 else 1 if s >= 7 else 0; chk('the classes of speed at 6, 7, 9, 10, 14 and 15 knots', [sc(int(L['spd'][g(x)])) for x in (46, 47, 48, 49, 50, 51)] == [0, 1, 1, 2, 2, 3])
    short = d['t'] < 90 * 1440; d2 = {k: v[short] for k, v in d.items()}; Lx, ux, kx = select({STATIONS[0]: d}); chk('a year with 90 days of looks (270 in a stretch) is not used; with 120 days it is; a station with one used year is not kept, and is in no figure', (not used_years(looks(d2)).any()) and ux[STATIONS[0]].sum() == 1 and len(kx) == 0)
    Ls = looks(d, turn='steps'); chk('the sum of the steps: 200, 200, ..., 260 gives +60 (veered); with VRB between: no turn by the steps, veered by the ends', Ls['cls'][g(8)] == VEER and Ls['turn'][g(8)] == 60 and Ls['cls'][g(53)] == NOTURN and cl(53) == VEER)
    return res

def worlds(out, n=600, procs=5):
    global WM_W, WY_W
    WM_W = weights_months(nboot=400); WY_W = weights_years(nboot=400); res = {}; ok_all = True; lo, hi = int(round(0.925 * n)), int(round(0.98 * n)); nt = 77 if n >= 100 else 12
    def verdict(name, ok, what):
        nonlocal ok_all; ok_all &= bool(ok); out(f"   >>> {name}: {'PASS' if ok else 'FAIL'}. {what}"); res[name] = dict(ok=bool(ok), what=what)
    BASE = dict(V1=100000, V2a=210000, V2b=220000, V3=300000, V3b=360000, V4=400000, V4b=450000, V6=600000); nine = ('F_BV', 'F_night', 'F_BS', 'F_VS', 'F_dir', 'C_VB', 'G_VB', 'G_VS', 'G_dir')
    with multiprocessing.get_context('fork').Pool(procs) as pool:
        def run(kind, which, stretch=False): return pool.map(one_world, [(kind, BASE[kind] + k, which, stretch, False) for k in range(n)], chunksize=2)
        def truth_run(kind, which, stretch=False): return pool.map(one_world, [(kind, BASE[kind] + 50000 + k, which, stretch, True) for k in range(nt)], chunksize=2)
        def cover(R, key, x=0.0): return (sum(r[key][1] <= x <= r[key][2] for r in R), sum(r[key][1] > x for r in R), sum(r[key][2] < x for r in R), sum(r[key][3] <= x <= r[key][4] for r in R), sum(r[key][5] <= x <= r[key][6] for r in R))
        def show(R, keys, truth=None): return '; '.join(f"{k}: {c[0]} (above {c[1]}, below {c[2]}; by months alone {c[3]}, by years alone {c[4]})" for k in keys for c in [cover(R, k, 0.0 if truth is None else truth[k])])
        def held(R, keys=LINES): return ', '.join(f"{k} {sum(r['lines'][k] for r in R)}" for k in keys)
        def clear_up(R, key): return sum(r[key][0] > 0 and r[key][1] > 0 for r in R)
        def clear_down(R, key): return sum(r[key][0] < 0 and r[key][2] < 0 for r in R)
        def mean(R, key): return float(np.nanmean([r[key][0] for r in R]))
        def inmark(R, keys, truth=None): return all(lo <= cover(R, k, 0.0 if truth is None else truth[k])[0] <= hi for k in keys)
        out(f'V1, nothing there: one weather for four stations, the wind walking at random, rain in regimes and unlinked ({n} worlds)'); R = run('V1', nine); res['V1 counts'] = {k: cover(R, k) for k in nine}
        out(f"   the range holds nought in: {show(R, nine)}"); out(f"   lines that \"held\": {held(R)}; stations kept {min(r['kept'] for r in R)} to {max(r['kept'] for r in R)}; used years of the station that lost two years: {min(r['used_last'] for r in R)} to {max(r['used_last'] for r in R)}; mean width of F_BV's range {np.mean([r['F_BV'][2] - r['F_BV'][1] for r in R]):.4f}")
        verdict('V1', inmark(R, nine), f"pass: {lo} to {hi} of {n} for each of the nine"); out()
        keys = ('F_plain', 'F_BV', 'F_dir'); out(f'V2a, the clock alone: the daily round of the wind on every day, spells twice as often from 12 to 18 h ({n} worlds)'); R = run('V2a', keys); res['V2a counts'] = {k: cover(R, k) for k in ('F_BV', 'F_dir')}; res['V2a'] = dict(plain=mean(R, 'F_plain'), down=clear_down(R, 'F_plain'), F_BV=mean(R, 'F_BV'), F_dir=mean(R, 'F_dir'))
        out(f"   the plain difference (all dry looks together): mean {mean(R, 'F_plain'):+.4f}, clear and below nought in {clear_down(R, 'F_plain')}, clear and above in {clear_up(R, 'F_plain')}; F_BV: mean {mean(R, 'F_BV'):+.4f}; F_dir: mean {mean(R, 'F_dir'):+.4f}"); out(f"   the range holds nought in: {show(R, ('F_BV', 'F_dir'))}")
        verdict('V2a', clear_down(R, 'F_plain') >= 0.95 * n and inmark(R, ('F_BV', 'F_dir')), f"pass: the plain difference clear and below nought in at least {int(0.95 * n)}; the ranges of F_BV and F_dir hold nought in {lo} to {hi}"); out()
        out('V2b, the round of settled days: the daily round only on settled days, on which no spell begins'); T = truth_run('V2b', ('F_BV',), True); tr = {'F_BV': float(np.mean([r['F_BV'][0] for r in T]))}; ts = [float(np.mean([r['stretch'][k][0] for r in T])) for k in range(8)]
        out(f"   the truth from {26 * nt:,} years ({nt} worlds, the figure's mean): F_BV = {tr['F_BV']:+.4f}; by stretch from 00 h: " + ' '.join(f'{x:+.3f}' for x in ts)); R = run('V2b', ('F_BV',), True); c = cover(R, 'F_BV', tr['F_BV'])
        rule = sum(all(r['stretch'][k][0] > 0 and r['stretch'][k][1] > 0 for k in (2, 3)) and all(r['stretch'][k][0] < 0 and r['stretch'][k][2] < 0 for k in (6, 7)) for r in R); res['V2b'] = dict(truth=tr['F_BV'], stretch=ts, cover=c, rule=rule, up=clear_up(R, 'F_BV'))
        out(f"   the range of F_BV holds its truth in {c[0]} (above {c[1]}, below {c[2]}; by months alone {c[3]}, by years alone {c[4]}); F_BV clear and above nought in {clear_up(R, 'F_BV')}; the rule of the hours would say \"the difference changes sign with the hour\" in {rule} of {n}")
        verdict('V2b', lo <= c[0] <= hi and ts[2] > 0 and ts[3] > 0 and ts[6] < 0 and ts[7] < 0, f"pass: {lo} to {hi}; the truth above nought from 06 to 11 h and below nought from 18 to 23 h"); out()
        out('V3, fronts of known size: the wind backs 90 degrees in the six hours before each spell and veers 90 in its last hour'); keys = ('F_BV', 'F_night', 'C_VB', 'G_VB'); T = truth_run('V3', keys); tr = {k: float(np.mean([r[k][0] for r in T])) for k in keys}; tq = float(np.mean([r['Q'][0] for r in T]))
        out(f"   the truth from {26 * nt:,} years: " + ', '.join(f"{k} = {tr[k]:+.4f}" for k in keys) + f", Q_BV = {tq:.3f}"); R = run('V3', keys); cq = (sum(r['Q'][1] <= tq <= r['Q'][2] for r in R), sum(r['Q'][1] > tq for r in R), sum(r['Q'][2] < tq for r in R)); res['V3'] = dict(truth=tr, q=tq, cover={k: cover(R, k, tr[k]) for k in keys}, qcover=cq, clear=clear_up(R, 'F_BV'))
        out(f"   the range holds the truth in: {show(R, keys, tr)}; Q_BV: {cq[0]} (above {cq[1]}, below {cq[2]}); F_BV clear and above nought in {clear_up(R, 'F_BV')}; F_night in {clear_up(R, 'F_night')}; C_VB clear and below in {clear_down(R, 'C_VB')}; G_VB in {clear_down(R, 'G_VB')}")
        verdict('V3', inmark(R, keys, tr) and lo <= cq[0] <= hi and clear_up(R, 'F_BV') >= 0.99 * n, f"pass: {lo} to {hi} for each of F_BV, F_night, C_VB, G_VB and Q_BV; F_BV clear in at least {int(0.99 * n)}"); out()
        out('V3b (no pass mark): the same with one spell in three so heralded'); R = run('V3b', keys); res['V3b'] = dict(F_BV=mean(R, 'F_BV'), G_VB=mean(R, 'G_VB'), F1=clear_up(R, 'F_BV'), F1n=clear_up(R, 'F_night'), C1=clear_down(R, 'C_VB'), W1=clear_down(R, 'G_VB'), F4=sum(r['Q'][0] >= 1.25 for r in R))
        out(f"   F_BV: mean {mean(R, 'F_BV'):+.4f}; G_VB: mean {mean(R, 'G_VB'):+.3f}; lines that held: F1 {clear_up(R, 'F_BV')}, F1n {clear_up(R, 'F_night')}, F4 {res['V3b']['F4']}, C1 {clear_down(R, 'C_VB')}, W1 {clear_down(R, 'G_VB')}"); out()
        keys = ('F_BV', 'F_dir', 'F_then', 'G_VB', 'G_dir'); out(f'V4, the place and not the turn: a wind with a home at 240 and no memory; spells four times as often with the wind between 120 and 210 ({n} worlds)'); R = run('V4', keys); res['V4 counts'] = {k: cover(R, k) for k in ('F_dir', 'G_dir')}; res['V4'] = dict(F_BV=mean(R, 'F_BV'), F_dir=mean(R, 'F_dir'), F_then=mean(R, 'F_then'), G_VB=mean(R, 'G_VB'), G_dir=mean(R, 'G_dir'), up=clear_up(R, 'F_BV'), then_up=clear_up(R, 'F_then'))
        out(f"   F_BV: mean {mean(R, 'F_BV'):+.4f}, clear and above nought in {clear_up(R, 'F_BV')}; F_dir: mean {mean(R, 'F_dir'):+.4f}; F_then: mean {mean(R, 'F_then'):+.4f}, clear and above in {clear_up(R, 'F_then')}; G_VB: mean {mean(R, 'G_VB'):+.3f}; G_dir: mean {mean(R, 'G_dir'):+.3f}"); out(f"   the range holds nought in: {show(R, ('F_dir', 'G_dir'))}")
        verdict('V4', clear_up(R, 'F_BV') >= 0.95 * n and inmark(R, ('F_dir', 'G_dir')), f"pass: F_BV clear and above nought in at least {int(0.95 * n)}; the ranges of F_dir and G_dir hold nought in {lo} to {hi}"); out()
        keys = ('F_BV', 'F_dir'); out('V4b (no pass mark), a wind that goes round in a set order: the turn tells where the wind is going'); T = truth_run('V4b', keys); tr = {'F_dir': float(np.mean([r['F_dir'][0] for r in T]))}; R = run('V4b', keys); c = cover(R, 'F_dir', tr['F_dir']); res['V4b'] = dict(truth=tr['F_dir'], cover=c, F_BV=mean(R, 'F_BV'), up=clear_up(R, 'F_dir'))
        out(f"   the truth of F_dir from {26 * nt:,} years: {tr['F_dir']:+.4f}; its range holds it in {c[0]} (above {c[1]}, below {c[2]}); F_dir clear and above nought in {clear_up(R, 'F_dir')}; F_BV: mean {mean(R, 'F_BV'):+.4f}"); out()
        keys = ('F_BS', 'F_VS', 'G_VS', 'F_BV'); out(f'V6, light airs wobble and strong winds rain: the sense of a turn means nothing ({n} worlds)'); R = run('V6', keys + ('F_BS_nospeed', 'F_VS_nospeed', 'G_VS_nospeed')); res['V6 counts'] = {k: cover(R, k) for k in keys}; res['V6'] = dict(nospeed=(mean(R, 'F_BS_nospeed'), mean(R, 'F_VS_nospeed'), mean(R, 'G_VS_nospeed')), down=(clear_down(R, 'F_BS_nospeed'), clear_down(R, 'F_VS_nospeed')))
        out(f"   the range holds nought in: {show(R, keys)}"); out(f"   without the speed in the strata: F_BS mean {mean(R, 'F_BS_nospeed'):+.4f}, clear and below nought in {clear_down(R, 'F_BS_nospeed')}; F_VS mean {mean(R, 'F_VS_nospeed'):+.4f}, clear and below in {clear_down(R, 'F_VS_nospeed')}; G_VS mean {mean(R, 'G_VS_nospeed'):+.3f}")
        verdict('V6', inmark(R, keys), f"pass: {lo} to {hi} for each of F_BS, F_VS, G_VS (with the speed) and F_BV"); out()
    out('V5, the definitions, on hand-made stretches of reports'); st = v5_checks(); verdict('V5', all(ok for _, ok in st), '; '.join(f"{nm}: {'yes' if ok else 'NO'}" for nm, ok in st))
    out(); out('ALL WORLDS PASS' if ok_all else 'A WORLD FAILED: the program or the sheet is to be mended and all run again before the seal'); res['all'] = bool(ok_all); return res

if __name__ == '__main__':
    mode = sys.argv[1]; lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    if mode == 'worlds':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 600; out(f"The scoring program on the sheet's made-up worlds ({n} of each; ranges from 400 redrawings of months and 400 of years, the outer ends of the two)."); res = worlds(out, n); tag = '' if n == 600 else f'-{n}'
        json.dump(res, open(B + f'out/worlds{tag}.json', 'w'), indent=1, default=float); open(B + f'out/worlds{tag}.out', 'w').write('\n'.join(lines_) + '\n')
    elif mode == 'count':
        out('Looks by airfield and year, counted before the seal. No turn of the wind is set beside rain here: complete looks, and dry, just-dry and wet looks, whatever the wind did.'); data = read_real(out); L, used, kept = select(data)
        out(); out('   complete looks by year, 2000 to 2025 (a year is used if each of the eight stretches of the day has 300 or more):')
        for st in data:
            l = L[st]; t = l['t']; ins = (t >= 0) & (t < NDAYS * 1440); y = YEAR_OF[np.clip(t // 1440, 0, NDAYS - 1)]; by = np.bincount(y[ins & l['c12']], minlength=NY)
            out(f"   {NAME[st]:15s} " + ' '.join(f"{int(x):4d}{'' if used[st][k] else '-'}" for k, x in enumerate(by)) + f"   used years {int(used[st].sum())}" + ('' if st in kept else '   NOT KEPT'))
        out('   (a minus sign marks a year that is not used)'); out(); P = flat(L, used, kept); look = P['look']
        out(f"   kept: {len(kept)} of {len(data)}; looks in the used years of the kept stations: {len(look)}; complete {int(P['c12'].sum())}; dry {int((look == DRY).sum())}; just dry {int((look == JUSTDRY).sum())}; wet {int((look == WET).sum())}; of no kind {int((look == NONE).sum())}; complete through 24 hours {int(P['c24'].sum())}")
        out('   by airfield (dry; just dry; wet): ' + '; '.join(f"{NAME[st]} {int(((P['s'] == i) & (look == DRY)).sum())}, {int(((P['s'] == i) & (look == JUSTDRY)).sum())}, {int(((P['s'] == i) & (look == WET)).sum())}" for i, st in enumerate(kept)))
        open(B + 'out/looks-by-year.out', 'w').write('\n'.join(lines_) + '\n')
    elif mode == 'real':
        sealed = open(B + 'SEALED-AT').read().strip(); out(f'The sheet and this program were fingerprinted at {sealed}. The reports, scored.'); data = read_real(out)
        res = score(data, out); json.dump(res, open(B + 'out/real.json', 'w'), indent=1, default=float); open(B + 'out/real.out', 'w').write('\n'.join(lines_) + '\n')
