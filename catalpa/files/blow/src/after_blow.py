# after_blow.py: LOOKS MADE AFTER THE RESULT WAS SEEN, for "First rise after low foretells stronger blow". They decide nothing: the sealed sheet's lines were scored
# by blow.py real, and every figure here was asked for only after those were read. The sealed program is loaded BY PATH and none of it is changed.
#   after_blow.py  -> out/after.out, out/after.json
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread, before numpy is imported
import sys, json, importlib.util
import numpy as np
H = os.path.expanduser; B = H('~/blow/')
_spec = importlib.util.spec_from_file_location('blow_sealed', B + 'src/blow.py'); BL = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(BL)
G = BL.G; E = BL.E; NAME = BL.NAME; NY = BL.NY; fm = BL.fm; clean = BL.clean; mean_of = BL.mean_of; DAY = BL.DAY

def window(R, Wd, kept, a, b, need):
    """For each event the mean anomaly of the reports after a and up to and including b (arrays of minutes); not a number where fewer than `need` reports."""
    o = np.full(len(R['s']), np.nan)
    for si, st in enumerate(kept):
        m = np.flatnonzero(R['s'] == si)
        if not len(m): continue
        with np.errstate(divide='ignore', invalid='ignore'): c, an = BL.win(Wd[st], a[m], b[m], ('cn', 'can')); o[m] = np.where(c >= need, an / c, np.nan)
    return o
def curve(R, Wd, kept, t0, mask, span=12):
    """The mean over the events of the mask of each event's own hourly mean anomaly, from `span` hours before t0 to `span` after (an hour without a report left out)."""
    return [float(np.nanmean(window(R, Wd, kept, t0 + 60 * k, t0 + 60 * (k + 1), 1)[mask])) for k in range(-span, span)]
def within_w(v, cell, strata, m1, m2, Wm, Wy, w):
    """As the sealed within(), with a weight for each event: in each stratum the two classes' weighted means; the strata combined with W1 W2 / (W1 + W2), W the sums of weights."""
    k = (m1 | m2) & np.isfinite(v); u, inv = np.unique(strata[k], return_inverse=True); ns = len(u); a = m1[k]; x = v[k]; c = cell[k]; ww = w[k]; T = np.zeros((4, ns, 312))
    np.add.at(T[0], (inv[a], c[a]), ww[a]); np.add.at(T[1], (inv[a], c[a]), (x * ww)[a]); np.add.at(T[2], (inv[~a], c[~a]), ww[~a]); np.add.at(T[3], (inv[~a], c[~a]), (x * ww)[~a])
    def est(N1, S1, N2, S2):
        b = (N1 > 0) & (N2 > 0); wt = np.where(b, N1 * N2 / np.where(b, N1 + N2, 1.0), 0.0); tot = wt.sum(axis=-1)
        with np.errstate(divide='ignore', invalid='ignore'): return (wt * S1 / np.where(N1 > 0, N1, 1.0)).sum(axis=-1) / tot - (wt * S2 / np.where(N2 > 0, N2, 1.0)).sum(axis=-1) / tot
    Ty = T.reshape(4, ns, NY, 12).sum(axis=3); reps = dict(months=est(*(Wm @ T[j].T for j in range(4))), years=est(*(Wy @ Ty[j].T for j in range(4))))
    return dict(v=float(est(*T.sum(axis=2))), n=int(a.sum()), n2=int((~a).sum()), reps=reps, range=BL.rng_of(reps))

