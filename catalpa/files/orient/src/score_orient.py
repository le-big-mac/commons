# Which way do Europe's churches face?  The scoring of the sheet expectations-orient.md.
#   score_orient.py sealed     reads ~/orient/out/axes/COUNTRY.tsv (made by axis.py from each country's outlines) and prints every line of the sheet as HELD, FAILED or NOT FED
#   (dry.py calls score() on made-up countries)
import sys, os, math, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ostat
COUNTRIES = ['austria', 'belgium', 'croatia', 'czech-republic', 'denmark', 'finland', 'france', 'germany', 'great-britain', 'hungary', 'ireland-and-northern-ireland', 'italy', 'netherlands', 'norway', 'poland',
             'portugal', 'slovakia', 'slovenia', 'spain', 'sweden', 'switzerland']          # the order in which a church that lies in two files is given to the first
BIG, CELL, SAINTN = 2000, 400, 300          # a country is spoken of by name with 2,000 rows or more; a country-by-latitude cell is fitted with 400 or more; a country's saints are tested with 300 or more near east
def read_all(folder):
    rows = []; seen = set(); dup = 0
    for c in COUNTRIES:
        p = os.path.join(folder, c + '.tsv')
        if not os.path.exists(p): print(f'   (no file for {c})'); continue
        for r in ostat.load(p, c):
            if r['id'] in seen: dup += 1; continue
            seen.add(r['id']); rows.append(r)
    print(f'rows read: {len(rows)} usable outlines from {len(set(r["country"] for r in rows))} countries; {dup} met a second time in another country\'s file and left out'); return rows
def wls(x, y, w):
    x, y, w = map(np.asarray, (x, y, w)); xm = (w * x).sum() / w.sum(); ym = (w * y).sum() / w.sum(); b = (w * (x - xm) * (y - ym)).sum() / (w * (x - xm) ** 2).sum(); return float(ym - b * xm), float(b)
