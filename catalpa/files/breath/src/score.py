# Does the twilight at a sky meter follow the ozone that the sunlight crossed on its way?
#   score.py SAMPLE STORE [--plant X]
#     SAMPLE  new | inhand | inhand_late
#             new          the 187 new units (out/pass_new.csv): lines Z1 to Z6 and Z9
#             inhand       the sixteen in-hand units before 1 December 2025 (out/pass_inhand.csv): lines Z7 and Z8
#             inhand_late  the in-hand units from 1 December 2025 on: printed, no line (they share their sky with 'new')
#     STORE   a folder of daily ozone grids (o3_YYYYMMDD.txt), or made:<seed> for a made-up ozone world held in memory
#     --plant X   add X degrees of Sun depth per 100 DU of the (made-up) ozone anomaly toward the Sun to every anomaly:
#                 a trial of whether the program finds what was put in
#
# The measure. For every clear twilight passage of a brightness level that has an anomaly (tw.anomalies; an anomaly
# beyond 0.3 degree either way is counted as 0.3: to leave such passages out shrinks any slope, by a fifth in the
# made-up trial, and to take them whole lets a few cloudy twilights weigh too much), the ozone anomaly
# (ozone.Store.at) is taken at four places and times:
#   TOWARD   the place reached from the meter by going, toward the Sun's azimuth, as many degrees of arc as the Sun is
#            below the horizon (about 5 at level 12, about 6.5 at level 14): there the sunlight that lights the air
#            overhead passes nearest the ground, and it crosses the ozone layer for some 400 to 500 km either side
#   AWAY     the same distance in the opposite direction
#   OVER     at the meter
#   LATER    at TOWARD, ten days later
# The SLOPE is that of a straight line by least squares, anomaly of Sun depth against ozone anomaly, in degrees per
# 100 Dobson units, over all passages of the sample pooled. A negative slope is a twilight that is fainter where there
# is more ozone. Its INTERVAL is the middle 95 per cent of 2,000 slopes got by drawing, with replacement, whole blocks
# of five calendar days (all meters together), since meters share their weather and days are not independent.
# A passage is used in a figure if the places that figure names have an ozone value on the grids either side of it.
#
# A WATCHER (watch.watchers): for a clear passage, the nearest other meter of either sample, with an infrared
# temperature, standing within 300 km of the passage's TOWARD, that has a passage of the same level and kind within
# three hours. Its flag is 1 (cloud) if its sky was less than 15 degrees colder than its enclosure at that passage.
import sys, os, csv
import numpy as np
sys.path.insert(0, '/home/agent1/breath/src'); import tw, ozone, watch
B = '/home/agent1/breath/'; CLIP = 0.3; BLOCK = 5; NBOOT = 2000; LAG = 10 * 86400.0
CUT = 186710400.0                                                   # 1 December 2025, 00:00 UTC, in seconds since 2020-01-01
class MadeUp(ozone.Store):
    """a made-up ozone world: forty waves, 1,500 to 6,000 km long, drifting east at 5 to 15 m/s, summing to about 20 DU
    of scatter round 320 DU with a yearly wave of 30 DU; nothing to do with any real day"""
    def __init__(self, seed, d0, d1):
        rng = np.random.default_rng(seed); self.d0, self.d1 = d0, d1; self._cache = {}; K = 40
        lam = rng.uniform(1500, 6000, K); th = rng.uniform(-0.6, 0.6, K); k = 2 * np.pi / lam
        self.kx, self.ky = k * np.cos(th), k * np.sin(th); self.c = rng.uniform(5, 15, K) * 86.4          # km a day
        self.ph = rng.uniform(0, 2 * np.pi, K); self.amp = 20.0 * np.sqrt(2.0 / K) * rng.uniform(0.5, 1.5, K) / 1.04
    def series(self, lat, lon):
        i = int(np.clip(np.floor(lat + 90.0), 0, 179)); j = int(np.floor(((lon + 180.0) % 360.0))) % 360
        if (i, j) in self._cache: return self._cache[(i, j)]
        la, lo = i - 89.5, j - 179.5; x = 111.2 * lo * np.cos(np.radians(la)); y = 111.2 * la
        d = np.arange(self.d0, self.d1 + 1); tt = d + (13.5 - lo / 15.0) / 24.0
        v = 320.0 + 30.0 * np.cos(2 * np.pi * (d - 90) / 365.25) + (self.amp[None, :] * np.cos(self.kx[None, :] * (x - self.c[None, :] * tt[:, None]) + self.ky[None, :] * y + self.ph[None, :])).sum(axis=1)
        a = np.full(len(v), np.nan)
        for q in range(len(v)):
            w = np.r_[v[max(0, q - ozone.WINDOW):q], v[q + 1:q + ozone.WINDOW + 1]]
            if len(w) >= ozone.LEAST: a[q] = v[q] - np.median(w)
        self._cache[(i, j)] = (v, a); return v, a
