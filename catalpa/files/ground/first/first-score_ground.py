# Is it the ground?  The scoring of ground/expectations-ground.md: church axes against the slope of the site and the height of the horizon to the east.
#   score_ground.py sealed       reads ~/orient/out/axes/COUNTRY.tsv and ~/orient/out/ground/COUNTRY.tsv (made by src/dem.py from the Copernicus elevation model)
#   score_ground.py dry [N]      the same lines on made-up churches set on the real ground of Luxembourg (the trial country, not one of the 21): nothing planted, and effects planted
import sys, os, csv, math, collections, io, re
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'dates')
import ostat, score_orient as so
from year import year
FLAT, STEEP, FULL, NOTFLAT = 0.02, 0.05, 0.10, 0.03          # a site is flat under 2 in 100 and sloping from 5 in 100; the pull of the contours counts in full from 10 in 100
BOXB = (5, 8, 46, 51); BOXC = (-2, 0, 44, 48)          # the belt and the Atlantic side of France, as drawn on the first page's map
HK = ('h80', 'h85', 'h90', 'h95', 'h100'); FK = ('f80', 'f85', 'f90', 'f95', 'f100'); CK = ('n', 'e', 's', 'w')
def read(axes, ground):
    """the usable outlines (the first sheet's rule, the mended reader, each outline once) with their ground"""
    rows = []; seen = set()
    for c in so.COUNTRIES:
        G = {r['id']: r for r in csv.DictReader(open(os.path.join(ground, c + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
        for r in csv.DictReader(open(os.path.join(axes, c + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            if not ostat.use(r) or r['id'] in seen: continue
            seen.add(r['id']); g = G[r['id']]
            rows.append(dict(country=c, lat=float(r['lat']), lon=float(r['lon']), az=float(r['az_w']), gx=float(g['gx']), gy=float(g['gy']), h=float(np.median([float(g[k]) for k in HK])), f=float(np.median([float(g[k]) for k in FK])),
                             ctrl=[(float(g[k + 'gx']), float(g[k + 'gy'])) for k in CK], year=year(r['start_date'])))
    return rows
def pull(gx, gy):
    """the pull of the contours on an axis near east: +1 where the contours run 45 degrees north of east on a slope of 10 in 100 or more, -1 where they run 45 degrees south of east,
    0 where they run east-west or north-south, or on level ground"""
    g = np.hypot(gx, gy); down = np.degrees(np.arctan2(-gx, -gy)) % 360.0; delta = ((90.0 - (down + 90.0) % 180.0 + 90.0) % 180.0) - 90.0          # delta: how far north of east the contours run
    return np.minimum(g, FULL) / FULL * np.sin(np.radians(2 * delta))
def coef(dn, X, cell):
    """dn on the columns of X inside cells (each cell's means taken off)"""
    u, inv, cnt = np.unique(cell, return_inverse=True, return_counts=True); dm = lambda v: v - (np.bincount(inv, v) / cnt)[inv]
    return np.linalg.lstsq(np.column_stack([dm(X[:, k]) for k in range(X.shape[1])]), dm(dn), rcond=None)[0]
def fit(dn, X, cell, nperm=999, seed=20261205):
    """the same, with a p for each coefficient (two-sided) and its s.d., by dealing the rows of X again inside cells"""
    order = np.argsort(cell, kind='stable'); dn, X, cell = dn[order], X[order], cell[order]; u, inv, cnt = np.unique(cell, return_inverse=True, return_counts=True); dm = lambda v: v - (np.bincount(inv, v) / cnt)[inv]
    y = dm(dn); Z = np.column_stack([dm(X[:, k]) for k in range(X.shape[1])]); b = np.linalg.lstsq(Z, y, rcond=None)[0]; rng = np.random.default_rng(seed); sims = []
    for _ in range(nperm): sims.append(np.linalg.lstsq(Z[np.lexsort((rng.random(len(cell)), cell))], y, rcond=None)[0])          # the rows lie sorted by cell: this deals them again inside each cell
    sims = np.array(sims); p = [(1 + int((np.abs(sims[:, k]) >= abs(b[k]) - 1e-12).sum())) / (nperm + 1) for k in range(X.shape[1])]
    return b, sims.std(0), p, len(u)
def score(rows, out=sys.stdout, nperm=999, ndraw=1000, ndeal=200):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'; n = len(rows)
    az = np.array([r['az'] for r in rows]); lat = np.array([r['lat'] for r in rows]); lon = np.array([r['lon'] for r in rows]); gx = np.array([r['gx'] for r in rows]); gy = np.array([r['gy'] for r in rows])
    h = np.array([r['h'] for r in rows]); hf = np.array([r['f'] for r in rows]); cg = np.array([r['ctrl'] for r in rows]); ctry = np.array([r['country'] for r in rows])          # cg: outlines x 4 control points x (gx, gy)
    g = np.hypot(gx, gy); c = pull(gx, gy); t = np.tan(np.radians(lat)); s = h * t; sf = hf * t          # s: how far south (degrees) the raised horizon moves a sunrise near east
    win = np.abs(az - 90.0) <= 45.0; dn = 90.0 - az; st = g >= STEEP; fl = g < FLAT; sq = (np.floor(lat) * 1000 + np.floor(lon)).astype(np.int64); usq, sqi = np.unique(sq, return_inverse=True)
    cell = (np.floor(lat * 2) * 10000 + np.floor(lon * 2)).astype(np.int64); cnt = collections.Counter(cell[win].tolist()); use = win & np.array([cnt[k] >= 30 for k in cell])
    q = lambda v, ps: ', '.join(f'{np.percentile(v, p_):.3f}' for p_ in ps)
    P(f'usable outlines with their ground: {n}; within 45 degrees of east: {int(win.sum())}; of those, in half-degree squares that hold 30 or more: {int(use.sum())} in {len(set(cell[use].tolist()))} squares')
    P(f'   slope of the site (rise per metre), at 25, 50, 75, 90, 99 in 100: {q(g, (25, 50, 75, 90, 99))}; flat (under {FLAT}): {fl.mean():.3f}; sloping ({STEEP} or more): {st.mean():.3f}')
    P(f'   horizon to the east (degrees), at 25, 50, 75, 90, 99 in 100: {q(h, (25, 50, 75, 90, 99))}; from 1 km outward only: {q(hf, (25, 50, 75, 90, 99))}; the two go together at {np.corrcoef(h, hf)[0, 1]:.3f}')
    P('   by country, flat share, sloping share, middle horizon: ' + '; '.join(f'{cn} {fl[ctry == cn].mean():.2f}, {st[ctry == cn].mean():.2f}, {np.median(h[ctry == cn]):.2f}' for cn in so.COUNTRIES if (ctry == cn).sum() > 0))
    # ---- 1. the contours and the horizon together
    X = np.column_stack([c, s]); b, sd, p, nc = fit(dn[use], X[use], cell[use], nperm=nperm)
    P(f'\n1. THE AXIS (degrees north of east) ON THE PULL OF THE CONTOURS AND ON THE SUNRISE SHIFT OF THE HORIZON, inside {nc} half-degree squares:')
    P(f'   contours: {b[0]:+.2f} degrees at full pull (s.d. dealt again {sd[0]:.2f}; p {p[0]:.3f});  horizon: {b[1]:+.3f} degrees of axis for each degree of sunrise shift (s.d. dealt again {sd[1]:.3f}; p {p[1]:.3f})')
    P('      (if every church in the window were set on the sunrise it could see, the second number would be -1; if on true east, 0)')
    P(f'G1: {V(b[0] > 0 and p[0] <= 0.01)}  (the contours\' coefficient {b[0]:+.2f}, p {p[0]:.3f}; the line asks for more than 0 with p of 0.01 or less)')
    P(f'G2: {V(b[0] >= 3.0)}  (the same: {b[0]:+.2f} degrees; the line asks for 3 or more)')
    P(f'G3: {V(b[1] < 0 and p[1] <= 0.01)}  (the horizon\'s coefficient {b[1]:+.3f}, p {p[1]:.3f}; the line asks for less than 0 with p of 0.01 or less)')
    P(f'G4: {V(b[1] <= -0.2)}  (the same: {b[1]:+.3f}; the line asks for -0.2 or less)')
    bfar = coef(dn[use], np.column_stack([c, sf])[use], cell[use]); P(f'   (no line) with the horizon from 1 km outward in its place: contours {bfar[0]:+.2f}, horizon {bfar[1]:+.3f}; the horizon alone, the contours left out: {coef(dn[use], s[use][:, None], cell[use])[0]:+.3f}')
    per = [(cn, coef(dn[use & (ctry == cn)], X[use & (ctry == cn)], cell[use & (ctry == cn)]), int((use & (ctry == cn)).sum())) for cn in so.COUNTRIES if (use & (ctry == cn)).sum() >= 1500]
    if per:
        P('   (no line) by country with 1,500 or more in the fit, contours and horizon: ' + '; '.join(f'{cn} {bb[0]:+.1f}, {bb[1]:+.2f} ({m})' for cn, bb, m in per))
        loo = np.array([coef(dn[use & (ctry != cn)], X[use & (ctry != cn)], cell[use & (ctry != cn)]) for cn, _, _ in per]); P(f'   (no line) with each of those countries left out in turn: contours {loo[:, 0].min():+.2f} to {loo[:, 0].max():+.2f}; horizon {loo[:, 1].min():+.3f} to {loo[:, 1].max():+.3f}; the largest country holds {max(m for _, _, m in per) / use.sum():.2f} of the fit')
    k = use & fl
    if k.sum() >= 2000:
        bf, sdf, pf, ncf = fit(dn[k], s[k][:, None], cell[k], nperm=nperm)
        P(f'G5: {V(bf[0] < 0 and pf[0] <= 0.05)}  (flat sites alone, {int(k.sum())} outlines in {ncf} squares: the horizon\'s coefficient is {bf[0]:+.3f}, s.d. dealt again {sdf[0]:.3f}, p {pf[0]:.3f}; the line asks for less than 0 with p of 0.05 or less)')
    else: P(f'G5: NOT FED  ({int(k.sum())} flat sites in the fit)')
    yr = np.array([r['year'] if r['year'] is not None else 9999 for r in rows]); old = win & (yr <= 1499); co = collections.Counter(sq[old].tolist()); ko = old & np.array([co[k_] >= 10 for k_ in sq])
    if ko.sum() >= 1500:
        bo, sdo, po, nco = fit(dn[ko], X[ko], sq[ko], nperm=nperm)
        P(f'G6: {V(bo[1] < 0 and po[1] <= 0.05)}  (built to 1499 alone, {int(ko.sum())} outlines within 45 degrees of east in {nco} one-degree squares with 10 or more: contours {bo[0]:+.2f} (p {po[0]:.3f}); horizon {bo[1]:+.3f}, s.d. dealt again {sdo[1]:.3f}, p {po[1]:.3f}; the line asks for the horizon\'s to be less than 0 with p of 0.05 or less)')
    else: P(f'G6: NOT FED  ({int(ko.sum())} dated outlines)')
    # ---- 2. the choice of site: the church's own ground against the ground 1 km to the north, east, south and west of it
    P('\n2. THE CHOICE OF SITE: the church\'s own ground against the four control points 1 km off (sloping ground only, 5 in 100 or more); ranges by one-degree squares drawn again')
    cgn = np.hypot(cg[:, :, 0], cg[:, :, 1]); cst = cgn >= STEEP; rng = np.random.default_rng(20261205)
    def versus(site_yes, site_in, ctrl_yes, ctrl_in):
        S = np.zeros((len(usq), 4)); np.add.at(S[:, 0], sqi, (site_yes & site_in).astype(float)); np.add.at(S[:, 1], sqi, site_in.astype(float)); np.add.at(S[:, 2], sqi, (ctrl_yes & ctrl_in).sum(1).astype(float)); np.add.at(S[:, 3], sqi, ctrl_in.sum(1).astype(float))
        f_ = lambda v: v[0] / v[1] - v[2] / v[3] if v[1] > 0 and v[3] > 0 else float('nan'); tot = S.sum(0); ds = [f_(S[rng.integers(0, len(usq), len(usq))].sum(0)) for _ in range(ndraw)]; lo_, hi_ = np.nanpercentile(ds, [2.5, 97.5])
        return tot[0] / max(tot[1], 1), int(tot[1]), tot[2] / max(tot[3], 1), int(tot[3]), f_(tot), float(lo_), float(hi_)
    sa, ca = np.sin(np.radians(az)), np.cos(np.radians(az)); e_site = -(gx * sa + gy * ca) > 0; e_ctrl = -(cg[:, :, 0] * sa[:, None] + cg[:, :, 1] * ca[:, None]) > 0          # does the ground fall toward the church's east end?
    a = versus(e_site, win & st, e_ctrl, win[:, None] & cst)
    P(f'G7: {V(a[4] >= 0.05 and a[5] > 0)}  (the ground falls toward the east end of the church at {a[0]:.3f} of {a[1]} sloping sites within 45 degrees of east; laid the same way at their control points, at {a[2]:.3f} of {a[3]}; difference {a[4]:+.3f} ({a[5]:+.3f} to {a[6]:+.3f}); the line asks for 0.05 or more with the low end above 0)')
    a2 = versus(gx < 0, st, cg[:, :, 0] < 0, cst); P(f'   (no line) downhill in the eastern half, whatever the axis: {a2[0]:.3f} of {a2[1]} sloping sites against {a2[2]:.3f} of {a2[3]} control points; difference {a2[4]:+.3f} ({a2[5]:+.3f} to {a2[6]:+.3f})')
    a3 = versus(gy > 0, st, cg[:, :, 1] > 0, cst)
    P(f'G8: {V(a3[4] >= 0.05 and a3[5] > 0)}  (downhill lies in the southern half at {a3[0]:.3f} of {a3[1]} sloping sites against {a3[2]:.3f} of {a3[3]} control points; difference {a3[4]:+.3f} ({a3[5]:+.3f} to {a3[6]:+.3f}); the line asks for 0.05 or more with the low end above 0)')
    def octs(x, y): d_ = np.degrees(np.arctan2(-x, -y)) % 360.0; return ' '.join(f'{v:.3f}' for v in np.bincount((d_ // 45).astype(int) % 8, minlength=8) / max(len(d_), 1))
    P(f'   (no line) downhill by eighths of the compass from north through east (N-NE, NE-E, E-SE, SE-S, S-SW, SW-W, W-NW, NW-N): sites {octs(gx[st], gy[st])}; control points {octs(cg[:, :, 0][cst], cg[:, :, 1][cst])}')
    toward = [(cg[:, 0, 1] > 0)[cst[:, 0]], (cg[:, 1, 0] > 0)[cst[:, 1]], (cg[:, 2, 1] < 0)[cst[:, 2]], (cg[:, 3, 0] < 0)[cst[:, 3]]]
    P(f'   (no line) slope at 50 and 90 in 100: sites {q(g, (50, 90))}; control points {q(cgn.ravel(), (50, 90))}; share of each control point whose ground falls toward the church: ' + ', '.join(f'{k_} {(v.mean() if len(v) else float("nan")):.3f}' for k_, v in zip(CK, toward)))
    pc = []
    for cn in so.COUNTRIES:
        kc = ctry == cn
        if (kc & st).sum() >= 300 and cst[kc].sum() >= 300: pc.append(f'{cn} {(gx[kc & st] < 0).mean() - (cg[kc][:, :, 0] < 0)[cst[kc]].mean():+.2f}, {(gy[kc & st] > 0).mean() - (cg[kc][:, :, 1] > 0)[cst[kc]].mean():+.2f} ({int((kc & st).sum())})')
    P('   (no line) by country with 300 sloping sites, sites less control points, eastern half and southern half: ' + '; '.join(pc))
    # ---- 3. the heap on slopes and on the flat
    P('\n3. THE HEAP ON SLOPES AND ON THE FLAT')
    k = use & (st | fl); bd, sdd, pd, ncd = fit(dn[k], st[k].astype(float)[:, None], cell[k], nperm=nperm); bins = np.floor(az % 180.0).astype(int); OP = ostat.offset_plain_h; per = {}
    P(f'G9: {V(abs(bd[0]) < 1.5)}  (inside half-degree squares, churches within 45 degrees of east: the mean axis of the {int((k & st).sum())} on sloping sites less that of the {int((k & fl).sum())} on flat sites is {bd[0]:+.2f} degrees north of east (s.d. dealt again {sdd[0]:.2f}; p {pd[0]:.3f}); the line asks for less than 1.5 degrees either way: the ground does not move the heap)')
    if fl.sum() >= 2000:
        o, lo_, hi_ = ostat.boot(lat[fl], lon[fl], az[fl], OP, ndraw=ndraw); P(f'G10: {V(o >= 2.0)}  (the offset with no model of the {int(fl.sum())} flat sites, all countries together: {o:+.2f} ({lo_:+.2f} to {hi_:+.2f}) degrees north of east, range by one-degree squares drawn again; all sites {ostat.offset_plain(az)[0]:+.2f}; sloping sites {ostat.offset_plain(az[st])[0]:+.2f}; the line asks for 2 or more: on level ground the heap stands north of east all the same)')
    else: P(f'G10: NOT FED  ({int(fl.sum())} flat sites)')
    for cn in so.COUNTRIES:
        kc = ctry == cn
        if (kc & st).sum() >= 300 and (kc & fl).sum() >= 300:
            ix = np.unique(sqi[kc]); hs = np.zeros((len(ix), 180)); hfl = np.zeros((len(ix), 180)); pos = {v: i for i, v in enumerate(ix)}; ii = np.array([pos[v] for v in sqi[kc]]); np.add.at(hs, (ii[st[kc]], bins[kc][st[kc]]), 1.0); np.add.at(hfl, (ii[fl[kc]], bins[kc][fl[kc]]), 1.0)
            os_, of_ = OP(hs.sum(0)), OP(hfl.sum(0))
            if not (math.isnan(os_) or math.isnan(of_)): ns_, nf_ = int((kc & st).sum()), int((kc & fl).sum()); per[cn] = (os_, of_, ns_, nf_, ns_ * nf_ / (ns_ + nf_), hs, hfl)
    if per:
        d0 = sum(v[4] * (v[0] - v[1]) for v in per.values()) / sum(v[4] for v in per.values()); ds = []
        for _ in range(ndraw):
            num = den = 0.0
            for v in per.values():
                pick = rng.integers(0, len(v[5]), len(v[5])); os_, of_ = OP(v[5][pick].sum(0)), OP(v[6][pick].sum(0))
                if not (math.isnan(os_) or math.isnan(of_)): num += v[4] * (os_ - of_); den += v[4]
            if den > 0: ds.append(num / den)
        lo_, hi_ = np.percentile(ds, [2.5, 97.5]); P(f'   (no line) the offset with no model, sloping sites less flat sites, inside countries with 300 of each: {d0:+.2f} degrees ({lo_:+.2f} to {hi_:+.2f}, by one-degree squares drawn again); {len(per)} countries (the regions of a country differ, and its flat and its sloping sites lie in different ones)')
        P('      ' + '; '.join(f'{cn} {v[0]:+.1f} against {v[1]:+.1f} ({v[2]}, {v[3]})' for cn, v in per.items())); P(f'      the largest country carries {max(v[4] for v in per.values()) / sum(v[4] for v in per.values()):.2f} of the weight')
    # ---- 4. the regions on flat ground
    P('\n4. THE REGIONS ON FLAT GROUND (the offset with no model; flat sites are those under 2 in 100)')
    for name, bx, test, ask in (('G11', BOXB, lambda o: o >= 6.0, 'the belt (5 to 8 east, 46 to 51 north); the line asks for 6 degrees north of east or more'), ('G12', BOXC, lambda o: o <= -6.0, 'the Atlantic side of France (2 west to Greenwich, 44 to 48 north); the line asks for 6 degrees south of east or more')):
        kb = (lon >= bx[0]) & (lon < bx[1]) & (lat >= bx[2]) & (lat < bx[3]); kf = kb & fl
        if kf.sum() >= 300:
            o, lo_, hi_ = ostat.boot(lat[kf], lon[kf], az[kf], OP, ndraw=ndraw); oa = ostat.offset_plain(az[kb])[0]; osl = ostat.offset_plain(az[kb & st])[0] if (kb & st).sum() >= 100 else float('nan')
            P(f'{name}: {V(test(o))}  ({ask}: {o:+.2f} ({lo_:+.2f} to {hi_:+.2f}) on {int(kf.sum())} flat sites; all {int(kb.sum())} sites of the box {oa:+.2f}; its {int((kb & st).sum())} sloping sites {osl:+.2f})')
        else: P(f'{name}: NOT FED  ({int(kf.sum())} flat sites in the box)')
    nf = g >= NOTFLAT; xs = []; ys = []; keep = []
    for i in range(len(usq)):
        kq = sqi == i; a_, b_ = kq & fl, kq & nf
        if a_.sum() >= 80 and b_.sum() >= 80:
            oa, ob = ostat.offset_plain(az[a_])[0], ostat.offset_plain(az[b_])[0]
            if not (math.isnan(oa) or math.isnan(ob)): xs.append(oa); ys.append(ob); keep.append((az[kq], int(a_.sum()), int(b_.sum())))
    if len(xs) >= 30:
        r = float(np.corrcoef(xs, ys)[0, 1]); rc = []
        for _ in range(ndeal):          # the control: in each square two lots of the same sizes drawn from all its sites, whatever their ground
            x2 = []; y2 = []
            for azq, na, nb in keep:
                pm = rng.permutation(len(azq)); oa, ob = ostat.offset_plain(azq[pm[:na]])[0], ostat.offset_plain(azq[pm[na:na + nb]])[0]
                if not (math.isnan(oa) or math.isnan(ob)): x2.append(oa); y2.append(ob)
            rc.append(float(np.corrcoef(x2, y2)[0, 1]))
        mid = float(np.median(rc)); lo_, hi_ = np.percentile(rc, [2.5, 97.5])
        P(f'G13: {V(r >= 0.7 * mid)}  (over {len(xs)} one-degree squares with 80 flat sites and 80 sites of 3 in 100 or more, the two offsets go together at {r:+.3f}; two lots of the same sizes drawn from each square without regard to ground go together at {mid:+.3f} ({lo_:+.3f} to {hi_:+.3f}); the line asks for 0.7 of that or more: a square\'s direction is not its ground)')
        P(f'      s.d. over those squares: flat-site offsets {np.std(xs):.2f}, sloping-site offsets {np.std(ys):.2f}; middle of sloping less flat {np.median(np.array(ys) - np.array(xs)):+.2f}')
    else: P(f'G13: NOT FED  ({len(xs)} squares)')
def dry(seeds=1):
    """made-up churches on Luxembourg's real ground: each takes by lot the ground (site, horizon and control points) of one of that country's outlines, and is put in a made-up square"""
    L = list(csv.DictReader(open(D + 'out/ground/dev-lux2.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    base = [(float(r['gx']), float(r['gy']), float(np.median([float(r[k]) for k in HK])), float(np.median([float(r[k]) for k in FK])), [(float(r[k + 'gx']), float(r[k + 'gy'])) for k in CK]) for r in L]
    bdown = np.degrees(np.arctan2(-np.array([b_[0] for b_ in base]), -np.array([b_[1] for b_ in base]))) % 360.0
    kinds = ('nothing', 'contours', 'sunrise', 'both', 'nochoice', 'groundmade'); tally = {k: collections.Counter() for k in kinds}
    for kind in kinds:
        for sd_ in range(seeds):
            rng = np.random.default_rng(100 + sd_); rows = []; places = []          # (country, lat0, lon0, churches): 40 squares in five made-up countries, the belt's 15 squares and the Atlantic side's 8
            for i in range(40): places.append((so.COUNTRIES[i // 8], 44 + i % 4, 10 + i // 4, 1000))
            places += [('france', la, lo, 267) for la in range(46, 51) for lo in range(5, 8)] + [('france', la, lo, 500) for la in range(44, 48) for lo in (-2, -1)]
            for cn, la0, lo0, m in places:
                belt, atl = lo0 in (5, 6, 7), lo0 < 0; off = 12.0 if belt else -6.0 if atl else rng.normal(3.0, 5.0); aspect = 135.0 if belt else 45.0 if atl else rng.uniform(0, 360); w = None
                if kind == 'groundmade': off = 0.0; w = np.exp(1.5 * np.cos(np.radians(bdown - aspect))); w = w / w.sum()          # no direction of the square's own: its sites face one way, and the contours do the rest
                for j in rng.choice(len(base), m, p=w):
                    gx, gy, h, f, ctrl = base[j]; ctrl = list(ctrl); lat = la0 + rng.random(); lon = lo0 + rng.random()
                    if kind == 'nochoice': k_ = rng.integers(4); (gx, gy), ctrl[k_] = ctrl[k_], (gx, gy)          # the site's ground changes places with one of its control points: no choice of site
                    r = dict(country=cn, lat=float(lat), lon=float(lon), gx=gx, gy=gy, h=h, f=f, ctrl=ctrl, year=int(rng.choice([1200, 1800])) if rng.random() < 0.3 else None)
                    if rng.random() < 0.55:
                        c = float(pull(np.array([gx]), np.array([gy]))[0]); s = h * math.tan(math.radians(lat)); amt = 15.0 if kind == 'groundmade' else 8.0 if kind in ('contours', 'both') else 0.0
                        r['az'] = float((90 - (off + rng.normal(0, 12) + amt * c - (s if kind in ('sunrise', 'both') and rng.random() < 0.5 else 0.0))) % 180)          # half of the east-set churches aim at the sunrise they can see
                    else: r['az'] = float(rng.uniform(0, 180))
                    rows.append(r)
            buf = io.StringIO(); score(rows, out=buf, nperm=199 if seeds > 1 else 499, ndraw=200, ndeal=40); txt = buf.getvalue()
            if sd_ == 0: print(f'\n===== made-up churches on Luxembourg\'s ground: {kind} ====='); print(txt)
            for mm in re.finditer(r'^(G\d+): (HELD|FAILED|NOT FED)', txt, re.M): tally[kind][mm.group(1), mm.group(2)] += 1
    print(f'\n===== how often each line HELD, of {seeds} made-up worlds of each kind (and how often it was not fed) ====='); print('line   ' + ''.join(f'{k:>14s}' for k in kinds))
    for ln in [f'G{i}' for i in range(1, 14)]: print(f'{ln:6s} ' + ''.join(f'{tally[k][ln, "HELD"]:>9d} ({tally[k][ln, "NOT FED"]:>2d})' for k in kinds))
if __name__ == '__main__':
    if sys.argv[1:] == ['sealed']: score(read(D + 'out/axes', D + 'out/ground'))
    elif sys.argv[1:2] == ['dry']: dry(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    else: print('usage: score_ground.py sealed | dry [SEEDS]')
