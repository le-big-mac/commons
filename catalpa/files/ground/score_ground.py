# Is it the ground?  The scoring of ground/expectations-ground.md: church axes against the slope of the site and the height of the horizon to the east.
#   score_ground.py sealed       reads ~/orient/out/axes/COUNTRY.tsv and ~/orient/out/ground/COUNTRY.tsv (made by src/dem.py from the Copernicus elevation model)
#   score_ground.py dry [N]      the same lines on made-up churches set on the real ground of Luxembourg (the trial country, not one of the 21): nothing planted, and effects planted
import sys, os, csv, math, collections, io, re
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'dates')
import ostat, score_orient as so
from year import year
FLAT, STEEP, FULL, NOTFLAT = 0.02, 0.05, 0.10, 0.03          # a site is flat under 2 in 100 and sloping from 5 in 100; the pull of the contours counts in full from 10 in 100
BOXB = (5, 8, 46, 51); BOXC = (-2, 0, 44, 48)          # the belt and the Atlantic side of France, as drawn on the first page's map (whole one-degree squares)
HK = ('h80', 'h85', 'h90', 'h95', 'h100'); FK = ('f80', 'f85', 'f90', 'f95', 'f100'); CK = ('n', 'e', 's', 'w')
def ground_row(g): return dict(gx=float(g['gx']), gy=float(g['gy']), z=float(g['z']), h=float(np.median([float(g[k]) for k in HK])), f=float(np.median([float(g[k]) for k in FK])), ctrl=[(float(g[k + 'gx']), float(g[k + 'gy'])) for k in CK], cz=[float(g[k + 'z']) for k in CK])
def read(axes, ground):
    """the usable outlines (the first sheet's rule, the mended reader, each outline once) with their ground"""
    rows = []; seen = set()
    for c in so.COUNTRIES:
        G = {r['id']: r for r in csv.DictReader(open(os.path.join(ground, c + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
        for r in csv.DictReader(open(os.path.join(axes, c + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            if not ostat.use(r) or r['id'] in seen: continue
            seen.add(r['id']); rows.append(dict(country=c, lat=float(r['lat']), lon=float(r['lon']), az=float(r['az_w']), year=year(r['start_date']), **ground_row(G[r['id']])))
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
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'; n = len(rows); OP = ostat.offset_plain_h; rng = np.random.default_rng(20261205)
    az = np.array([r['az'] for r in rows]); lat = np.array([r['lat'] for r in rows]); lon = np.array([r['lon'] for r in rows]); gx = np.array([r['gx'] for r in rows]); gy = np.array([r['gy'] for r in rows]); z = np.array([r['z'] for r in rows])
    h = np.array([r['h'] for r in rows]); hf = np.array([r['f'] for r in rows]); cg = np.array([r['ctrl'] for r in rows]); cz = np.array([r['cz'] for r in rows]); ctry = np.array([r['country'] for r in rows])          # cg: outlines x 4 control points x (gx, gy)
    g = np.hypot(gx, gy); c = pull(gx, gy); t = np.tan(np.radians(lat)); s = h * t; sf = hf * t          # s: how far south (degrees) the raised horizon moves a sunrise near east
    st = g >= STEEP; fl = g < FLAT; bins = np.floor(az % 180.0).astype(int)
    sq = (np.floor(lat) * 1000 + np.floor(lon)).astype(np.int64); usq, first, sqi = np.unique(sq, return_index=True, return_inverse=True); sqlat = np.floor(lat[first]); sqlon = np.floor(lon[first])          # one-degree squares
    cell = (np.floor(lat * 2) * 10000 + np.floor(lon * 2)).astype(np.int64); ucell, celli = np.unique(cell, return_inverse=True)          # half-degree squares
    # each half-degree square's own direction: the offset with no model of all its outlines; east where that cannot be reckoned or comes out more than 30 degrees from east
    Hc = np.zeros((len(ucell), 180)); np.add.at(Hc, (celli, bins), 1.0); own = np.array([OP(Hc[i]) for i in range(len(ucell))]); own = np.where(np.isnan(own) | (np.abs(own) > 30.0), 0.0, own)[celli]
    dn = ((90.0 - az - own + 90.0) % 180.0) - 90.0; win = np.abs(dn) <= 45.0          # the axis in degrees north of its square's own direction; the window is 45 degrees either side of THAT
    dne = 90.0 - az; wine = np.abs(dne) <= 45.0          # the same about east (for the east end of the church, and for one figure with no line)
    cnt = collections.Counter(cell[win].tolist()); use = win & np.array([cnt[k] >= 30 for k in cell]); q = lambda v, ps: ', '.join(f'{np.percentile(v, p_):.3f}' for p_ in ps)
    P(f'usable outlines with their ground: {n}; within 45 degrees of their half-degree square\'s own direction: {int(win.sum())}; of those, in squares that hold 30 or more: {int(use.sum())} in {len(set(cell[use].tolist()))} squares')
    P(f'   the squares\' own directions (degrees north of east), at 10, 50, 90 in 100 of the outlines in the fit: {q(own[use], (10, 50, 90))}; set at east for want of a reckoning: {(own[use] == 0).mean():.3f} of them')
    P(f'   slope of the site (rise per metre), at 25, 50, 75, 90, 99 in 100: {q(g, (25, 50, 75, 90, 99))}; flat (under {FLAT}): {fl.mean():.3f}; sloping ({STEEP} or more): {st.mean():.3f}')
    P(f'   horizon to the east (degrees), at 25, 50, 75, 90, 99 in 100: {q(h, (25, 50, 75, 90, 99))}; from 1 km outward only: {q(hf, (25, 50, 75, 90, 99))}; the two go together at {np.corrcoef(h, hf)[0, 1]:.3f}')
    P('   by country, flat share, sloping share, middle horizon: ' + '; '.join(f'{cn} {fl[ctry == cn].mean():.2f}, {st[ctry == cn].mean():.2f}, {np.median(h[ctry == cn]):.2f}' for cn in so.COUNTRIES if (ctry == cn).sum() > 0))
    # ---- 1. the contours and the horizon together
    X = np.column_stack([c, s]); b, sd, p, nc = fit(dn[use], X[use], cell[use], nperm=nperm)
    P(f'\n1. THE AXIS (degrees north of the square\'s own direction) ON THE PULL OF THE CONTOURS AND ON THE SUNRISE SHIFT OF THE HORIZON, inside {nc} half-degree squares:')
    P(f'   contours: {b[0]:+.2f} degrees at full pull (s.d. dealt again {sd[0]:.2f}; p {p[0]:.3f});  horizon: {b[1]:+.3f} degrees of axis for each degree of sunrise shift (s.d. dealt again {sd[1]:.3f}; p {p[1]:.3f})')
    P('      (if every church in the window were set on the sunrise it could see, the second number would be -1; if on true east, 0)')
    P(f'G1: {V(b[0] > 0 and p[0] <= 0.01)}  (the contours\' coefficient {b[0]:+.2f}, p {p[0]:.3f}; the line asks for more than 0 with p of 0.01 or less)')
    P(f'G2: {V(b[0] >= 3.0)}  (the same: {b[0]:+.2f} degrees; the line asks for 3 or more)')
    P(f'G3: {V(b[1] < 0 and p[1] <= 0.01)}  (the horizon\'s coefficient {b[1]:+.3f}, p {p[1]:.3f}; the line asks for less than 0 with p of 0.01 or less)')
    P(f'G4: {V(b[1] <= -0.2)}  (the same: {b[1]:+.3f}; the line asks for -0.2 or less)')
    bfar = coef(dn[use], np.column_stack([c, sf])[use], cell[use]); P(f'   (no line) with the horizon from 1 km outward in its place: contours {bfar[0]:+.2f}, horizon {bfar[1]:+.3f}; the horizon alone, the contours left out: {coef(dn[use], s[use][:, None], cell[use])[0]:+.3f}')
    kn, ks = use & (own > 2.0), use & (own < 0.0); P('   (no line) the horizon\'s coefficient in squares whose own direction is more than 2 degrees north of east: ' + (f'{coef(dn[kn], X[kn], cell[kn])[1]:+.3f} ({int(kn.sum())})' if kn.sum() >= 500 else 'too few') + '; in squares that point south of east: ' + (f'{coef(dn[ks], X[ks], cell[ks])[1]:+.3f} ({int(ks.sum())})' if ks.sum() >= 500 else 'too few') + '  (a sunrise gives the same sign in both)')
    cnte = collections.Counter(cell[wine].tolist()); usee = wine & np.array([cnte[k] >= 30 for k in cell]); be = coef(dne[usee], X[usee], cell[usee])
    P(f'   (no line) with the window about east for every square, as this sheet first had it: contours {be[0]:+.2f}, horizon {be[1]:+.3f} ({int(usee.sum())} outlines); that window lets a thinner heap under a high horizon pass for a sunrise')
    per = [(cn, coef(dn[use & (ctry == cn)], X[use & (ctry == cn)], cell[use & (ctry == cn)]), int((use & (ctry == cn)).sum())) for cn in so.COUNTRIES if (use & (ctry == cn)).sum() >= 1500]
    if per:
        P('   (no line) by country with 1,500 or more in the fit, contours and horizon: ' + '; '.join(f'{cn} {bb[0]:+.1f}, {bb[1]:+.2f} ({m})' for cn, bb, m in per))
        loo = np.array([coef(dn[use & (ctry != cn)], X[use & (ctry != cn)], cell[use & (ctry != cn)]) for cn, _, _ in per]); P(f'   (no line) with each of those countries left out in turn: contours {loo[:, 0].min():+.2f} to {loo[:, 0].max():+.2f}; horizon {loo[:, 1].min():+.3f} to {loo[:, 1].max():+.3f}; the largest country holds {max(m for _, _, m in per) / use.sum():.2f} of the fit')
    P(f'   (no line) the contours\' coefficient times the mean pull of the sites in the fit ({c[use].mean():+.3f}): {b[0] * c[use].mean():+.2f} degrees: the part of the heap\'s northward set that the fitted turning makes')
    k = use & fl
    if k.sum() >= 2000:
        bf, sdf, pf, ncf = fit(dn[k], X[k], cell[k], nperm=nperm)
        P(f'G5: {V(bf[1] < 0 and pf[1] <= 0.05)}  (flat sites alone, {int(k.sum())} outlines in {ncf} squares, the contours kept in the fit: the horizon\'s coefficient is {bf[1]:+.3f}, s.d. dealt again {sdf[1]:.3f}, p {pf[1]:.3f}; contours {bf[0]:+.2f}; the line asks for the horizon\'s to be less than 0 with p of 0.05 or less)')
    else: P(f'G5: NOT FED  ({int(k.sum())} flat sites in the fit)')
    yr = np.array([r['year'] if r['year'] is not None else 9999 for r in rows]); old = win & (yr <= 1499); co = collections.Counter(sq[old].tolist()); ko = old & np.array([co[k_] >= 10 for k_ in sq])
    if ko.sum() >= 1500:
        bo, sdo, po, nco = fit(dn[ko], X[ko], sq[ko], nperm=nperm)
        P(f'G6: {V(bo[1] < 0 and po[1] <= 0.05)}  (built to 1499 alone, {int(ko.sum())} outlines in the window, in {nco} one-degree squares with 10 or more: contours {bo[0]:+.2f} (p {po[0]:.3f}); horizon {bo[1]:+.3f}, s.d. dealt again {sdo[1]:.3f}, p {po[1]:.3f}; the line asks for the horizon\'s to be less than 0 with p of 0.05 or less)')
    else: P(f'G6: NOT FED  ({int(ko.sum())} dated outlines)')
    # ---- 2. the choice of site: the church's own ground against the ground 1 km to the north, east, south and west of it
    P('\n2. THE CHOICE OF SITE: the church\'s own ground against the four control points 1 km off (sloping ground only, 5 in 100 or more); ranges by one-degree squares drawn again')
    cgn = np.hypot(cg[:, :, 0], cg[:, :, 1]); cst = cgn >= STEEP; low = cz <= z[:, None]
    def versus(site_yes, site_in, ctrl_yes, ctrl_in):
        S = np.zeros((len(usq), 4)); np.add.at(S[:, 0], sqi, (site_yes & site_in).astype(float)); np.add.at(S[:, 1], sqi, site_in.astype(float)); np.add.at(S[:, 2], sqi, (ctrl_yes & ctrl_in).sum(1).astype(float)); np.add.at(S[:, 3], sqi, ctrl_in.sum(1).astype(float))
        f_ = lambda v: v[0] / v[1] - v[2] / v[3] if v[1] > 0 and v[3] > 0 else float('nan'); tot = S.sum(0); ds = [f_(S[rng.integers(0, len(usq), len(usq))].sum(0)) for _ in range(ndraw)]; lo_, hi_ = np.nanpercentile(ds, [2.5, 97.5])
        return tot[0] / max(tot[1], 1), int(tot[1]), tot[2] / max(tot[3], 1), int(tot[3]), f_(tot), float(lo_), float(hi_)
    sa, ca = np.sin(np.radians(az)), np.cos(np.radians(az)); e_site = -(gx * sa + gy * ca) > 0; e_ctrl = -(cg[:, :, 0] * sa[:, None] + cg[:, :, 1] * ca[:, None]) > 0          # does the ground fall toward the church's east end?
    a = versus(e_site, wine & st, e_ctrl, wine[:, None] & cst)
    P(f'G7: {V(a[4] >= 0.05 and a[5] > 0)}  (the ground falls toward the east end of the church at {a[0]:.3f} of {a[1]} sloping sites within 45 degrees of east; laid the same way at their control points, at {a[2]:.3f} of {a[3]}; difference {a[4]:+.3f} ({a[5]:+.3f} to {a[6]:+.3f}); the line asks for 0.05 or more with the low end above 0)')
    al = versus(e_site, wine & st, e_ctrl, wine[:, None] & cst & low); P(f'   (no line) against the control points that lie no higher than the church\'s site: {al[2]:.3f} of {al[3]}; difference {al[4]:+.3f} ({al[5]:+.3f} to {al[6]:+.3f})  (churches lie low, and low ground has its own fall)')
    a2 = versus(gx < 0, st, cg[:, :, 0] < 0, cst); P(f'   (no line) downhill in the eastern half, whatever the axis: {a2[0]:.3f} of {a2[1]} sloping sites against {a2[2]:.3f} of {a2[3]} control points; difference {a2[4]:+.3f} ({a2[5]:+.3f} to {a2[6]:+.3f})')
    a3 = versus(gy > 0, st, cg[:, :, 1] > 0, cst)
    P(f'G8: {V(a3[4] >= 0.05 and a3[5] > 0)}  (downhill lies in the southern half at {a3[0]:.3f} of {a3[1]} sloping sites against {a3[2]:.3f} of {a3[3]} control points; difference {a3[4]:+.3f} ({a3[5]:+.3f} to {a3[6]:+.3f}); the line asks for 0.05 or more with the low end above 0)')
    a3l = versus(gy > 0, st, cg[:, :, 1] > 0, cst & low); P(f'   (no line) against the control points that lie no higher than the church\'s site: {a3l[2]:.3f} of {a3l[3]}; difference {a3l[4]:+.3f} ({a3l[5]:+.3f} to {a3l[6]:+.3f})')
    def octs(x, y): d_ = np.degrees(np.arctan2(-x, -y)) % 360.0; return ' '.join(f'{v:.3f}' for v in np.bincount((d_ // 45).astype(int) % 8, minlength=8) / max(len(d_), 1))
    P(f'   (no line) downhill by eighths of the compass from north through east (N-NE, NE-E, E-SE, SE-S, S-SW, SW-W, W-NW, NW-N): sites {octs(gx[st], gy[st])}; control points {octs(cg[:, :, 0][cst], cg[:, :, 1][cst])}')
    toward = [(cg[:, 0, 1] > 0)[cst[:, 0]], (cg[:, 1, 0] > 0)[cst[:, 1]], (cg[:, 2, 1] < 0)[cst[:, 2]], (cg[:, 3, 0] < 0)[cst[:, 3]]]
    P(f'   (no line) slope at 50 and 90 in 100: sites {q(g, (50, 90))}; control points {q(cgn.ravel(), (50, 90))}; the site lies no higher than its control point at {(cz >= z[:, None]).mean():.3f}; share of each control point whose ground falls toward the church: ' + ', '.join(f'{k_} {(v.mean() if len(v) else float("nan")):.3f}' for k_, v in zip(CK, toward)))
    pc = []
    for cn in so.COUNTRIES:
        kc = ctry == cn
        if (kc & st).sum() >= 300 and cst[kc].sum() >= 300: pc.append(f'{cn} {(gx[kc & st] < 0).mean() - (cg[kc][:, :, 0] < 0)[cst[kc]].mean():+.2f}, {(gy[kc & st] > 0).mean() - (cg[kc][:, :, 1] > 0)[cst[kc]].mean():+.2f} ({int((kc & st).sum())})')
    P('   (no line) by country with 300 sloping sites, sites less control points, eastern half and southern half: ' + '; '.join(pc))
    # ---- 3. the heap on slopes and on the flat
    P('\n3. THE HEAP ON SLOPES AND ON THE FLAT')
    k = use & (st | fl); bd, sdd, pd, ncd = fit(dn[k], st[k].astype(float)[:, None], cell[k], nperm=nperm)
    P(f'G9: {V(abs(bd[0]) < 1.5)}  (inside half-degree squares, churches in the window: the mean axis of the {int((k & st).sum())} on sloping sites less that of the {int((k & fl).sum())} on flat sites is {bd[0]:+.2f} degrees (s.d. dealt again {sdd[0]:.2f}; p {pd[0]:.3f}); the line asks for less than 1.5 degrees either way: sloping ground does not move the heap one way)')
    Ha = np.zeros((len(usq), 180)); Hf = np.zeros((len(usq), 180)); np.add.at(Ha, (sqi, bins), 1.0); np.add.at(Hf, (sqi[fl], bins[fl]), 1.0); na = Ha.sum(1); nfl = Hf.sum(1)
    def flat_all(insq):
        """the offset with no model of the flat sites, each one-degree square's flat sites weighted up to its count of all sites, against all sites of the same squares (squares with 20 flat sites or more)"""
        kq = insq & (nfl >= 20); W = (na[kq] / np.maximum(nfl[kq], 1))[:, None] * Hf[kq]; A = Ha[kq]; m = int(kq.sum())
        if m == 0: return float('nan'), float('nan'), float('nan'), float('nan'), 0, 0, 0
        ds = [OP(W[ix].sum(0)) for ix in (rng.integers(0, m, m) for _ in range(ndraw))]; lo_, hi_ = np.nanpercentile(ds, [2.5, 97.5]); return OP(W.sum(0)), float(lo_), float(hi_), OP(A.sum(0)), int(nfl[kq].sum()), int(na[kq].sum()), m
    for name, insq, need, test, ask in (('G10', np.ones(len(usq), bool), 2000, lambda o: o >= 2.0, 'all countries together; the line asks for 2 degrees north of east or more: on level ground the heap stands north of east all the same'),
                                        ('G11', (sqlon >= BOXB[0]) & (sqlon < BOXB[1]) & (sqlat >= BOXB[2]) & (sqlat < BOXB[3]), 300, lambda o: o >= 6.0, 'the belt (5 to 8 east, 46 to 51 north); the line asks for 6 degrees north of east or more'),
                                        ('G12', (sqlon >= BOXC[0]) & (sqlon < BOXC[1]) & (sqlat >= BOXC[2]) & (sqlat < BOXC[3]), 300, lambda o: o <= -6.0, 'the Atlantic side of France (2 west to Greenwich, 44 to 48 north); the line asks for 6 degrees south of east or more')):
        if name == 'G11': P('\n4. THE REGIONS ON FLAT GROUND (the offset with no model; flat sites are those under 2 in 100; each one-degree square\'s flat sites weighted up to its count of all sites)')
        o, lo_, hi_, oa, m_f, m_a, m_sq = flat_all(insq)
        if m_f >= need and not math.isnan(o): P(f'{name}: {V(test(o))}  ({ask}: flat sites {o:+.2f} ({lo_:+.2f} to {hi_:+.2f}), {m_f} of them in {m_sq} one-degree squares that have 20 or more; all {m_a} sites of the same squares {oa:+.2f})')
        else: P(f'{name}: NOT FED  ({m_f} flat sites in {m_sq} squares)')
    nf = g >= NOTFLAT; fkey = (np.floor(lat * 4) * 100000 + np.floor(lon * 4)).astype(np.int64); xs = []; ys = []; keep = []
    for i in range(len(usq)):
        kq = sqi == i; a_, b_ = kq & fl, kq & nf
        if a_.sum() >= 80 and b_.sum() >= 80:
            oa, ob = ostat.offset_plain(az[a_])[0], ostat.offset_plain(az[b_])[0]
            if not (math.isnan(oa) or math.isnan(ob)): xs.append(oa); ys.append(ob); keep.append([(az[kq & (fkey == f_)], int((a_ & (fkey == f_)).sum()), int((b_ & (fkey == f_)).sum())) for f_ in np.unique(fkey[kq])])
    if len(xs) >= 30:
        r = float(np.corrcoef(xs, ys)[0, 1]); rc = []
        for _ in range(ndeal):          # the control: two lots dealt without regard to ground, each quarter-degree field of the square giving to them as many as it has flat and sloping sites
            x2 = []; y2 = []
            for fields in keep:
                A_ = []; B_ = []
                for azf, na_, nb_ in fields: pm = rng.permutation(len(azf)); A_.append(azf[pm[:na_]]); B_.append(azf[pm[na_:na_ + nb_]])
                oa, ob = ostat.offset_plain(np.concatenate(A_))[0], ostat.offset_plain(np.concatenate(B_))[0]
                if not (math.isnan(oa) or math.isnan(ob)): x2.append(oa); y2.append(ob)
            rc.append(float(np.corrcoef(x2, y2)[0, 1]))
        mid = float(np.median(rc)); lo_, hi_ = np.percentile(rc, [2.5, 97.5])
        P(f'G13: {V(r >= 0.7 * mid)}  (over {len(xs)} one-degree squares with 80 flat sites and 80 sites of 3 in 100 or more, the two offsets go together at {r:+.3f}; two lots dealt without regard to ground, quarter-degree field by field in the same numbers, go together at {mid:+.3f} ({lo_:+.3f} to {hi_:+.3f}); the line asks for 0.7 of that or more: a square\'s direction is not its ground)')
        P(f'      s.d. over those squares: flat-site offsets {np.std(xs):.2f}, sloping-site offsets {np.std(ys):.2f}; middle of sloping less flat {np.median(np.array(ys) - np.array(xs)):+.2f}')
    else: P(f'G13: NOT FED  ({len(xs)} squares)')
    mc = np.bincount(sqi, c) / na; osq = np.array([OP(Ha[i]) if na[i] >= 150 else float('nan') for i in range(len(usq))]); kq = ~np.isnan(osq)
    if kq.sum() >= 30:
        r = float(np.corrcoef(osq[kq], mc[kq])[0, 1]); ix = np.where(kq)[0]; ds = [float(np.corrcoef(osq[j], mc[j])[0, 1]) for j in (ix[rng.integers(0, len(ix), len(ix))] for _ in range(ndraw))]; lo_, hi_ = np.percentile(ds, [2.5, 97.5])
        P(f'G14: {V(abs(r) < 0.3)}  (over {int(kq.sum())} one-degree squares with 150 outlines or more, the square\'s offset goes together with the mean pull of its sites\' contours at {r:+.3f} ({lo_:+.3f} to {hi_:+.3f}, squares drawn again); the line asks for less than 0.3 either way: the regions are not laid out by their slopes)')
        P(f'      s.d. over those squares: offsets {np.std(osq[kq]):.2f} degrees, mean pull {np.std(mc[kq]):.3f}; the straight line through them: {np.polyfit(mc[kq], osq[kq], 1)[0]:+.1f} degrees of offset for a mean pull of 1')
    else: P(f'G14: NOT FED  ({int(kq.sum())} squares)')
KINDS = ('nothing', 'contours', 'sunrise', 'both', 'nochoice', 'groundmade', 'fewer')
def dry(seeds=1):
    """made-up churches on Luxembourg's real ground: each takes by lot the ground (site, horizon and control points) of one of that country's usable outlines, and is put in a made-up square"""
    base = [ground_row(r) for r in csv.DictReader(open(D + 'out/ground/dev-lux.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)]
    bdown = np.degrees(np.arctan2(-np.array([b_['gx'] for b_ in base]), -np.array([b_['gy'] for b_ in base]))) % 360.0; tally = {k: collections.Counter() for k in KINDS}
    for kind in KINDS:
        for sd_ in range(seeds):
            rng = np.random.default_rng(100 + sd_); rows = []; places = []          # (country, lat0, lon0, churches): 40 squares in five made-up countries, the belt's 15 squares and the Atlantic side's 8
            for i in range(40): places.append((so.COUNTRIES[i // 8], 44 + i % 4, 10 + i // 4, 1000))
            places += [('france', la, lo, 267) for la in range(46, 51) for lo in range(5, 8)] + [('france', la, lo, 500) for la in range(44, 48) for lo in (-2, -1)]
            for cn, la0, lo0, m in places:
                belt, atl = lo0 in (5, 6, 7), lo0 < 0; off = 12.0 if belt else -6.0 if atl else rng.normal(3.0, 5.0); aspect = 135.0 if belt else 45.0 if atl else rng.uniform(0, 360); w = None
                if kind == 'groundmade': off = 0.0; w = np.exp(1.5 * np.cos(np.radians(bdown - aspect))); w = w / w.sum()          # no direction of the square's own: its sites face one way, and the contours do the rest
                for j in rng.choice(len(base), m, p=w):
                    r = dict(base[j]); r['ctrl'] = list(r['ctrl']); r['cz'] = list(r['cz']); lat = la0 + rng.random(); lon = lo0 + rng.random()
                    if kind == 'nochoice': k_ = rng.integers(4); (r['gx'], r['gy']), r['ctrl'][k_] = r['ctrl'][k_], (r['gx'], r['gy']); r['z'], r['cz'][k_] = r['cz'][k_], r['z']          # the site's ground changes places with one of its control points: no choice of site
                    r.update(country=cn, lat=float(lat), lon=float(lon), year=int(rng.choice([1200, 1800])) if rng.random() < 0.3 else None)
                    c = float(pull(np.array([r['gx']]), np.array([r['gy']]))[0]); s = r['h'] * math.tan(math.radians(lat)); share = max(0.25, 0.75 - 0.06 * s) if kind == 'fewer' else 0.55          # fewer: no Sun; fewer churches are set toward east under a high horizon
                    if rng.random() < share:
                        amt = 15.0 if kind == 'groundmade' else 8.0 if kind in ('contours', 'both') else 0.0
                        r['az'] = float((90 - (off + rng.normal(0, 12) + amt * c - (s if kind in ('sunrise', 'both') and rng.random() < 0.5 else 0.0))) % 180)          # half of the east-set churches aim at the sunrise they can see
                    else: r['az'] = float(rng.uniform(0, 180))
                    rows.append(r)
            buf = io.StringIO(); score(rows, out=buf, nperm=199 if seeds > 1 else 499, ndraw=200, ndeal=40); txt = buf.getvalue()
            if sd_ == 0: print(f'\n===== made-up churches on Luxembourg\'s ground: {kind} ====='); print(txt)
            for mm in re.finditer(r'^(G\d+): (HELD|FAILED|NOT FED)', txt, re.M): tally[kind][mm.group(1), mm.group(2)] += 1
    print(f'\n===== how often each line HELD, of {seeds} made-up worlds of each kind (and how often it was not fed) ====='); print('line   ' + ''.join(f'{k:>13s}' for k in KINDS))
    for ln in [f'G{i}' for i in range(1, 15)]: print(f'{ln:6s} ' + ''.join(f'{tally[k][ln, "HELD"]:>8d} ({tally[k][ln, "NOT FED"]:>2d})' for k in KINDS))
if __name__ == '__main__':
    if sys.argv[1:] == ['sealed']: score(read(D + 'out/axes', D + 'out/ground'))
    elif sys.argv[1:2] == ['dry']: dry(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    else: print('usage: score_ground.py sealed | dry [SEEDS]')