def score(rows, nperm=999, ndraw=400, out=sys.stdout):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'
    az = np.array([r['az'] for r in rows]); lat = np.array([r['lat'] for r in rows]); lon = np.array([r['lon'] for r in rows]); ctry = np.array([r['country'] for r in rows])
    by = collections.Counter(ctry.tolist()); big = [c for c in COUNTRIES if by[c] >= BIG]
    P(f'usable outlines: {len(rows)}; by country: ' + ', '.join(f'{c} {by[c]}' for c in COUNTRIES if by[c]))
    # ---------------- A. the patron saint's sunrise
    F = [r for r in rows if r['feast']]; fc = collections.Counter(r['feast'] for r in F)
    P(f'\nA. THE PATRON SAINT\'S SUNRISE.  Rows with one of the sixteen feasts: {len(F)}: ' + ', '.join(f'{k} {v}' for k, v in fc.most_common()))
    t = ostat.saint_test(F, nperm=nperm)
    if t is None:
        for k in ('A1', 'A2', 'A3'): P(f'{k}: NOT FED  (fewer than 50 rows with a feast)')
    else:
        P(f'   all countries: {t["n"]} rows in {t["ncell"]} cells, {t["neast"]} within 60 degrees of east; C {t["C"]:+.4f} (saints dealt again {t["C0"]:+.4f}; p {t["pC"]:.3f}); slope {t["slope"]:+.4f} (s.d. dealt again {t["slope_sd"]:.4f}; p {t["pslope"]:.3f}); summer less winter {t["gap"]:+.2f} degrees (s.d. {t["gap_sd"]:.2f}; p {t["pgap"]:.3f})')
        P(f'A1: {V(abs(t["slope"]) < 0.05)}  (the pooled slope of axis on the saint\'s sunrise direction: {t["slope"]:+.4f}; the line asks for less than 0.05 in size)')
        P(f'A2: {V(abs(t["gap"]) < 2.0)}  (summer feasts less winter feasts: {t["gap"]:+.2f} degrees; the line asks for less than 2 in size)')
        t2 = ostat.saint_test(F, nperm=nperm, lonband=5.0)
        P(f'   with the saints dealt inside finer cells (a country, 2.5 degrees of latitude, 5 of longitude; {t2["ncell"]} cells): slope {t2["slope"]:+.4f} (s.d. dealt again {t2["slope_sd"]:.4f}; p {t2["pslope"]:.3f}); summer less winter {t2["gap"]:+.2f} (s.d. {t2["gap_sd"]:.2f}; p {t2["pgap"]:.3f})')
        P(f'A3: {V(t2["pslope"] <= 0.01)}  (p of the slope with the finer cells, two-sided: {t2["pslope"]:.3f}; with the wider cells {t["pslope"]:.3f}; the line asks for 0.01 or less with the finer)')
    per = {}
    for c in COUNTRIES:
        Fc = [r for r in F if r['country'] == c]
        if sum(abs(r['az'] - 90) <= 60 for r in Fc) >= SAINTN:
            per[c] = ostat.saint_test(Fc, nperm=nperm); tc = per[c]; P(f'   {c:28s} {tc["neast"]:6d} near east; slope {tc["slope"]:+.4f} (s.d. {tc["slope_sd"]:.4f}; p {tc["pslope"]:.3f}); summer less winter {tc["gap"]:+.2f} (s.d. {tc["gap_sd"]:.2f})')
    for k, c in (('A4', 'spain'), ('A5', 'italy')):
        P(f'{k}: {V(abs(per[c]["slope"]) < 0.05)}  ({c}: slope {per[c]["slope"]:+.4f}, p {per[c]["pslope"]:.3f}; the line asks for less than 0.05 in size)' if c in per else f'{k}: NOT FED  ({c}: fewer than {SAINTN} rows with a feast near east)')
    if per: worst = max(per, key=lambda c: abs(per[c]['slope'])); P(f'A6: {V(abs(per[worst]["slope"]) < 0.10)}  (the largest slope in size of a country with {SAINTN} such rows or more: {worst} {per[worst]["slope"]:+.4f}, with {per[worst]["neast"]} rows near east, s.d. dealt again {per[worst]["slope_sd"]:.4f}, p {per[worst]["pslope"]:.3f}; the line asks that none reach 0.10 in size; {len(per)} countries)')
    else: P('A6: NOT FED  (no country with enough rows)')
    # ---------------- B. where the peak sits
    P('\nB. WHERE THE PEAK SITS.  A normal peak on a flat floor; offset = degrees north of east of the fitted peak\'s centre; ranges by drawing one-degree squares again')
    OFF = lambda h: 90.0 - ostat.mixture_h(h)['mu']; m = ostat.mixture(az); off, lo, hi = ostat.boot(lat, lon, az, OFF, ndraw=ndraw); op, npk = ostat.offset_plain(az)
    P(f'   all countries: peak share {m["w"]:.3f}, offset {90 - m["mu"]:+.2f} ({lo:+.2f} to {hi:+.2f}), s.d. {m["sigma"]:.2f}; with no model: offset {op:+.2f}; within 30 degrees of east {ostat.plain(az)["east"]:.3f}')
    P(f'B1: {V(0.35 <= m["w"] <= 0.65)}  (the peak\'s share of all usable outlines: {m["w"]:.3f}; the line asks for 0.35 to 0.65)')
    P(f'B2: {V(2.0 <= 90 - m["mu"] <= 9.0)}  (the pooled offset, the centre of the fitted peak: {90 - m["mu"]:+.2f} degrees north of east; with no model {op:+.2f}; the line asks for 2 to 9 by the first)')
    cm = {}
    for c in big:
        k = ctry == c; mc = ostat.mixture(az[k]); o, l, h = ostat.boot(lat[k], lon[k], az[k], OFF, ndraw=ndraw); ml = float(np.median(lat[k]))
        cm[c] = dict(mc, off=90 - mc['mu'], lo=l, hi=h, lat=ml, easter=ostat.easter_offset(ml), equinox=ostat.equinox_offset(ml), plain=ostat.offset_plain(az[k])[0])
        P(f'   {c:28s} {mc["n"]:6d} rows, middle latitude {ml:5.1f}: peak share {mc["w"]:.2f}, offset {cm[c]["off"]:+6.2f} ({l:+.2f} to {h:+.2f}), s.d. {mc["sigma"]:5.2f}; no model {cm[c]["plain"]:+6.2f}; sunrise on 21 March 1200 {cm[c]["equinox"]:+.1f}, Easter mean {cm[c]["easter"]:+.1f}')
    if cm:
        south = [c for c in cm if cm[c]['off'] <= 0]; P(f'B3: {V(not south)}  (countries with {BIG} rows or more whose peak lies at or south of east: {", ".join(south) if south else "none"}; of {len(cm)})')
        P(f'B4: {V(cm["denmark"]["off"] < 0)}  (Denmark\'s offset: {cm["denmark"]["off"]:+.2f}; the line asks for south of east)' if 'denmark' in cm else f'B4: NOT FED  (Denmark has fewer than {BIG} rows)')
        near = [c for c in cm if cm[c]['off'] >= cm[c]['easter'] - 3.0]; P(f'B5: {V(not near)}  (countries whose offset comes within 3 degrees of the Easter-sunrise mean or beyond it: {", ".join(near) if near else "none"}; of {len(cm)})')
    else:
        for k in ('B3', 'B4', 'B5'): P(f'{k}: NOT FED  (no country with {BIG} rows)')
    band = np.floor(lat / 2.5).astype(int); cc = collections.Counter(zip(ctry.tolist(), band.tolist())); cells = []
    for key in sorted(k for k, v in cc.items() if v >= CELL):
        k = (ctry == key[0]) & (band == key[1]); mc = ostat.mixture(az[k]); opl = ostat.offset_plain(az[k])[0]; ex, nwin = ostat.north_excess(az[k])
        if mc['w'] > 0.05 and not math.isnan(opl) and not math.isnan(ex):
            cells.append(dict(country=key[0], lat=float(lat[k].mean()), x=1.0 / math.cos(math.radians(float(lat[k].mean()))), off=90 - mc['mu'], offp=opl, ex=ex, nwin=nwin, wt=mc['n'] * mc['w'] / max(mc['sigma'], 5.0) ** 2, n=mc['n'], w=mc['w'], sigma=mc['sigma']))
    if len(cells) >= 8 and len(set(c['country'] for c in cells)) >= 5:
        names = sorted(set(c['country'] for c in cells)); DEC = np.arange(-5.0, 20.001, 0.05)
        P(f'   {len(cells)} cells of {len(names)} countries (a country and 2.5 degrees of latitude, {CELL} rows or more; latitudes {min(c["lat"] for c in cells):.1f} to {max(c["lat"] for c in cells):.1f}).  Everything is reckoned twice: with the centre of the fitted peak, and with the offset that needs no model.')
        P('      (if the builders aimed at sunrise on one day of the year, offset = about the Sun\'s declination on that day / cos(latitude), plus up to a degree and a half for the upper limb and refraction; if they aimed at east, the slope is 0)')
        def slope(cs, key): return wls([c['x'] for c in cs], [c[key] for c in cs], [c['wt'] for c in cs])
        def two(cs, key):
            x = np.array([c['lat'] for c in cs]); y = np.array([c[key] for c in cs]); w = np.array([c['wt'] for c in cs]); c0 = (w * y).sum() / w.sum(); sse_e = (w * (y - c0) ** 2).sum()
            pred = 90.0 - ostat.rise(x[None, :].repeat(len(DEC), 0), DEC[:, None].repeat(len(x), 1)); sse = (w[None, :] * (y[None, :] - pred) ** 2).sum(1); kk = int(sse.argmin()); return float(c0), float(sse_e), float(DEC[kk]), float(sse[kk])
        res = {}
        for key, label in (('off', 'the centre of the fitted peak'), ('offp', 'the offset with no model')):
            a0, b0 = slope(cells, key); rng = np.random.default_rng(20261205); bs = []; c0, sse_e, dbest, sse_s = two(cells, key); better = n2 = 0
            for _ in range(2000):
                pick = rng.integers(0, len(names), len(names)); cs = [c for i in pick for c in cells if c['country'] == names[i]]
                if len(set(c['x'] for c in cs)) >= 3:
                    bs.append(slope(cs, key)[1]); r2 = two(cs, key); better += r2[3] < r2[1]; n2 += 1
            lo, hi = np.percentile(bs, [2.5, 97.5]); res[key] = dict(b=b0, lo=lo, hi=hi, sse_e=sse_e, sse_s=sse_s, better=better, n2=n2)
            P(f'   by {label}: offset = {a0:+.2f} {b0:+.2f} / cos(latitude); the slope\'s range with whole countries drawn again: {lo:+.2f} to {hi:+.2f}')
            P(f'      two laws with one number each: one offset everywhere ({c0:+.2f} degrees): weighted sum of squares {sse_e:.0f}; sunrise with the Sun at one declination ({dbest:+.2f} degrees): {sse_s:.0f}; the sunrise law fits better in {better} of {n2} drawings of whole countries')
        R1, R2 = res['off'], res['offp']
        P(f'B6: {V(R1["b"] > 0 and R2["b"] > 0)}  (the slope: {R1["b"]:+.2f} by the fitted centre, {R2["b"]:+.2f} with no model; the line asks for more than 0 both ways)')
        P(f'B7: {V(R1["lo"] > 0 and R2["lo"] > 0)}  (the low end of its range: {R1["lo"]:+.2f} and {R2["lo"]:+.2f}; the line asks for more than 0 both ways)')
        P(f'B11: {V(R1["sse_s"] < R1["sse_e"] and R2["sse_s"] < R2["sse_e"])}  (the sunrise law against one offset: {R1["sse_s"]:.0f} against {R1["sse_e"]:.0f} by the fitted centre, {R2["sse_s"]:.0f} against {R2["sse_e"]:.0f} with no model; the line asks that the sunrise law fit better both ways)')
        P(f'B12: {V(R1["better"] >= 0.9 * R1["n2"] and R2["better"] >= 0.9 * R2["n2"])}  (and does so in {R1["better"]} of {R1["n2"]} and {R2["better"]} of {R2["n2"]} drawings of whole countries; the line asks for nine in ten both ways)')
        # the peak's shape against latitude
        sl = lambda cs: wls([c['x'] for c in cs], [c['ex'] for c in cs], [c['nwin'] for c in cs])[1]; e0 = sl(cells); rng = np.random.default_rng(20261207); es = []
        for _ in range(2000):
            pick = rng.integers(0, len(names), len(names)); cs = [c for i in pick for c in cells if c['country'] == names[i]]
            if len(set(c['x'] for c in cs)) >= 3: es.append(sl(cs))
        elo, ehi = np.percentile(es, [2.5, 97.5]); emean = float(np.average([c['ex'] for c in cells], weights=[c['nwin'] for c in cells]))
        P(f'   the peak\'s shape: of the axes between 45 and 135 degrees, the share north of east less what a normal peak on a flat floor would give: {emean:+.4f} on average over the cells; its slope on 1/cos(latitude): {e0:+.4f} ({elo:+.4f} to {ehi:+.4f} with whole countries drawn again)')
        P(f'B13: {V(elo <= 0.0 <= ehi)}  (that slope\'s range: {elo:+.4f} to {ehi:+.4f}; the line asks that it hold nought: no change of the peak\'s shape with latitude)')
        for c in cells: P(f'      cell {c["country"]:28s} latitude {c["lat"]:5.1f}: {c["n"]:6d} rows, peak share {c["w"]:.2f}, offset {c["off"]:+6.2f}, with no model {c["offp"]:+6.2f}, s.d. {c["sigma"]:5.2f}, shape {c["ex"]:+.3f}')
    else:
        P(f'B6: NOT FED  ({len(cells)} cells)'); P('B7: NOT FED'); P('B11: NOT FED'); P('B12: NOT FED'); P('B13: NOT FED')
    n_, s_ = lat >= 55.0, lat < 45.0
    if n_.sum() >= 1000 and s_.sum() >= 1000:
        mn, ms = ostat.mixture(az[n_]), ostat.mixture(az[s_]); P(f'B8: {V(mn["sigma"] > ms["sigma"])}  (the peak\'s s.d. north of 55 degrees: {mn["sigma"]:.2f} ({mn["n"]} rows, offset {90 - mn["mu"]:+.2f}); south of 45: {ms["sigma"]:.2f} ({ms["n"]} rows, offset {90 - ms["mu"]:+.2f}); the line asks that the north\'s be the larger)')
    else: P('B8: NOT FED')
    k = (ctry == 'germany') & (lat >= 53.1) & (lat < 54.7) & (lon >= 10.6) & (lon < 14.45)
    if k.sum() >= 300:
        mv = ostat.mixture(az[k]); P(f'   Germany\'s rows between 53.1 and 54.7 north, 10.6 and 14.45 east (Mecklenburg-Vorpommern, roughly): {mv["n"]} rows, peak share {mv["w"]:.2f}, offset {90 - mv["mu"]:+.2f}, s.d. {mv["sigma"]:.2f}; no model {ostat.offset_plain(az[k])[0]:+.2f}')
        P(f'B9: {V(3.0 <= 90 - mv["mu"] <= 7.0)}  (its offset: {90 - mv["mu"]:+.2f}; the line asks for 3 to 7, about the 5 that Krack measured on 330 village churches there)'); P(f'B10: {V(7.0 <= mv["sigma"] <= 13.0)}  (its s.d.: {mv["sigma"]:.2f}; the line asks for 7 to 13)')
    else: P('B9: NOT FED'); P('B10: NOT FED')
    # ---------------- C. west and east in England
    gb = (ctry == 'great-britain') & (lat < 55.5); w_, e_ = gb & (lon < -2.5), gb & (lon > -0.5)
    P('\nC. WEST AND EAST IN ENGLAND AND WALES (Great Britain south of 55.5 north; west of 2.5 west against east of 0.5 west)')
    if w_.sum() >= 500 and e_.sum() >= 500:
        mw, me = ostat.mixture(az[w_]), ostat.mixture(az[e_]); d = (90 - mw['mu']) - (90 - me['mu']); pw, pe = ostat.offset_plain(az[w_])[0], ostat.offset_plain(az[e_])[0]
        P(f'C1: {V(abs(d) >= 4.0)}  (offset in the west {90 - mw["mu"]:+.2f} ({mw["n"]} rows, s.d. {mw["sigma"]:.1f}), in the east {90 - me["mu"]:+.2f} ({me["n"]} rows, s.d. {me["sigma"]:.1f}); west less east {d:+.2f}; with no model {pw:+.2f} and {pe:+.2f}, {pw - pe:+.2f}; the line asks for 4 degrees or more either way by the first)')
    else: P('C1: NOT FED')
    # ---------------- D. do neighbours agree
    P('\nD. ONE-DEGREE SQUARES (150 rows or more): the offset with no model in each, and its scatter from square to square against what the count of rows alone would give')
    sqk = (np.floor(lat) * 1000 + np.floor(lon)).astype(int); order = np.argsort(sqk, kind='stable'); st = np.r_[0, np.flatnonzero(np.diff(sqk[order])) + 1, len(order)]
    offs = []; ses = []; moffs = []; mses = []; rng = np.random.default_rng(20261205)
    for i, j in zip(st[:-1], st[1:]):
        if j - i < 150: continue
        h_ = ostat.hist(az[order[i:j]]); n_ = int(h_.sum()); o = ostat.offset_plain_h(h_); mq = ostat.mixture_h(h_)
        if math.isnan(o) or not (mq['w'] > 0.05): continue
        d = []; dm = []
        for _ in range(100):          # the square's rows drawn again (as counts in its one-degree bins)
            hb = rng.multinomial(n_, h_ / n_).astype(float); x = ostat.offset_plain_h(hb); y = ostat.mixture_h(hb)
            if not math.isnan(x): d.append(x)
            if y['w'] > 0.05: dm.append(90 - y['mu'])
        if len(d) >= 50 and len(dm) >= 50: offs.append(o); ses.append(float(np.std(d))); moffs.append(90 - mq['mu']); mses.append(float(np.std(dm)))
    if len(offs) >= 20:
        ratio = float(np.var(offs) / np.mean(np.square(ses))); mratio = float(np.var(moffs) / np.mean(np.square(mses)))
        P(f'   {len(offs)} squares.  With no model: the offsets\' s.d. from square to square {np.std(offs):.2f} degrees, a square\'s own uncertainty {np.sqrt(np.mean(np.square(ses))):.2f}, ratio of variances {ratio:.2f}.  By the fitted centre: {np.std(moffs):.2f}, {np.sqrt(np.mean(np.square(mses))):.2f}, ratio {mratio:.2f}.')
        P(f'D1: {V(ratio >= 2.0 and mratio >= 2.0)}  (the ratio of variances: {ratio:.2f} with no model, {mratio:.2f} by the fitted centre; the line asks for 2 or more both ways)')
    else: P(f'D1: NOT FED  ({len(offs)} squares)')
if __name__ == '__main__':
    if sys.argv[1:] == ['sealed']: score(read_all(os.path.expanduser('~/orient/out/axes')))
    else: print(__doc__ or 'usage: score_orient.py sealed')