def at_points(store, lat, lon, t):
    """ozone value and anomaly at many places and instants (grouped by the grid's cell)"""
    lat = np.asarray(lat, float); lon = np.asarray(lon, float); t = np.asarray(t, float)
    val = np.full(len(t), np.nan); an = np.full(len(t), np.nan)
    ci = np.clip(np.floor(lat + 90.0), 0, 179).astype(int); cj = np.floor((lon + 180.0) % 360.0).astype(int) % 360; key = ci * 360 + cj
    for k in np.unique(key):
        s = np.where(key == k)[0]; v, a = store.at(float(np.median(lat[s])), float(cj[s[0]] - 179.5), t[s]); val[s] = v; an[s] = a
    return val, an
def tables(sample):
    """the full table of the sample's own passages, and the table in which watchers are looked for (both samples, where both exist)"""
    own = 'new' if sample == 'new' else 'inhand'; T = watch.table(own)
    oth = 'inhand' if own == 'new' else 'new'
    if os.path.exists(B + f'out/pass_{oth}.csv'):
        O = watch.table(oth); W = {k: np.concatenate([T[k], O[k]]) for k in T}
    else: W = T
    return T, W
def fit(X, y, blocks, nboot=NBOOT, seed=1):
    """least squares of y on the columns of X with a constant; returns the coefficients of X's columns, and their
    bootstrap draws by whole blocks"""
    X = np.column_stack([np.ones(len(y))] + [np.asarray(c, float) for c in X]); p = X.shape[1]
    ub, inv = np.unique(blocks, return_inverse=True); nb = len(ub)
    XtX = np.zeros((nb, p, p)); Xty = np.zeros((nb, p))
    np.add.at(XtX, inv, X[:, :, None] * X[:, None, :]); np.add.at(Xty, inv, X * y[:, None])
    b = np.linalg.solve(XtX.sum(0), Xty.sum(0))[1:]
    rng = np.random.default_rng(seed); draws = np.full((nboot, p - 1), np.nan)
    for i in range(nboot):
        w = np.bincount(rng.integers(0, nb, nb), minlength=nb).astype(float)
        try: draws[i] = np.linalg.solve((XtX * w[:, None, None]).sum(0), (Xty * w[:, None]).sum(0))[1:]
        except np.linalg.LinAlgError: pass
    return b, draws