def main(out):
    out('LOOKS MADE AFTER THE RESULT WAS SEEN (14 December 2026). They decide nothing; the lines were scored by blow.py real on the sheet sealed at ' + open(B + 'SEALED-AT').read().strip() + '.')
    data = G.load_cache(out); C, used, kept = E.select(data); bots = BL.find_bottoms(data, kept); CL = BL.climate(data, used, kept); Wr = BL.raw_winds(data, kept); Wd = BL.winds(Wr, kept, CL); Wm = BL.weights_months(); Wy = BL.weights_years()
    R = BL.events_from(bots, used, kept); O = BL.about(R, Wd, kept); pc = BL.pclass(R); ok = O['ok']; low = ok & (pc <= 1); vlow = ok & (pc == 0); mid = ok & (pc == 2); ch = O['a_an'] - O['b_an']; ga = O['a_an'] - O['at_an']; c = R['cell']; J = {}
    real = json.load(open(B + 'out/real.json')); F = BL.figures(R, O, Wm, Wy)
    for k in ('M_low', 'M_verylow', 'M_mid', 'A_low', 'A_verylow', 'K', 'S', 'N'):
        assert abs(F[k]['v'] - real['figures'][k]['v']) < 1e-12 and all(abs(a - b) < 1e-12 for a, b in zip(F[k]['range'], real['figures'][k]['range'])), k
    out(f"   (the events and the eight figures of the sealed run come back the same here: {len(R['s'])} events, M_low {fm(F['M_low'])})")
    CLS = (('very low and low', low), ('very low', vlow), ('middling', mid)); te, tb, ts = R['te'], R['tb'], R['ts']; lag = ts - tb

    out('\n(1) "Foretells", counted from the BOTTOM itself (what the reader of a fine barometer would have had): the six hours after the bottom less the two hours up to and including it (3 reports or more), in anomalies')
    atb = window(R, Wd, kept, tb - 120, tb, 3); gb = O['ab_an'] - atb; J['gain_bottom'] = {}
    for lab, m in CLS: d = mean_of(gb, c, m, Wm, Wy); J['gain_bottom'][lab] = clean(d); out(f"   {lab}: {fm(d)}; beside it the sealed GAIN (the six hours after the sign less the two up to it) {fm(mean_of(ga, c, m, Wm, Wy))}")
    for lab, m_ in (('the sign under 2 hours after the bottom', lag < 120), ('2 to 4 hours', (lag >= 120) & (lag <= 240)), ('over 4 hours', lag > 240)):
        d = mean_of(gb, c, low & m_, Wm, Wy); J['gain_bottom']['very low and low, ' + lab] = clean(d); out(f"   very low and low, {lab}: from the bottom {fm(d)}; from the sign {fm(mean_of(ga, c, low & m_, Wm, Wy))}")
    out('   and by shorter spans after the bottom, very low and low: the mean anomaly of each span less that of the two hours up to the bottom')
    J['spans'] = {}
    for lab, a, b in (('the first two hours after the bottom', 0, 120), ('hours 3 and 4', 120, 240), ('hours 5 and 6', 240, 360), ('hours 7 to 12', 360, 720)):
        d = mean_of(window(R, Wd, kept, tb + a, tb + b, 3) - atb, c, low, Wm, Wy); J['spans'][lab] = clean(d); out(f"      {lab}: {fm(d)}")

    out('\n(2) The curve about three moments, very low and low: the mean over events of each event\'s own hourly mean anomaly, from 12 hours before to 12 after')
    J['curves'] = {}
    for lab, t0 in (('the eve (the last report 2 hPa above the bottom on the way down)', te), ('the middle between the eve and the sign', (te + ts) // 2), ('the sign', ts)):
        cv = curve(R, Wd, kept, t0, low); J['curves'][lab] = cv; k = int(np.argmax(cv)); out(f"   about {lab}: " + ' '.join(f"{x:+.2f}" for x in cv) + f" | highest in hour {(k - 12) if k < 12 else (k - 11):+d}")
    out('   (the sealed BEFORE and AFTER are mirror images of each other about the middle between the eve and the sign, by the clock as well as by the barometer)')
    out(f"   minutes from the eve to the sign, very low and low: median {np.median((ts - te)[low]):.0f}; from the middle between them to the bottom's time (the latest report at the lowest): median {np.median((tb - (te + ts) // 2)[low]):+.0f}")

    out('\n(3) By the clock about the bottom\'s time: the 12 hours after it less the 12 hours up to it (16 reports or more each), in anomalies')
    d12 = window(R, Wd, kept, tb, tb + 720, 16) - window(R, Wd, kept, tb - 720, tb, 16); J['clock12'] = {}
    for lab, m in CLS: d = mean_of(d12, c, m, Wm, Wy); J['clock12'][lab] = clean(d); out(f"   {lab}: {fm(d)}")

    out('\n(4) The airfields (very low and low): M_low and A_low with every airfield weighted alike; with each left out in turn')
    def alike(v, mask):
        vals, rm, ry = [], [], []
        for i in range(len(kept)):
            k = mask & (R['s'] == i) & np.isfinite(v); S = np.bincount(c[k], weights=v[k], minlength=312); N = np.bincount(c[k], minlength=312).astype(float); vals.append(S.sum() / N.sum())
            with np.errstate(divide='ignore', invalid='ignore'): rm.append((Wm @ S) / (Wm @ N)); ry.append((Wy @ S.reshape(NY, 12).sum(axis=1)) / (Wy @ N.reshape(NY, 12).sum(axis=1)))
        reps = dict(months=np.nanmean(rm, axis=0), years=np.nanmean(ry, axis=0)); return dict(v=float(np.mean(vals)), n=int((mask & np.isfinite(v)).sum()), range=BL.rng_of(reps)), vals
    J['airfields'] = {}
    for lab, v in (('M_low', ch), ('A_low', ga)):
        d, vals = alike(v, low); J['airfields'][lab + ' alike'] = d; J['airfields'][lab + ' each'] = dict(zip([NAME[s] for s in kept], map(float, vals)))
        out(f"   {lab}, every airfield weighted alike: {fm(d)}; airfields above nought: {sum(x > 0 for x in vals)} of {len(vals)}; lowest {min(vals):+.2f}, highest {max(vals):+.2f}")
        loo = {NAME[st]: clean(mean_of(v, c, low & (R['s'] != i), Wm, Wy)) for i, st in enumerate(kept)}; J['airfields'][lab + ' left out'] = loo
        out(f"   {lab} with each airfield left out in turn: " + '; '.join(f"{n_} {fm(d_)}" for n_, d_ in loo.items()))
    nor = np.isin(R['s'], [i for i, st in enumerate(kept) if NAME[st] in ('Newcastle', 'Leeds Bradford', 'Liverpool')])
    for lab, m_ in (('Newcastle, Leeds Bradford and Liverpool', nor), ('the other eight', ~nor)): d = mean_of(ch, c, low & m_, Wm, Wy); J['airfields'][lab] = clean(d); out(f"   M_low, {lab}: {fm(d)}; A_low {fm(mean_of(ga, c, low & m_, Wm, Wy))}")

    out('\n(5) K (very low and low less middling, within the month of the year) with every half-day counted once: the sealed program printed the UNWEIGHTED K under that head; here it is with the weights')
    blk = ts // 720; wb = 1.0 / np.bincount(blk - blk.min())[blk - blk.min()]; d = within_w(ch, c, R['month'], low, mid, Wm, Wy, wb); J['K_once'] = clean(d); out(f"   K with the half-day weights: {fm(d)}")
    d1 = within_w(ch, c, R['month'], low, mid, Wm, Wy, np.ones(len(ts))); assert abs(d1['v'] - F['K']['v']) < 1e-12 and all(abs(a - b) < 1e-12 for a, b in zip(d1['range'], F['K']['range']))
    out(f"   (with every weight one the same function gives the sealed K again: {fm(d1)})")

    out('\n(6) Where the wind stood, very low and low: the reports with a direction in BEFORE and in AFTER, by sector of 30 degrees named by its middle direction (360 is the sector 350, 360, 010; 030 is 020, 030, 040; and so on), in 100 of each; then the reports of 22 knots or more; then all the reports of the used years')
    def sectors(dg): return np.bincount(((dg + 15) % 360) // 30, minlength=12)
    T = {k: np.zeros(12) for k in ('before', 'after', 'before22', 'after22', 'all', 'all22')}
    for si, st in enumerate(kept):
        t, sp, dg = Wr[st]; hasd = (dg >= 10) & (dg <= 360); yr = BL.YEAR_OF[np.clip(t // 1440, 0, BL.NDAYS - 1)]; u = hasd & used[st][yr]; T['all'] += sectors(dg[u]); T['all22'] += sectors(dg[u & (sp >= 22)])
        for e in np.flatnonzero((R['s'] == si) & low):
            for key, a, b in (('before', te[e] - 360, te[e]), ('after', ts[e], ts[e] + 360)):
                i, j = np.searchsorted(t, [a, b], 'right'); x = dg[i:j]; s = sp[i:j]; h = (x >= 10) & (x <= 360); T[key] += sectors(x[h]); T[key + '22'] += sectors(x[h & (s >= 22)])
    names = ['360', '030', '060', '090', '120', '150', '180', '210', '240', '270', '300', '330']
    out('   sector (its middle direction):          ' + ' '.join(f"{n_:>5}" for n_ in names) + '   reports')
    for key, lab in (('before', 'BEFORE'), ('after', 'AFTER'), ('before22', 'BEFORE, 22 knots or more'), ('after22', 'AFTER, 22 knots or more'), ('all', 'all reports of the used years'), ('all22', 'all reports of 22 knots or more')):
        out(f"   {lab:<40}" + ' '.join(f"{100 * x / T[key].sum():5.1f}" for x in T[key]) + f"   {int(T[key].sum())}")
    J['sectors'] = {k: [float(x) for x in v] for k, v in T.items()}; J['sector_names'] = names
    west = lambda v: 100 * v[[7, 8, 9]].sum() / v.sum(); nw = lambda v: 100 * v[[9, 10]].sum() / v.sum()
    out(f"   between 200 and 280 degrees (the south-west to west quarter): BEFORE {west(T['before']):.0f} in 100, AFTER {west(T['after']):.0f}, AFTER at 22 knots or more {west(T['after22']):.0f}; between 260 and 310 (west to north-west): {nw(T['before']):.0f}, {nw(T['after']):.0f}, {nw(T['after22']):.0f}; from 230 to 280 among the reports of 22 knots or more: BEFORE {100 * T['before22'][[8, 9]].sum() / T['before22'].sum():.0f}, AFTER {100 * T['after22'][[8, 9]].sum() / T['after22'].sum():.0f}; from 170 to 220 among them: BEFORE {100 * T['before22'][[6, 7]].sum() / T['before22'].sum():.0f}, AFTER {100 * T['after22'][[6, 7]].sum() / T['after22'].sum():.0f}; from 140 to 220 among all reports BEFORE {100 * T['before'][[5, 6, 7]].sum() / T['before'].sum():.0f}; from 200 to 280 among all reports AFTER {100 * T['after'][[7, 8, 9]].sum() / T['after'].sum():.0f}; northerly by the sheet (300 to 060) is not a whole number of these sectors")

    out('\n(7) A report of 22 knots or more in the window: the share of events AFTER less the share BEFORE, with ranges')
    J['s22'] = {}
    for lab, m in CLS: d = mean_of(O['s22a'] - O['s22b'], c, m, Wm, Wy); J['s22'][lab] = dict(clean(d), before=float(np.nanmean(O['s22b'][m])), after=float(np.nanmean(O['s22a'][m]))); out(f"   {lab}: BEFORE {np.nanmean(O['s22b'][m]):.3f}, AFTER {np.nanmean(O['s22a'][m]):.3f}; the difference {fm(d, 3)}")

    out('\n(8) The middling class by half-year: is the split the weather\'s or what is left of the daily round? M_mid in each half-year; for signs before and after noon; the whole-day figure (plain speeds, no round in it); and with the turns moved by two and three whole days either way')
    J['mid'] = {}
    for h, lab in ((1, 'April to September'), (0, 'October to March')):
        hm = mid & (R['half'] == h); noon = (ts % 1440) < 720
        row = dict(all=clean(mean_of(ch, c, hm, Wm, Wy)), before_noon=clean(mean_of(ch, c, hm & noon, Wm, Wy)), after_noon=clean(mean_of(ch, c, hm & ~noon, Wm, Wy)), day=clean(mean_of(O['day_a'] - O['day_b'], c, hm, Wm, Wy)), gain=clean(mean_of(ga, c, hm, Wm, Wy)),
                   once=clean(mean_of(ch, c, hm, Wm, Wy, wb)))
        J['mid'][lab] = row; out(f"   {lab}: M_mid {fm(row['all'])}; signs before noon {fm(row['before_noon'])}; after noon {fm(row['after_noon'])}; every half-day once {fm(row['once'])}; the whole day after less the whole day before, plain {fm(row['day'])}; GAIN {fm(row['gain'])}")
    for dd in (-3, -2, 2, 3):
        Rm = BL.events_from(bots, used, kept, shift=dd * DAY); Om = BL.about(Rm, Wd, kept); pm = BL.pclass(Rm); chm = Om['a_an'] - Om['b_an']; parts = []
        for h, lab in ((1, 'April to September'), (0, 'October to March')):
            d = mean_of(chm, Rm['cell'], Om['ok'] & (pm == 2) & (Rm['half'] == h), Wm, Wy); d2 = mean_of(chm, Rm['cell'], Om['ok'] & (pm <= 1) & (Rm['half'] == h), Wm, Wy); J['mid'][f'moved {dd} {lab}'] = dict(M_mid=clean(d), M_low=clean(d2)); parts.append(f"{lab}: M_mid {fm(d)}, M_low {fm(d2)}")
        out(f"   the turns of {abs(dd)} days {'later' if dd > 0 else 'earlier'} laid on the wind: " + '; '.join(parts))

    out('\n(10) The airfields again. The three that stand highest in M_low were picked AFTER their figures were seen, so the gap between them and the rest is larger than a fresh sample would show. A report of 22 knots or more, the share of events AFTER less BEFORE:')
    J['s22_groups'] = {}
    for lab, m_ in (('Newcastle, Leeds Bradford and Liverpool', nor), ('the other eight', ~nor)):
        d = mean_of(O['s22a'] - O['s22b'], c, low & m_, Wm, Wy); J['s22_groups'][lab] = dict(clean(d), before=float(np.nanmean(O['s22b'][low & m_])), after=float(np.nanmean(O['s22a'][low & m_]))); out(f"   {lab}: BEFORE {np.nanmean(O['s22b'][low & m_]):.3f}, AFTER {np.nanmean(O['s22a'][low & m_]):.3f}; the difference {fm(d, 3)}")
    d, vals = alike(O['s22a'] - O['s22b'], low); J['s22_groups']['alike'] = d; out(f"   every airfield weighted alike: {fm(d, 3)}; airfields above nought: {sum(x > 0 for x in vals)} of {len(vals)}")
    for h, lab in ((1, 'April to September'), (0, 'October to March')):
        for lab2, m_ in (('the three', nor), ('the other eight', ~nor)): d = mean_of(ch, c, low & m_ & (R['half'] == h), Wm, Wy); J['s22_groups'][f'M_low {lab} {lab2}'] = clean(d); out(f"   M_low, {lab}, {lab2}: {fm(d)}")

    out('\n(11) Site and quarter. Before the turn the wind stood chiefly between 150 and 230 degrees, after it between 240 and 290 (look 6). For each airfield, over ALL its reports of the used years (no turn in this): the mean anomaly of the reports from 240 to 290 less that of the reports from 150 to 230; beside it the airfield\'s M_low and M_mid')
    site = []
    for si, st in enumerate(kept):
        t, sp, dg = Wr[st]; yr = BL.YEAR_OF[np.clip(t // 1440, 0, BL.NDAYS - 1)]; u = used[st][yr]; an = sp - CL[st][BL.MONTH_OF[t // 1440], (t % 1440) // 60]; w_ = u & (dg >= 240) & (dg <= 290); s_ = u & (dg >= 150) & (dg <= 230)
        ml = mean_of(ch, c, low & (R['s'] == si), Wm, Wy); mm = mean_of(ch, c, mid & (R['s'] == si), Wm, Wy); site.append((NAME[st], float(an[w_].mean() - an[s_].mean()), ml['v'], mm['v'], float(sp[w_].mean()), float(sp[s_].mean())))
        out(f"   {NAME[st]}: west less south {site[-1][1]:+.2f} knots (plain means {site[-1][4]:.2f} and {site[-1][5]:.2f}); M_low {ml['v']:+.2f}; M_mid {mm['v']:+.2f}")
    def ranks(x): o = np.argsort(x); r = np.empty(len(x)); r[o] = np.arange(len(x)); return r
    def spear(a, b): return float(np.corrcoef(ranks(np.array(a)), ranks(np.array(b)))[0, 1])
    a = [s[1] for s in site]; rl = spear(a, [s[2] for s in site]); rm_ = spear(a, [s[3] for s in site]); rng = np.random.default_rng(20261222); perm = np.array([spear(rng.permutation(a), [s[2] for s in site]) for _ in range(20000)])
    out(f"   rank correlation over the eleven airfields of west-less-south with M_low: {rl:+.2f}; with M_mid: {rm_:+.2f}; of 20,000 shufflings of the airfields, the share with a correlation with M_low as large or larger: {float((perm >= rl).mean()):.4f}")
    J['site'] = dict(rows=site, rho_low=rl, rho_mid=rm_, perm_share=float((perm >= rl).mean()))

    big = [i for i, st in enumerate(kept) if int((low & (R['s'] == i)).sum()) >= 300]; a10 = [site[i][1] for i in big]; l10 = [site[i][2] for i in big]; r10 = spear(a10, l10); perm10 = np.array([spear(rng.permutation(a10), l10) for _ in range(20000)])
    out(f"   the same over the {len(big)} airfields whose M_low rests on 300 events or more (the sheet's floor; left out: " + ', '.join(NAME[st] for i, st in enumerate(kept) if i not in big) + f"): {r10:+.2f}; share of 20,000 shufflings as large or larger: {float((perm10 >= r10).mean()):.4f}; of these airfields M_low is above nought at {sum(x > 0 for x in l10)}, A_low at {sum(J['airfields']['A_low each'][NAME[kept[i]]] > 0 for i in big)}")
    J['site']['rho_low_floor'] = r10; J['site']['perm_share_floor'] = float((perm10 >= r10).mean()); J['site']['n_floor'] = len(big); J['site']['above_floor'] = int(sum(x > 0 for x in l10))

    out('\n(12) For its quarter (my checker\'s look, made again): each report\'s anomaly less the mean anomaly of all that airfield\'s reports of the used years from the same sector of 30 degrees (a calm and a variable wind a sector of their own); then the sheet\'s CHANGE on those')
    Wq = {}
    for si, st in enumerate(kept):
        t, sp, dg = Wr[st]; yr = BL.YEAR_OF[np.clip(t // 1440, 0, BL.NDAYS - 1)]; u = used[st][yr]; an = sp - CL[st][BL.MONTH_OF[t // 1440], (t % 1440) // 60]; sec = np.where((dg >= 10) & (dg <= 360), ((dg + 15) % 360) // 30, 12)
        ms = np.bincount(sec[u], weights=an[u], minlength=13) / np.maximum(np.bincount(sec[u], minlength=13), 1); c0 = lambda x: np.concatenate([[0.0], np.cumsum(x)]); Wq[st] = dict(t=t, cn=c0(np.ones(len(t))), can=c0(an - ms[sec]))
    chq = window(R, Wq, kept, ts, ts + 360, 8) - window(R, Wq, kept, te - 360, te, 8); J['quarter'] = {}
    for lab, m in CLS + (('very low and low, the three airfields', low & nor), ('very low and low, the other eight', low & ~nor)): d = mean_of(chq, c, m, Wm, Wy); J['quarter'][lab] = clean(d); out(f"   {lab}: {fm(d)}")
    eachq = [float(np.nanmean(chq[low & (R['s'] == i)])) for i in range(len(kept))]; each0 = [s[2] for s in site]
    out(f"   by airfield, very low and low: above nought at {sum(x > 0 for x in eachq)} of {len(eachq)}; the spread of the eleven (standard deviation) {np.std(eachq):.2f} where the sheet's CHANGE has {np.std(each0):.2f}")
    J['quarter']['each'] = dict(zip([NAME[s] for s in kept], eachq)); J['quarter']['sd'] = [float(np.std(eachq)), float(np.std(each0))]

    out('\n(14) The CHANGE by class of the bottom and half-year')
    J['class_half'] = {}
    for lab, m in (('very low', vlow), ('low (983 to 995)', ok & (pc == 1)), ('very low and low', low), ('middling', mid)):
        for h, lab2 in ((1, 'April to September'), (0, 'October to March')):
            d = mean_of(ch, c, m & (R['half'] == h), Wm, Wy); J['class_half'][f'{lab}, {lab2}'] = clean(d); out(f"   {lab}, {lab2}: " + (fm(d) if d['n'] >= 300 else f"{d['n']} events: under the floor, no figure"))
    for lab, m_ in (('the sign under 2 hours after the bottom', lag < 120), ('2 to 4 hours', (lag >= 120) & (lag <= 240)), ('over 4 hours', lag > 240)):
        d = mean_of(d12, c, low & m_, Wm, Wy); J['class_half']['clock12, ' + lab] = clean(d); out(f"   very low and low, {lab}: the 12 hours after the bottom less the 12 up to it {fm(d)}; the sheet's CHANGE {fm(mean_of(ch, c, low & m_, Wm, Wy))}")

    out('\n(15) His distinction in the GAIN (AFTER less AT): a class less the middling, plainly and within the month of the year (as the plan\'s K sets low against middling)')
    J['gain_less_mid'] = {}
    for lab, m in (('very low and low', low), ('low (983 to 995)', ok & (pc == 1)), ('very low', vlow)):
        dp = BL.less(mean_of(ga, c, m, Wm, Wy), mean_of(ga, c, mid, Wm, Wy)); dw = BL.within(ga, c, R['month'], m, mid, Wm, Wy); dbm = BL.within(gb, c, R['month'], m, mid, Wm, Wy)
        J['gain_less_mid'][lab] = dict(plain=clean(dp), within=clean(dw), bottom=clean(dbm)); out(f"   {lab} less middling: plain {fm(dp)}; within the month {fm(dw)}; counted from the bottom, within the month {fm(dbm)}")

    out('\n(16) North and south. The airfields\' latitudes from the archive\'s own station table (fetched 14 December 2026; only their order is used). Over the ten airfields with 300 low turns or more: rank correlations')
    geo = json.load(open(B + 'meta/GB__ASOS.geojson')); lat = {}
    for f in geo['features']:
        sid = f.get('properties', {}).get('sid') or f.get('id')
        if sid in kept: lat[sid] = float(f['geometry']['coordinates'][1])
    assert len(lat) == len(kept); order = sorted(kept, key=lambda s_: -lat[s_]); out('   from north to south: ' + ', '.join(NAME[s_] for s_ in order))
    la10 = [lat[kept[i]] for i in big]; r_lat = spear(la10, l10); p_lat = np.array([spear(rng.permutation(la10), l10) for _ in range(20000)]); r_lw = spear(la10, a10)
    site2 = []
    for si, st in enumerate(kept):
        t, sp, dg = Wr[st]; yr = BL.YEAR_OF[np.clip(t // 1440, 0, BL.NDAYS - 1)]; u = used[st][yr]; site2.append(float(sp[u & (dg >= 250) & (dg <= 330)].mean() - sp[u & (dg >= 160) & (dg <= 240)].mean()))
    b10 = [site2[i] for i in big]; r_w2 = spear(b10, l10); r_w2_11 = spear(site2, [s_[2] for s_ in site])
    out(f"   latitude with M_low: {r_lat:+.2f} (share of 20,000 shufflings as large or larger {float((p_lat >= r_lat).mean()):.4f}); latitude with west-less-south: {r_lw:+.2f}; west-less-south with M_low (as above): {r10:+.2f}")
    out(f"   with my checker's other choice of quarters (the plain mean speed of all reports from 250 to 330 degrees less that of all from 160 to 240): with M_low over the ten {r_w2:+.2f}; over all eleven {r_w2_11:+.2f}")
    north4 = [NAME[s_] for s_ in order[:4]]; out('   the four furthest north: ' + ', '.join(north4))
    J['north'] = dict(order=[NAME[s_] for s_ in order], rho_lat=r_lat, perm_lat=float((p_lat >= r_lat).mean()), rho_lat_ws=r_lw, rho_other=r_w2, rho_other_11=r_w2_11, north4=north4, other_each=dict(zip([NAME[s_] for s_ in kept], site2)))

    out('\n(17) Whole days about the lowest reading itself, plain speeds (the 24 hours after the bottom less the 24 hours up to it; 24 reports or more each)')
    def plain_window(a, b, need):
        o = np.full(len(R['s']), np.nan)
        for si, st in enumerate(kept):
            m = np.flatnonzero(R['s'] == si)
            with np.errstate(divide='ignore', invalid='ignore'): cn, sm = BL.win(Wd[st], a[m], b[m], ('cn', 'csp')); o[m] = np.where(cn >= need, sm / cn, np.nan)
        return o
    dayb = plain_window(tb, tb + 1440, 24) - plain_window(tb - 1440, tb, 24); J['day_bottom'] = {}
    for lab, m in (('middling, April to September', mid & (R['half'] == 1)), ('middling, October to March', mid & (R['half'] == 0)), ('middling', mid), ('very low and low', low)): d = mean_of(dayb, c, m, Wm, Wy); J['day_bottom'][lab] = clean(d); out(f"   {lab}: {fm(d)}")

    out('\n(18) The hour of the strongest wind by airfield, low bottoms: the highest of the 24 hourly means from 12 hours before the lowest reading to 12 after; and the first hour after the lowest reading less the two hours up to it')
    J['peak'] = {}; h1 = window(R, Wd, kept, tb, tb + 60, 1) - atb
    for i in big:
        cv = curve(R, Wd, kept, tb, low & (R['s'] == i)); k = int(np.argmax(cv)); hr_ = (k - 12) if k < 12 else (k - 11); d = mean_of(h1, c, low & (R['s'] == i), Wm, Wy); J['peak'][NAME[kept[i]]] = dict(hour=hr_, first=clean(d)); out(f"   {NAME[kept[i]]}: highest in hour {hr_:+d}; the first hour after less the two hours up to it {fm(d)}")
    d = mean_of(h1, c, low, Wm, Wy); J['peak']['all'] = clean(d); out(f"   all eleven: the first hour after less the two hours up to it {fm(d)}")
    pk = [J['peak'][NAME[kept[i]]]['hour'] for i in big]; out(f"   of the ten: highest in the first hour after at {sum(h == 1 for h in pk)}; within three hours after at {sum(1 <= h <= 3 for h in pk)}; before the lowest reading at {sum(h < 0 for h in pk)}")

    out('\n(19) The 22-knot shares are plain speeds, with the daily round in them: AFTER less BEFORE, low bottoms, for rises before noon and after noon')
    noon_ = (ts % 1440) < 720; J['s22_noon'] = {}
    for lab, m_ in (('before noon', noon_), ('after noon', ~noon_)): d = mean_of(O['s22a'] - O['s22b'], c, low & m_, Wm, Wy); J['s22_noon'][lab] = clean(d); out(f"   rises {lab}: {fm(d, 3)}")

    out('\n(20) The three airfields and the other eight, other figures')
    J['groups'] = {}
    for lab, v, m in (('A_low', ga, low), ('M_verylow', ch, vlow), ('M_mid', ch, mid), ('A_verylow', ga, vlow)):
        for lab2, m_ in (('the three', nor), ('the other eight', ~nor)): d = mean_of(v, c, m & m_, Wm, Wy); J['groups'][f'{lab}, {lab2}'] = clean(d); out(f"   {lab}, {lab2}: {fm(d)}")
    out('   A_low by airfield, clear below nought: ' + ', '.join(n_ for n_ in real['beside']['splits'] if n_ in [NAME[kept[i]] for i in big] and real['beside']['splits'][n_]['A_low']['range'][1] < 0))

    out('\n(9) Figures of the sealed print that rest on fewer than 300 events (the sheet\'s floor: such a figure is not given)')
    under = []
    def walk(lab, d):
        if isinstance(d, dict):
            if 'v' in d and 'n' in d:
                if d['n'] < 300 or d.get('n2', 300) < 300: under.append((lab, d['n'], d.get('n2')))
            else:
                for k, v in d.items(): walk(lab + ' / ' + k, v)
    walk('beside', real['beside']); walk('figures', real['figures']); walk('once', real['once']); walk('halves', real['halves'])
    for lab, n, n2 in under: out(f"   {lab}: {n}" + (f" and {n2}" if n2 is not None else ''))
    J['under_floor'] = [[lab, n, n2] for lab, n, n2 in under]
    return J

if __name__ == '__main__':
    lines_ = []
    def out(s=''): print(s, flush=True); lines_.append(s)
    J = main(out); open(B + 'out/after.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/after.json', 'w'), indent=1, default=float)
