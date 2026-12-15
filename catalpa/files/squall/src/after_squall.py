# after_squall.py: LOOKS MADE AFTER THE RESULT WAS SEEN, for the gust reports about the barometer's turn. They decide nothing: the locked sheet's lines and checks were scored
# by squall.py real, and every figure here was asked for only after those were read. The locked program is loaded BY PATH and none of it is changed.
#   after_squall.py  -> out/after.out, out/after.json
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread, before numpy is imported
import sys, json, importlib.util
import numpy as np
H = os.path.expanduser; B = H('~/squall/')
_s = importlib.util.spec_from_file_location('squall_prog', B + 'src/squall.py'); SQ = importlib.util.module_from_spec(_s); sys.modules['squall_prog'] = SQ; _s.loader.exec_module(SQ)
BL = SQ.BL; E = SQ.E; NAME = SQ.NAME; NY = SQ.NY; NDAYS = SQ.NDAYS; YEAR_OF = SQ.YEAR_OF; fmd = SQ.fmd; cl = SQ.cl; sdiff = SQ.sdiff; NS = SQ.NS; NSEC = SQ.NSEC

def main(out):
    out('LOOKS MADE AFTER THE RESULT WAS SEEN (14 December 2026). They decide nothing; the lines and checks were scored by squall.py real on the sheet locked at ' + open(B + 'SEALED-AT').read().strip() + '.')
    data = SQ.load_all(out); C, used, kept = E.select(data); bots = BL.find_bottoms(data, kept); Rg = SQ.raw_gusts(data, kept); KEY = SQ.keys_of(Rg, kept); Wm = BL.weights_months(); Wy = BL.weights_years()
    R = BL.events_from(bots, used, kept); S = SQ.Study(R, Rg, kept, KEY, Wm, Wy); P = S.P; J = {}; real = json.load(open(B + 'out/real.json')); F = S.figures()
    for k in SQ.FIGS: assert abs(F[k]['v'] - real['figures'][k]['v']) < 1e-12 and all(abs(a - b) < 1e-12 for a, b in zip(F[k]['range'], real['figures'][k]['range'])), k
    out(f"   (the rows and the six figures of the locked run come back the same here: D_low {fmd(F['D_low'])})")
    ev = P['ev']; a_, b_ = S.sides('D', 'low'); ea_, eb_ = S.sides('E', 'low'); ryear = R['year'][ev]
    def D(only=None, key=None): o = sdiff(S.key if key is None else key, S.g, a_ if only is None else a_ & only, b_ if only is None else b_ & only, S.cell, Wm, Wy); return o
    def Ef(only=None, key=None): return sdiff(S.key if key is None else key, S.g, ea_ if only is None else ea_ & only, eb_ if only is None else eb_ & only, S.cell, Wm, Wy)
    # per-row extras, aligned with the rows
    wet = np.zeros(len(ev)); auto = np.zeros(len(ev)); trend = np.zeros(len(ev), dtype=np.int64); spd = np.zeros(len(ev)); dg = np.zeros(len(ev)); tt = np.zeros(len(ev), dtype=np.int64)
    for si, st in enumerate(kept):
        d = data[st]; ok = (d['spd'] >= 0) & (d['t'] >= 0) & (d['t'] < NDAYS * 1440); t = d['t'][ok]; sp = d['spd'][ok].astype(float); assert np.array_equal(t, Rg[st][0])
        dsp = np.concatenate([[0.0], np.diff(sp)]); near = np.concatenate([[False], np.diff(t) <= 60]); tr = np.where(~near, 1, np.where(dsp <= -2, 0, np.where(dsp >= 2, 2, 1)))
        m = P['st'] == si; r = P['ri'][m]; wet[m] = (d['wet'][ok] == 1)[r]; auto[m] = (d['auto'][ok] == 1)[r]; trend[m] = tr[r]; spd[m] = sp[r]; dg[m] = d['deg'][ok][r]; tt[m] = t[r]

    out('\n(1) THE YEARS. D_low with each year of the record left out in turn; with the year in the stratum; and made within events (each event\'s rows AFTER against its own rows BEFORE, at equal direction and speed class)')
    lo = {y: D(only=ryear != y) for y in range(NY)}; vals = [lo[y]['v'] for y in range(NY)]; J['years_left_out'] = {str(2000 + y): cl(lo[y]) for y in range(NY)}
    out(f"   each year left out: from {min(vals):+.2f} (without {2000 + int(np.argmin(vals))}) to {max(vals):+.2f} (without {2000 + int(np.argmax(vals))}); clear below nought in {sum(SQ.downd(lo[y]) for y in range(NY))} of {NY}; without 2000: {fmd(lo[0])}")
    dy = D(key=S.key * NY + ryear); J['year_in_stratum'] = cl(dy); out(f"   with the year in the stratum: {fmd(dy)}; rows in strata with weight: {100 * dy['wa']:.0f} in 100 of those AFTER, {100 * dy['wb']:.0f} of those BEFORE")
    de = D(key=S.key * (len(R['s']) + 1) + ev); J['within_events'] = cl(de); out(f"   within events: {fmd(de)}; rows in strata with weight: {100 * de['wa']:.0f} in 100 of those AFTER, {100 * de['wb']:.0f} of those BEFORE")
    ey = Ef(key=S.key * NY + ryear); J['E_year_in_stratum'] = cl(ey); out(f"   E_low with the year in the stratum: {fmd(ey)}")

    out('\n(2) WHAT ELSE DIFFERS BETWEEN THE SIDES. Rain or anything else falling at the report; the report marked AUTO; the mean speed rising or falling (against the report before, 2 knots or more, within the hour)')
    ab = a_ | b_; J['other'] = {}
    for lab, x in (('something falling at the report', wet == 1), ('marked AUTO', auto == 1), ('the mean speed rising', trend == 2), ('the mean speed falling', trend == 0)):
        sh = (100 * x[a_].mean(), 100 * x[b_].mean()); g_ = sdiff(S.key, S.g, ab & x, ab & ~x, S.cell, Wm, Wy); J['other'][lab] = dict(after=sh[0], before=sh[1], gust=cl(g_))
        out(f"   {lab}: {sh[0]:.1f} in 100 of the rows AFTER, {sh[1]:.1f} of the rows BEFORE; gust reports in such rows less the other rows of the two windows, at equal stratum: {fmd(g_)}")
    for lab, extra, mult in (('rain in the stratum (falling or not)', wet.astype(np.int64), 2), ('AUTO in the stratum', auto.astype(np.int64), 2), ('the trend of the speed in the stratum (falling, steady, rising)', trend, 3), ('rain, AUTO and trend all in the stratum', (wet.astype(np.int64) * 2 + auto.astype(np.int64)) * 3 + trend, 12)):
        d = D(key=S.key * mult + extra); e = Ef(key=S.key * mult + extra); J['other'][lab] = dict(D=cl(d), E=cl(e)); out(f"   D_low with {lab}: {fmd(d)} | E_low: {fmd(e)}")
    hb = (tt % 1440) // 180; d = D(key=S.key * 8 + hb); J['other']['hour'] = cl(d); out(f"   D_low with the 3-hour block of the day in the stratum: {fmd(d)}")

    out('\n(3) THE HOUR OF THE MOST GUST REPORTS, airfield by airfield (very low and low; the plain share of gust reports hour by hour from 12 hours before the lowest reading to 12 after), and the share in the two hours up to the lowest reading, the two after it, and hours 3 to 6 after it')
    pc = S.pc; J['peak'] = {}
    for si, st in enumerate(kept):
        m_ = np.flatnonzero((R['s'] == si) & (pc <= 1) & P['ok'])
        if len(m_) < 300: out(f"   {NAME[st]}: under the floor ({len(m_)} events)"); continue
        t, sp_, dg_, g_ = Rg[st]; cg = np.concatenate([[0.0], np.cumsum(g_)]); sh = []
        for k in range(24): i_ = np.searchsorted(t, R['tb'][m_] + 60 * (k - 12), 'right'); j_ = np.searchsorted(t, R['tb'][m_] + 60 * (k - 11), 'right'); sh.append(100 * (cg[j_] - cg[i_]).sum() / max((j_ - i_).sum(), 1))
        def part(a, b): i_ = np.searchsorted(t, R['tb'][m_] + a, 'right'); j_ = np.searchsorted(t, R['tb'][m_] + b, 'right'); return 100 * (cg[j_] - cg[i_]).sum() / max((j_ - i_).sum(), 1)
        k = int(np.argmax(sh)); hr = (k - 12) if k < 12 else (k - 11); J['peak'][NAME[st]] = dict(hour=hr, curve=sh, up=part(-120, 0), first=part(0, 120), later=part(120, 360)); out(f"   {NAME[st]}: highest in hour {hr:+d} ({sh[k]:.1f} in 100); two hours up to the lowest reading {part(-120, 0):.1f}, two hours after {part(0, 120):.1f}, hours 3 to 6 after {part(120, 360):.1f}")

    out('\n(4) FITZROY\'S OWN WINDS. No like before the turn can be had for them, so the rows are set against ALL WEATHER: gust flag less the share of gust reports among the reports of the same stratum that stand in NO window of any event (thin strata as in the plan); means over the rows of 12 knots or more of the very low and low events, by window and by band of direction')
    U = {}
    for si, st in enumerate(kept):
        t, sp_, dg_, g_ = Rg[st]; inwin = np.zeros(len(t), dtype=bool); inwin[np.unique(P['ri'][P['st'] == si])] = True; u = used[st][YEAR_OF[np.clip(t // 1440, 0, NDAYS - 1)]] & ~inwin; k = KEY[st][0] - si * 2 * NSEC * NS; k2 = k % (NSEC * NS); k3 = k % NS
        def tab(kk, size): n = np.bincount(kk[u], minlength=size); return np.bincount(kk[u], weights=g_[u], minlength=size) / np.maximum(n, 1), n
        p1, n1 = tab(k, 2 * NSEC * NS); p2, n2 = tab(k2, NSEC * NS); p3, n3 = tab(k3, NS); U[st] = np.where(n1[k] >= 20, p1[k], np.where(n2[k2] >= 20, p2[k2], p3[k3]))
    an = np.zeros(len(ev))
    for si, st in enumerate(kept): m = P['st'] == si; an[m] = (Rg[st][3] - U[st])[P['ri'][m]]
    def ratio(mask):
        Ssum = np.bincount(S.cell[mask], weights=100 * an[mask], minlength=312); N = np.bincount(S.cell[mask], minlength=312).astype(float)
        with np.errstate(divide='ignore', invalid='ignore'): rm = SQ.r95((Wm @ Ssum) / (Wm @ N)); ry = SQ.r95((Wy @ Ssum.reshape(NY, 12).sum(axis=1)) / (Wy @ N.reshape(NY, 12).sum(axis=1)))
        return dict(v=float(Ssum.sum() / N.sum()), range=(min(rm[0], ry[0]), max(rm[1], ry[1])), rows=int(mask.sum()), share=float(100 * S.g[mask].mean()))
    low = (S.rpc <= 1) & S.rok & (spd >= 12); isd = (dg >= 10) & (dg <= 360); J['against_all_weather'] = {}
    bands = (('all directions', np.ones(len(ev), dtype=bool)), ('150 to 200 degrees', isd & (dg >= 150) & (dg <= 200)), ('210 to 250', isd & (dg >= 210) & (dg <= 250)), ('260 to 280', isd & (dg >= 260) & (dg <= 280)), ('290 round to 040', isd & ((dg >= 290) | (dg <= 40))))
    for lab, bm in bands:
        row = {}
        for wn, wi in (('BEFORE', 0), ('AT', 1), ('AFTER', 2)):
            m = low & bm & (S.win == wi); nev_ = int(len(np.unique(ev[m]))); row[wn] = dict(ratio(m), events=nev_) if nev_ >= 300 else None
        J['against_all_weather'][lab] = row
        out(f"   {lab}: " + ' | '.join(f"{wn} " + (f"{row[wn]['v']:+.1f} (range {row[wn]['range'][0]:+.1f} to {row[wn]['range'][1]:+.1f}; {row[wn]['rows']} rows of {row[wn]['events']} turns; gust reports in 100: {row[wn]['share']:.1f})" if row[wn] else 'under the floor of 300 turns: no figure') for wn in ('BEFORE', 'AT', 'AFTER')))
    out('   (A wind from the north-west blows in all weather chiefly behind troughs too, so "all weather" is no neutral yardstick for it: these figures say whether the rows are gustier than such winds commonly are at the airfield, not whether the turn made them so.)')

    out('\n(5) HOW FAR THE WIND SWUNG (my checker\'s look, made again): for each very low or low event the mean direction of its rows AFTER less that of its rows BEFORE (means of the directions as arrows; veering, with the sun, counted positive), and D_low on the events of each class of swing')
    ne = len(R['s']); hasd = (dg >= 10) & (dg <= 360) & S.rok; rad = np.deg2rad(dg); sw = np.full(ne, np.nan); vec = {}
    for wi in (0, 2):
        m = hasd & (S.win == wi); sx = np.bincount(ev[m], weights=np.sin(rad[m]), minlength=ne); cx = np.bincount(ev[m], weights=np.cos(rad[m]), minlength=ne); nn = np.bincount(ev[m], minlength=ne); vec[wi] = np.where(nn > 0, np.rad2deg(np.arctan2(sx, cx)), np.nan)
    sw = (vec[2] - vec[0] + 540) % 360 - 180; lowev = (pc <= 1) & P['ok'] & np.isfinite(sw); J['swing'] = dict(median=float(np.median(sw[lowev])))
    out(f"   very low and low events with a direction on both sides: {int(lowev.sum())}; the middle swing {np.median(sw[lowev]):+.0f} degrees; veered by 50 degrees or more: {int((lowev & (sw >= 50)).sum())}")
    rsw = sw[ev]
    for lab, mk in (('backed, or veered under 20 degrees', rsw < 20), ('veered 20 to under 50', (rsw >= 20) & (rsw < 50)), ('veered 50 to under 90', (rsw >= 50) & (rsw < 90)), ('veered 90 or more', rsw >= 90), ('veered under 50 (all)', rsw < 50), ('veered 50 or more (all)', rsw >= 50)):
        d = D(only=mk); e = Ef(only=mk); nev = int(len(np.unique(ev[a_ & mk]))); J['swing'][lab] = dict(D=cl(d), E=cl(e), events=nev); out(f"   {lab}: events {nev}; D_low {fmd(d)} | E_low {fmd(e)}")
    out('\n(6) D_low on the rows of 12 knots or more, by half-year; and the plain shares of gust reports by half-year')
    half = R['half'][ev]; J['half12'] = {}
    for h, lab in ((1, 'April to September'), (0, 'October to March')):
        d = D(only=(half == h) & (S.sc >= 12)); cm = (S.rpc <= 1) & S.rok & (half == h); sh = [100 * S.g[cm & (S.win == w_)].mean() for w_ in (0, 1, 2)]; J['half12'][lab] = dict(D12=cl(d), before=sh[0], at=sh[1], after=sh[2])
        out(f"   {lab}: rows of 12 knots or more {fmd(d)}; plain share of gust reports in 100 rows: BEFORE {sh[0]:.1f}, AT {sh[1]:.1f}, AFTER {sh[2]:.1f}")
    wetm = wet == 1; dw = D(only=wetm); dd = D(only=~wetm); J['wet_dry'] = dict(wet=cl(dw), dry=cl(dd)); out(f"   D_low on the rows with something falling at the report: {fmd(dw)}; on the rows with nothing falling: {fmd(dd)}")

    out('\n(7) THE HALF-YEARS, PLAINLY (nothing held equal; very low and low). Gust reports in 100 rows before the turn, in the two hours up to the first rise and after it; after less before and after less at, with ranges (the months and years of the turns drawn again); then the curve hour by hour from 12 hours before the lowest reading to 12 after')
    def share_reps(mask):
        Ssum = np.bincount(S.cell[mask], weights=100 * S.g[mask], minlength=312); N = np.bincount(S.cell[mask], minlength=312).astype(float)
        with np.errstate(divide='ignore', invalid='ignore'): return float(Ssum.sum() / N.sum()), (Wm @ Ssum) / (Wm @ N), (Wy @ Ssum.reshape(NY, 12).sum(axis=1)) / (Wy @ N.reshape(NY, 12).sum(axis=1))
    def pdiff(ma, mb):
        va, ra_m, ra_y = share_reps(ma); vb, rb_m, rb_y = share_reps(mb); rm = SQ.r95(ra_m - rb_m); ry = SQ.r95(ra_y - rb_y); return dict(v=va - vb, range=(min(rm[0], ry[0]), max(rm[1], ry[1])), a=va, b=vb)
    lowr = (S.rpc <= 1) & S.rok; J['plain_half'] = {}
    for h, lab in ((None, 'the whole year'), (0, 'October to March'), (1, 'April to September')):
        hm = lowr if h is None else lowr & (half == h); nev = int(len(np.unique(ev[hm]))); ab_ = pdiff(hm & (S.win == 2), hm & (S.win == 0)); at_ = pdiff(hm & (S.win == 2), hm & (S.win == 1)); ta_ = pdiff(hm & (S.win == 1), hm & (S.win == 0)); cv = []
        evs = np.flatnonzero((pc <= 1) & P['ok'] & (np.ones(len(R['s']), dtype=bool) if h is None else R['half'] == h)); num = np.zeros(24); den = np.zeros(24)
        for si, st in enumerate(kept):
            t_, sp_, dg_, g_ = Rg[st]; cg = np.concatenate([[0.0], np.cumsum(g_)]); m_ = evs[R['s'][evs] == si]
            for k in range(24): i_ = np.searchsorted(t_, R['tb'][m_] + 60 * (k - 12), 'right'); j_ = np.searchsorted(t_, R['tb'][m_] + 60 * (k - 11), 'right'); num[k] += (cg[j_] - cg[i_]).sum(); den[k] += (j_ - i_).sum()
        cv = [float(100 * a / b) for a, b in zip(num, den)]; J['plain_half'][lab] = dict(events=nev, before=ab_['b'], at=at_['b'], after=ab_['a'], after_less_before=ab_, after_less_at=at_, at_less_before=ta_, curve=cv)
        out(f"   {lab} ({nev} turns): before {ab_['b']:.1f}, at the rise {at_['b']:.1f}, after {ab_['a']:.1f}; after less before {ab_['v']:+.2f} (range {ab_['range'][0]:+.2f} to {ab_['range'][1]:+.2f}); after less at {at_['v']:+.2f} (range {at_['range'][0]:+.2f} to {at_['range'][1]:+.2f}); at less before {ta_['v']:+.2f} (range {ta_['range'][0]:+.2f} to {ta_['range'][1]:+.2f})")
        out('      hour by hour: ' + ' '.join(f"{x:.1f}" for x in cv))

    out('\n(8) IN THE SAME WIND, THE RISE TO THE TURN: the rows of the two hours up to the first rise less the rows before the turn, like with like (very low and low); and the three like-with-like figures by half-year')
    ta, tb_ = (S.rpc <= 1) & S.rok_at & (S.win == 1), (S.rpc <= 1) & S.rok_at & (S.win == 0); d = sdiff(S.key, S.g, ta, tb_, S.cell, Wm, Wy); J['at_less_before'] = cl(d); out(f"   at the rise less before the turn: {fmd(d)}")
    fa_, fb_ = S.sides('F', 'low'); J['same_wind_half'] = {}
    for h, lab in ((0, 'October to March'), (1, 'April to September')):
        dd_ = D(only=half == h); ee_ = Ef(only=half == h); ff_ = sdiff(S.key, S.g, fa_ & (half == h), fb_ & (half == h), S.cell, Wm, Wy); tt_ = sdiff(S.key, S.g, ta & (half == h), tb_ & (half == h), S.cell, Wm, Wy); J['same_wind_half'][lab] = dict(D=cl(dd_), E=cl(ee_), F=cl(ff_), T=cl(tt_))
        out(f"   {lab}: after less before {fmd(dd_)} | after less at {fmd(ee_)} | from the lowest reading {fmd(ff_)} | at less before {fmd(tt_)}")

    out('\n(9) AIRFIELD BY AIRFIELD, a steadier form of "the gust reports come with the turn" (my checker\'s): the plain share of gust reports in the four hours about the lowest reading (two up to it, two after) less that in the third to sixth hour after it; very low and low')
    J['about_less_later'] = {}; npos = ncl = 0
    def window_rows(si, m_, a, b):
        t_ = Rg[kept[si]][0]; i_ = np.searchsorted(t_, R['tb'][m_] + a, 'right'); j_ = np.searchsorted(t_, R['tb'][m_] + b, 'right'); return i_, j_
    for si, st in enumerate(kept):
        m_ = np.flatnonzero((R['s'] == si) & (pc <= 1) & P['ok'])
        if len(m_) < 300: out(f"   {NAME[st]}: under the floor ({len(m_)} turns)"); continue
        cg = np.concatenate([[0.0], np.cumsum(Rg[st][3])]); cells = R['cell'][m_]; S1 = np.zeros(312); N1 = np.zeros(312); S2 = np.zeros(312); N2 = np.zeros(312)
        i_, j_ = window_rows(si, m_, -120, 120); np.add.at(S1, cells, 100 * (cg[j_] - cg[i_])); np.add.at(N1, cells, (j_ - i_).astype(float)); i_, j_ = window_rows(si, m_, 120, 360); np.add.at(S2, cells, 100 * (cg[j_] - cg[i_])); np.add.at(N2, cells, (j_ - i_).astype(float))
        with np.errstate(divide='ignore', invalid='ignore'): rm = SQ.r95((Wm @ S1) / (Wm @ N1) - (Wm @ S2) / (Wm @ N2)); ry = SQ.r95((Wy @ S1.reshape(NY, 12).sum(axis=1)) / (Wy @ N1.reshape(NY, 12).sum(axis=1)) - (Wy @ S2.reshape(NY, 12).sum(axis=1)) / (Wy @ N2.reshape(NY, 12).sum(axis=1)))
        v = S1.sum() / N1.sum() - S2.sum() / N2.sum(); rr = (min(rm[0], ry[0]), max(rm[1], ry[1])); npos += v > 0; ncl += rr[0] > 0; J['about_less_later'][NAME[st]] = dict(v=float(v), range=rr, about=float(S1.sum() / N1.sum()), later=float(S2.sum() / N2.sum()))
        out(f"   {NAME[st]}: {S1.sum() / N1.sum():.1f} against {S2.sum() / N2.sum():.1f}: {v:+.1f} (range {rr[0]:+.1f} to {rr[1]:+.1f})")
    out(f"   above nought at {npos} of {len(J['about_less_later'])}; clearly at {ncl}"); J['about_less_later_count'] = [int(npos), int(ncl)]

    out('\n(10) THE SWING AGAIN, the first class parted (my checker\'s after-look, made again): the turns where the wind BACKED, and those where it veered by under 20 degrees; and all that veered by under 50')
    for lab, mk in (('backed', rsw < 0), ('veered under 20 degrees', (rsw >= 0) & (rsw < 20)), ('veered, by under 50 degrees', (rsw >= 0) & (rsw < 50)), ('backed, or veered by 50 or more', (rsw < 0) | (rsw >= 50))):
        d = D(only=mk); e = Ef(only=mk); nev = int(len(np.unique(ev[a_ & mk]))); J['swing'][lab] = dict(D=cl(d), E=cl(e), events=nev); out(f"   {lab}: events {nev}; D_low {fmd(d)} | E_low {fmd(e)}")
    slow = SQ.sdiff(S.key, S.g, ea_ & ((R['ts'] - R['tb'])[ev] > 240), eb_ & ((R['ts'] - R['tb'])[ev] > 240), S.cell, Wm, Wy); J['E_slow'] = cl(slow); out(f"   E_low at the turns whose first rise came over 4 hours after the lowest reading: {fmd(slow)}")
    return J

if __name__ == '__main__':
    lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    J = main(out); open(B + 'out/after.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/after.json', 'w'), indent=1, default=float)