def iv(draws, j=0): return float(np.nanpercentile(draws[:, j], 2.5)), float(np.nanpercentile(draws[:, j], 97.5))
def measures(sample, store, plant=0.0, without=None):
    """without: a set of units to leave out (a description, not a line)"""
    T, W = tables(sample); n_all = len(T['t'])
    keep = ~np.isnan(T['a'])
    if sample == 'inhand': keep &= T['t'] < CUT
    if sample == 'inhand_late': keep &= T['t'] >= CUT
    if without: keep &= ~np.isin(T['u'], list(without))
    idx = np.where(keep)[0]; u, t, k, lv, d, a, la, lo, te, ts = (T[z][idx] for z in ('u', 't', 'k', 'lv', 'd', 'a', 'la', 'lo', 'te', 'ts'))
    M = dict(sample=sample, units_all=len(set(u)), rows=len(idx))
    if len(idx) == 0: return M
    alt, az = tw.sun_altaz(t, la, lo)
    tla, tlo = tw.along(la, lo, az, d); ala, alo = tw.along(la, lo, az + 180.0, d)
    _, o_tow = at_points(store, tla, tlo, t); _, o_awy = at_points(store, ala, alo, t); _, o_ovr = at_points(store, la, lo, t); _, o_lat = at_points(store, tla, tlo, t + LAG)
    if plant: a = a + plant * np.where(np.isnan(o_tow), 0.0, o_tow) / 100.0
    far = np.abs(a) > CLIP; a = np.clip(a, -CLIP, CLIP)
    blocks = np.floor(t / 86400.0 / BLOCK).astype(int)
    # the enclosure temperature's own anomaly, made as the depth's is (for a description)
    tea = np.full(len(idx), np.nan)
    for uu in set(u):
        for L in (12.0, 14.0):
            q = np.where((u == uu) & (lv == L))[0]
            if len(q): tea[q] = tw.anomalies(t[q], k[q], te[q], np.ones(len(q), bool))
    for L in (12.0, 14.0):
        tag = f'{L:.0f}'; s = (lv == L) & ~np.isnan(o_tow)
        x = o_tow[s] / 100.0; y = a[s]; bl_ = blocks[s]
        M['n' + tag] = int(s.sum()); M['units' + tag] = len(set(u[s])); M['days' + tag] = len(set(np.floor(t[s] / 86400.0))); M['clipped' + tag] = int((s & far).sum())
        M['no_ozone' + tag] = int(((lv == L) & np.isnan(o_tow)).sum())
        if s.sum() < 200: continue
        M['sd_o3_' + tag] = float(np.std(o_tow[s])); M['sd_a_' + tag] = float(np.std(y))
        b, dr = fit([x], y, bl_); M['b' + tag] = float(b[0]); M['iv' + tag] = iv(dr); M['r' + tag] = float(np.corrcoef(x, y)[0, 1])
        for nm, kk in (('dusk', 1), ('dawn', -1)):
            q = k[s] == kk
            if q.sum() >= 100: bb, dd = fit([x[q]], y[q], bl_[q]); M[f'b{tag}_{nm}'] = float(bb[0]); M[f'iv{tag}_{nm}'] = iv(dd); M[f'n{tag}_{nm}'] = int(q.sum())
        sa = s & ~np.isnan(o_awy)                                      # TOWARD and AWAY together
        if sa.sum() >= 200:
            b2, d2 = fit([o_tow[sa] / 100.0, o_awy[sa] / 100.0], a[sa], blocks[sa]); M['b2_' + tag] = (float(b2[0]), float(b2[1])); M['n2_' + tag] = int(sa.sum())
            M['iv2diff_' + tag] = (float(np.nanpercentile(d2[:, 0] - d2[:, 1], 2.5)), float(np.nanpercentile(d2[:, 0] - d2[:, 1], 97.5)))
            ba, da = fit([o_awy[sa] / 100.0], a[sa], blocks[sa]); M['b_away_' + tag] = float(ba[0]); M['iv_away_' + tag] = iv(da); M['r_ta_' + tag] = float(np.corrcoef(o_tow[sa], o_awy[sa])[0, 1])
        so = s & ~np.isnan(o_ovr)                                      # TOWARD and OVER together
        if so.sum() >= 200:
            b3, d3 = fit([o_tow[so] / 100.0, o_ovr[so] / 100.0], a[so], blocks[so]); M['b3_' + tag] = (float(b3[0]), float(b3[1])); M['iv3_' + tag] = (iv(d3, 0), iv(d3, 1)); M['n3_' + tag] = int(so.sum())
            bo, do = fit([o_ovr[so] / 100.0], a[so], blocks[so]); M['b_over_' + tag] = float(bo[0]); M['iv_over_' + tag] = iv(do); M['r_to_' + tag] = float(np.corrcoef(o_tow[so], o_ovr[so])[0, 1])
        sl = s & ~np.isnan(o_lat)                                      # the same passages against the ozone of ten days later and of the day
        if sl.sum() >= 200:
            bl2, dl = fit([o_lat[sl] / 100.0], a[sl], blocks[sl]); bs, ds = fit([o_tow[sl] / 100.0], a[sl], blocks[sl])
            M['b_later_' + tag] = float(bl2[0]); M['iv_later_' + tag] = iv(dl); M['b_same_' + tag] = float(bs[0]); M['n_later_' + tag] = int(sl.sum())
        sc = s & (ts - te <= -20.0)                                    # a description: the clearest passages only
        if sc.sum() >= 200: bc, dc = fit([o_tow[sc] / 100.0], a[sc], blocks[sc]); M['b_clearest_' + tag] = float(bc[0]); M['iv_clearest_' + tag] = iv(dc); M['n_clearest_' + tag] = int(sc.sum())
        st = s & ~np.isnan(tea)                                        # a description: the enclosure's temperature fitted beside
        if st.sum() >= 200: bt, dt_ = fit([o_tow[st] / 100.0, tea[st] / 10.0], a[st], blocks[st]); M['b_temp_' + tag] = (float(bt[0]), float(bt[1])); M['iv_temp_' + tag] = (iv(dt_, 0), iv(dt_, 1)); M['n_temp_' + tag] = int(st.sum())
        per = []                                                       # by meter
        for uu in sorted(set(u[s]), key=lambda n: int(n[5:])):
            q = u[s] == uu
            if q.sum() >= 100 and np.std(x[q]) > 0: per.append((uu, int(q.sum()), float(np.polyfit(x[q], y[q], 1)[0])))
        M['per' + tag] = per
        # the watcher's flag beside the ozone
        w = watch.watchers(T, W, L, 300.0, +1); pos = {int(i): n for n, i in enumerate(idx)}
        rows = np.array([pos[int(i)] for i in w[:, 0] if int(i) in pos], int); flg = np.array([f for i, f in w if int(i) in pos], float)
        if len(rows):
            q = ~np.isnan(o_tow[rows]) & (lv[rows] == L); rows, flg = rows[q], flg[q]
        M['nw_' + tag] = int(len(rows)); M['nw_cloud_' + tag] = int(flg.sum()) if len(rows) else 0
        if len(rows) >= 200 and 20 <= flg.sum() <= len(rows) - 20:
            bw, dw = fit([o_tow[rows] / 100.0, flg], a[rows], blocks[rows]); M['bw_' + tag] = (float(bw[0]), float(bw[1])); M['ivw_' + tag] = (iv(dw, 0), iv(dw, 1))
            b0, d0 = fit([o_tow[rows] / 100.0], a[rows], blocks[rows]); M['bw0_' + tag] = float(b0[0]); M['ivw0_' + tag] = iv(d0)
            o = o_tow[rows]; c1, c2 = np.percentile(o, [100 / 3, 200 / 3])
            M['cloud_by_third_' + tag] = tuple(float(flg[m].mean()) for m in (o <= c1, (o > c1) & (o <= c2), o > c2))
    return M
def edge(lo, hi):
    """' (at the edge)' if an interval clears nought by less than a fifth of its half-width"""
    hw = (hi - lo) / 2.0; gap = -hi if hi < 0 else (lo if lo > 0 else None)
    return ' (at the edge)' if gap is not None and gap < 0.2 * hw else ''
def show(M, lines=True):
    P = print; s = M['sample']; f2 = lambda t: f'{t[0]:+.4f} to {t[1]:+.4f}'
    P(f"sample '{s}': {M['units_all']} units with a clear passage that has an anomaly ({M['rows']} such passages at the two levels)")
    for tag, nm in (('12', 'level 12'), ('14', 'level 14')):
        if 'b' + tag not in M: P(f"  {nm}: too few passages with an ozone value toward the Sun ({M.get('n' + tag, 0)}; without one: {M.get('no_ozone' + tag, 0)})"); continue
        P(f"  {nm}: {M['n' + tag]} passages of {M['units' + tag]} units on {M['days' + tag]} days (no ozone value toward the Sun: {M['no_ozone' + tag]}; counted as {CLIP} degree, being further off: {M['clipped' + tag]}); scatter of the anomaly {M['sd_a_' + tag]:.3f} degree, of the ozone anomaly toward the Sun {M['sd_o3_' + tag]:.1f} DU; r = {M['r' + tag]:+.3f}")
        P(f"    slope against ozone TOWARD the Sun: {M['b' + tag]:+.4f} degree per 100 DU (interval {f2(M['iv' + tag])}){edge(*M['iv' + tag])}")
        for q in ('dusk', 'dawn'):
            if f'b{tag}_{q}' in M: P(f"      {q}s alone: {M[f'b{tag}_{q}']:+.4f} ({f2(M[f'iv{tag}_{q}'])}; {M[f'n{tag}_{q}']} passages)")
        if 'b2_' + tag in M:
            P(f"    TOWARD and AWAY fitted together ({M['n2_' + tag]} passages; the two ozone anomalies go together with r = {M['r_ta_' + tag]:+.2f}): toward {M['b2_' + tag][0]:+.4f}, away {M['b2_' + tag][1]:+.4f}; toward less away, interval {f2(M['iv2diff_' + tag])}; AWAY alone {M['b_away_' + tag]:+.4f} ({f2(M['iv_away_' + tag])})")
        if 'b3_' + tag in M:
            P(f"    TOWARD and OVER fitted together ({M['n3_' + tag]} passages; r = {M['r_to_' + tag]:+.2f}): toward {M['b3_' + tag][0]:+.4f} ({f2(M['iv3_' + tag][0])}), over {M['b3_' + tag][1]:+.4f} ({f2(M['iv3_' + tag][1])}); OVER alone {M['b_over_' + tag]:+.4f} ({f2(M['iv_over_' + tag])})")
        if 'b_later_' + tag in M: P(f"    the same {M['n_later_' + tag]} passages against the ozone toward the Sun of the day: {M['b_same_' + tag]:+.4f}; of TEN DAYS LATER: {M['b_later_' + tag]:+.4f} ({f2(M['iv_later_' + tag])})")
        if 'b_clearest_' + tag in M: P(f"    (a description) passages with the sky 20 degrees colder than the enclosure or more: {M['b_clearest_' + tag]:+.4f} ({f2(M['iv_clearest_' + tag])}; {M['n_clearest_' + tag]} passages)")
        if 'b_temp_' + tag in M: P(f"    (a description) with the enclosure temperature's anomaly fitted beside: ozone {M['b_temp_' + tag][0]:+.4f} ({f2(M['iv_temp_' + tag][0])}); temperature {M['b_temp_' + tag][1]:+.4f} degree per 10 K ({f2(M['iv_temp_' + tag][1])})")
        per = M['per' + tag]
        if per: P(f"    by meter (100 passages or more): {len(per)} meters; negative in {sum(1 for x in per if x[2] < 0)}; the middle slope {np.median([x[2] for x in per]):+.4f}")
        if 'bw_' + tag in M:
            P(f"    passages with a WATCHER: {M['nw_' + tag]}, of which cloud at the watcher {M['nw_cloud_' + tag]}; with the flag fitted beside: ozone {M['bw_' + tag][0]:+.4f} ({f2(M['ivw_' + tag][0])}), flag {M['bw_' + tag][1]:+.4f} degree ({f2(M['ivw_' + tag][1])}); ozone alone on the same passages {M['bw0_' + tag]:+.4f} ({f2(M['ivw0_' + tag])}); share of cloud flags in the lowest, middle and highest third of the ozone anomaly: " + ', '.join(f'{x:.2f}' for x in M['cloud_by_third_' + tag]))
        else: P(f"    passages with a WATCHER: {M.get('nw_' + tag, 0)} (cloud at the watcher: {M.get('nw_cloud_' + tag, 0)}): too few to fit")
    if not lines: return
    held = lambda c: 'held' if c else 'failed'
    if s == 'new':
        P('THE LINES (the new units)')
        if 'b12' not in M: P('Z1 to Z6 and Z9: void (fewer than 200 passages)'); return
        b, (lo, hi) = M['b12'], M['iv12']; z1 = b < 0 and hi < 0
        P(f"Z1. the slope at level 12 is negative and its interval lies wholly below nought: {b:+.4f} ({lo:+.4f} to {hi:+.4f}): {held(z1)}{edge(lo, hi) if z1 else ''}")
        P(f"Z2. the slope lies between -0.04 and -0.25 degree per 100 DU (the model gives -0.116): {b:+.4f}: {held(-0.25 <= b <= -0.04)}")
        if not z1: P('Z3, Z4, Z5, Z6, Z9: void (Z1 did not hold)'); return
        if 'b12_dusk' in M and 'b12_dawn' in M: P(f"Z3. dusks alone and dawns alone both give a negative slope: {M['b12_dusk']:+.4f}, {M['b12_dawn']:+.4f}: {held(M['b12_dusk'] < 0 and M['b12_dawn'] < 0)}")
        else: P('Z3. void (fewer than 100 dusks or dawns)')
        if 'b2_12' in M: P(f"Z4. with TOWARD and AWAY fitted together, the interval of TOWARD's slope less AWAY's lies wholly below nought: {f2(M['iv2diff_12'])} (toward {M['b2_12'][0]:+.4f}, away {M['b2_12'][1]:+.4f}): {held(M['iv2diff_12'][1] < 0)}")
        else: P('Z4. void (fewer than 200 passages with both)')
        if 'b_later_12' in M: P(f"Z5. on the same passages, the slope against the ozone of ten days later is less than half as large as against the day's: {M['b_later_12']:+.4f} against {M['b_same_12']:+.4f}: {held(abs(M['b_later_12']) < 0.5 * abs(M['b_same_12']))}")
        else: P('Z5. void (fewer than 200 passages)')
        if 'b14' in M: P(f"Z6. at level 14 the slope is more negative than at level 12: {M['b14']:+.4f} against {b:+.4f}: {held(M['b14'] < b)}")
        else: P('Z6. void (fewer than 200 passages at level 14)')
        if 'bw_12' in M and M['nw_12'] >= 1000 and min(M['nw_cloud_12'], M['nw_12'] - M['nw_cloud_12']) >= 200:
            bw, (wlo, whi) = M['bw_12'][0], M['ivw_12'][0]; P(f"Z9. passages with a watcher, the watcher's flag fitted beside: the ozone's slope is negative and its interval lies wholly below nought: {bw:+.4f} ({wlo:+.4f} to {whi:+.4f}): {held(bw < 0 and whi < 0)}{edge(wlo, whi) if bw < 0 and whi < 0 else ''}")
        else: P(f"Z9. void (passages with a watcher: {M.get('nw_12', 0)}; cloud at the watcher: {M.get('nw_cloud_12', 0)}; 1,000 and 200 of either flag are needed)")
    if s == 'inhand':
        P('THE LINES (the units in hand, before 1 December 2025)')
        if 'b12' not in M: P('Z7 and Z8: void (fewer than 200 passages)'); return
        b, (lo, hi) = M['b12'], M['iv12']; z7 = b < 0 and hi < 0
        P(f"Z7. the slope at level 12 is negative and its interval lies wholly below nought: {b:+.4f} ({lo:+.4f} to {hi:+.4f}): {held(z7)}{edge(lo, hi) if z7 else ''}")
        P(f"Z8. the slope lies between -0.04 and -0.25 degree per 100 DU: {b:+.4f}: {held(-0.25 <= b <= -0.04)}")
if __name__ == '__main__':
    sample, st = sys.argv[1], sys.argv[2]; plant = float(sys.argv[sys.argv.index('--plant') + 1]) if '--plant' in sys.argv else 0.0
    if st.startswith('made:'):
        T = watch.table('new' if sample == 'new' else 'inhand'); store = MadeUp(int(st[5:]), int(T['t'].min() // 86400) - 40, int(T['t'].max() // 86400) + 40)
        print(f'MADE-UP OZONE (seed {st[5:]})' + (f', with {plant:+.3f} degree per 100 DU put in' if plant else ''))
    else:
        store = ozone.Store(st); print(f'ozone: {len(store.days)} daily grids from {st}')
    show(measures(sample, store, plant))
    if sample == 'new' and os.path.exists(B + 'meta/earlier_units.txt'):
        E = set(open(B + 'meta/earlier_units.txt').read().split()); M2 = measures('new', store, plant, without=E)
        if 'b12' in M2: print(f"(a description) the new units without the {len(E)} that have files from the earlier twilight work on this machine: slope at level 12 {M2['b12']:+.4f} ({M2['iv12'][0]:+.4f} to {M2['iv12'][1]:+.4f}; {M2['n12']} passages of {M2['units12']} units)")
