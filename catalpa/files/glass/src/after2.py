# after2.py: my checker's after-looks of check-self-61 (its attack on the reading), made again by a program of my own before the page uses them. All are looks after the
# scoring; none was promised on the sheet.   after2.py -> out/after2.out, out/after2.json
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'          # one thread, before numpy is imported
import sys, json
import numpy as np
H = os.path.expanduser; B = H('~/glass/'); sys.path.insert(0, B + 'src')
import glass as G
import importlib.util
_sp = importlib.util.spec_from_file_location('glass_after', B + 'src/after.py'); AF = importlib.util.module_from_spec(_sp); sys.modules['glass_after'] = AF; _sp.loader.exec_module(AF)          # by path: other folders hold an after.py too
V, E = G.V, G.E; NY = G.NY
lines_ = []
def out(s=''): print(s, flush=True); lines_.append(s)
def wdiff(R, strata, m1, m2, val, Wm, Wy, w=None, reps=False):
    """Class 1 less class 2 of `val` within the strata, as veer.diff makes it, but with a weight on each case (w; 1 if None): inside a stratum the classes' weighted means,
    the strata combined with the weights W1 W2 / (W1 + W2) of the summed case weights. Ranges as the sheet's. With reps, the redrawn values are returned too."""
    k = m1 | m2; u, inv = np.unique(strata[k], return_inverse=True); ns = len(u); a = m1[k]; v = val[k]; cell = R['cell'][k]; ww = np.ones(int(k.sum())) if w is None else w[k]
    T = np.zeros((4, ns, 312)); np.add.at(T[0], (inv[a], cell[a]), ww[a]); np.add.at(T[1], (inv[a], cell[a]), ww[a] * v[a]); np.add.at(T[2], (inv[~a], cell[~a]), ww[~a]); np.add.at(T[3], (inv[~a], cell[~a]), ww[~a] * v[~a])
    def est(N1, S1, N2, S2):
        b = (N1 > 0) & (N2 > 0); wt = np.where(b, N1 * N2 / np.where(b, N1 + N2, 1.0), 0.0); tot = wt.sum(axis=-1)
        with np.errstate(divide='ignore', invalid='ignore'): return (wt * S1 / np.where(N1 > 0, N1, 1.0)).sum(axis=-1) / tot, (wt * S2 / np.where(N2 > 0, N2, 1.0)).sum(axis=-1) / tot, b
    e, r, b = est(*T.sum(axis=2)); both = b; n1s = np.bincount(inv[a], minlength=ns); n2s = np.bincount(inv[~a], minlength=ns)
    o = dict(v=float(e - r), e=float(e), r=float(r), n1=int(a.sum()), n2=int((~a).sum()), strata=int(both.sum()), in1=float(n1s[both].sum() / max(a.sum(), 1)), in2=float(n2s[both].sum() / max((~a).sum(), 1)))
    Ty = T.reshape(4, ns, NY, 12).sum(axis=3); R_ = {}
    for lab, W, TT in (('months', Wm, T), ('years', Wy, Ty)):
        eb, rb, _ = est(*(W @ TT[j].T for j in range(4))); R_[lab] = eb - rb
    lo = min(np.nanpercentile(R_['months'], 2.5), np.nanpercentile(R_['years'], 2.5)); hi = max(np.nanpercentile(R_['months'], 97.5), np.nanpercentile(R_['years'], 97.5)); o['range'] = (float(lo), float(hi))
    if reps: o['reps'] = R_
    return o
def fm(F, share=False): return f"{F['v']:+.2f} (range {F['range'][0]:+.2f} to {F['range'][1]:+.2f}; means {F['e']:.2f} and {F['r']:.2f}; cases {F['n1']} and {F['n2']}" + (f"; in strata with weight {100 * F['in1']:.0f} and {100 * F['in2']:.0f} in 100" if share else '') + ')'
def clean(F): return {k: v for k, v in F.items() if k != 'reps'}

if __name__ == '__main__':
    out('My checker\'s after-looks of check-self-61, made again by my own program. None was promised on the sheet.')
    data = G.load_cache(out); C, used, kept = E.select(data, horizon=72); Wm = G.weights_months(); Wy = G.weights_years(); R = G.rows(data, C, used, kept); c = G.classes(R); J = {}
    S_, M_, L_, N_, g = c['S'], c['M'], c['L'], c['N'], c['G']; w24 = R['w24']; dc = G.dry_class(R); h3 = (R['t'] % 1440) // 180; SD = G.strata_of(R, 'D_LS'); half = R['half']; mo = R['month']; st = R['s']
    base = wdiff(R, SD, L_, S_, w24, Wm, Wy); sealed = json.load(open(B + 'out/real.json'))['figures']['D_LS']
    assert abs(base['v'] - sealed['v']) < 1e-9 and abs(base['range'][0] - sealed['range'][0]) < 1e-9 and abs(base['range'][1] - sealed['range'][1]) < 1e-9, 'my weighted difference does not give the sealed figure back'
    out(f"   check: with every weight 1 this program gives the sealed D_LS back: {fm(base, True)}")
    out('\n(1) The half-years and the seasons: LONG less SHORT in the sealed strata')
    hw = wdiff(R, SD, L_ & (half == 0), S_ & (half == 0), w24, Wm, Wy, reps=True); hs = wdiff(R, SD, L_ & (half == 1), S_ & (half == 1), w24, Wm, Wy, reps=True)
    dlo = min(np.nanpercentile(hw['reps'][k] - hs['reps'][k], 2.5) for k in ('months', 'years')); dhi = max(np.nanpercentile(hw['reps'][k] - hs['reps'][k], 97.5) for k in ('months', 'years'))
    J['halves'] = dict(winter=clean(hw), summer=clean(hs), diff=dict(v=hw['v'] - hs['v'], range=(float(dlo), float(dhi))))
    out(f"   October to March {fm(hw)}; April to September {fm(hs)}; the winter half less the summer half, both reckoned in each redrawing: {hw['v'] - hs['v']:+.2f} (range {dlo:+.2f} to {dhi:+.2f})")
    J['seasons'] = {}
    for lab, ms in (('December to February', (11, 0, 1)), ('March to May', (2, 3, 4)), ('June to August', (5, 6, 7)), ('September to November', (8, 9, 10))):
        k = np.isin(mo, ms); d = wdiff(R, SD, L_ & k, S_ & k, w24, Wm, Wy); J['seasons'][lab] = d; out(f"   {lab}: {fm(d)}")
    out('\n(2) The second and third days: wet hours in hours 25 to 72, LONG less SHORT in the sealed strata, on the cases with a usable report in each of the 72 hours')
    W = np.concatenate([C[s_]['wet'][np.flatnonzero(used[s_][C[s_]['year']])] for s_ in kept]); HAS = np.concatenate([C[s_]['has'][np.flatnonzero(used[s_][C[s_]['year']])] for s_ in kept]); full = HAS.all(axis=1); v2 = W[:, 24:72].sum(axis=1).astype(float); v3 = W.sum(axis=1).astype(float)
    J['days23'] = {}
    for lab, k in (('all the year', np.ones(len(st), dtype=bool)), ('October to March', half == 0), ('April to September', half == 1)):
        d = wdiff(R, SD, L_ & full & k, S_ & full & k, v2, Wm, Wy); d3 = wdiff(R, SD, L_ & full & k, S_ & full & k, v3, Wm, Wy); J['days23'][lab] = dict(h25_72=d, h1_72=d3); out(f"   {lab}: hours 25 to 72 {fm(d)}; hours 1 to 72 {fm(d3)}")
    out('\n(3) The length of the notice within LONG: each finer class less SHORT, in the sealed strata; and LONG without the open cases')
    fc = G.fine_class(R); J['within_long'] = {}
    for i in (4, 5, 6): d = wdiff(R, SD, g & (fc == i), S_, w24, Wm, Wy); J['within_long'][G.FINE_LAB[i]] = d; out(f"   notice {G.FINE_LAB[i]}: {fm(d)}")
    op = (R['open'] == 1); d = wdiff(R, SD, L_ & ~op, S_, w24, Wm, Wy); J['within_long']['LONG not open'] = d; J['within_long']['open_among_48'] = int((g & (fc == 6) & op).sum())
    out(f"   of the {int((g & (fc == 6)).sum())} cases with a notice of 48 hours or more, {int((g & (fc == 6) & op).sum())} are open (the 72 hours ended the search); LONG without its open cases less SHORT: {fm(d)}")
    out('\n(4) By the quarter of the wind at the onset, LONG less SHORT within half-year, dry time and 3-hour block (the strata of D_wind without the wind); and D_wind with the month for the half-year')
    SW = (half * 8 + dc) * 8 + h3; J['winds'] = {}
    for q, nm in G.QNAME.items(): d = wdiff(R, SW, L_ & (R['q'] == q), S_ & (R['q'] == q), w24, Wm, Wy); J['winds'][nm] = d; out(f"   wind in the {nm}: {fm(d, True)}")
    d = wdiff(R, ((R['q'] * 12 + mo) * 8 + dc) * 8 + h3, L_ & (R['q'] > 0), S_ & (R['q'] > 0), w24, Wm, Wy); J['D_wind_month'] = d; out(f"   D_wind with the month of the year for the half-year: {fm(d, True)}")
    out('\n(5) Other choices of strata for LONG less SHORT (the sealed classes)')
    J['ladder'] = {}
    for lab, strata in (('airfield and month of the year', st * 12 + mo), ('airfield, month, quarter of the day', (st * 12 + mo) * 4 + R['dayq']), ('airfield, month, dry time', (st * 12 + mo) * 8 + dc), ('month and dry time', mo * 8 + dc),
                        ('SEALED: month, dry time, 3-hour block', SD), ('the sealed strata with the airfield added', (st * 100000 + SD)), ('airfield, half-year, dry time, quarter of the day', ((st * 2 + half) * 8 + dc) * 4 + R['dayq']),
                        ('half-year, dry time, 3-hour block', SW), ('dry time alone', dc)):
        d = wdiff(R, strata, L_, S_, w24, Wm, Wy); J['ladder'][lab] = d; out(f"   {lab}: {fm(d, True)}" + ('' if d['range'][1] < 0 or d['range'][0] > 0 else '   NOT CLEAR'))
    out('\n(6) Every half-day counted once: each case weighted by one over the number of cases (of all 45,983, at any airfield) that began in its 12-hour block of the record; and 24-hour blocks')
    J['once'] = {}
    for lab, width in (('12-hour blocks', 720), ('24-hour blocks', 1440)):
        blk = R['t'] // width; wb = 1.0 / np.bincount(blk)[blk]; d = wdiff(R, SD, L_, S_, w24, Wm, Wy, w=wb); J['once'][lab] = d; out(f"   {lab}, the sealed strata: {fm(d)}")
    blk = R['t'] // 720; nb = np.bincount(blk)[blk]; out(f"   cases alone in their 12-hour block {int((nb == 1).sum())}; with one or two others {int(((nb >= 2) & (nb <= 3)).sum())}; with three to five others {int(((nb >= 4) & (nb <= 6)).sum())}; with six or more others {int((nb >= 7).sum())}")
    out('\n(7) The reason tried: LONG less SHORT among cases whose glass moved equally in the hours AFTER the onset (fell 6 hPa or more; 4 or 5; 2 or 3; fell 1 to rose 1; rose 2 or more)')
    J['after_glass'] = {}; SHD = half * 8 + dc
    for lag in (360, 720):
        dv = np.full(len(st), np.nan); pos = 0
        for i, s_ in enumerate(kept):
            tp, pp = G.series(data[s_]); t0s = R['t'][st == i]; dv[pos:pos + len(t0s)] = [AF.glass_later(tp, pp, int(t), lag, near=60) for t in t0s]; pos += len(t0s)
        ok = np.isfinite(dv); cl = np.where(dv <= -6, 0, np.where(dv <= -4, 1, np.where(dv <= -2, 2, np.where(dv <= 1, 3, 4))))
        a_ = wdiff(R, SHD, L_ & ok, S_ & ok, w24, Wm, Wy); b_ = wdiff(R, SHD * 5 + cl, L_ & ok, S_ & ok, w24, Wm, Wy); c_ = wdiff(R, SD * 5 + cl, L_ & ok, S_ & ok, w24, Wm, Wy); m_ = wdiff(R, SD * 5 + cl, M_ & ok, S_ & ok, w24, Wm, Wy)
        J['after_glass'][str(lag // 60)] = dict(without=a_, within=b_, sealed_within=c_, middle_sealed_within=m_)
        out(f"   {lag // 60} hours on: within half-year and dry time {fm(a_)}; with the class of the glass's change added {fm(b_)}; the sealed strata with that class {fm(c_)}; MIDDLE less SHORT, the sealed strata with that class {fm(m_)}")
    out('\n(8) The fall of the last three hours before the onset (hPa; the pressure three hours before, nearest report within 30 minutes, less the pressure at the onset): plain mean wet hours (cases)')
    f3 = np.full(len(st), np.nan); pos = 0
    for i, s_ in enumerate(kept):
        tp, pp = G.series(data[s_]); t0s = R['t'][st == i]; f3[pos:pos + len(t0s)] = [AF.glass_later(tp, pp, int(t), -180) for t in t0s]; pos += len(t0s)
    ok = np.isfinite(f3); J['fall3'] = {}
    for nm, cc in (('SHORT', S_), ('MIDDLE', M_), ('LONG', L_)):
        cells = [(int((cc & ok & m).sum()), float(w24[cc & ok & m].mean())) for m in (f3 <= 0, f3 == 1, f3 == 2, f3 == 3, f3 >= 4)]; J['fall3'][nm] = cells
        out(f"   {nm:7s} none or a rise {cells[0][1]:.2f} ({cells[0][0]}); 1 hPa {cells[1][1]:.2f} ({cells[1][0]}); 2: {cells[2][1]:.2f} ({cells[2][0]}); 3: {cells[3][1]:.2f} ({cells[3][0]}); 4 or more: {cells[4][1]:.2f} ({cells[4][0]})")
    d = wdiff(R, (fc * 2 + half) * 8 + dc, g & ok & (f3 >= 3), g & ok & (f3 <= 1), w24, Wm, Wy); J['fall3']['3 or more less 1 or less'] = d; out(f"   a fall of 3 or more less a fall of 1 or less, at equal notice (seven classes), half-year and dry time: {fm(d)}")
    f3c = np.where(f3 <= 0, 0, np.where(f3 >= 4, 4, f3)).astype(np.int64); a_ = wdiff(R, SHD, L_ & ok, S_ & ok, w24, Wm, Wy); b_ = wdiff(R, SHD * 5 + np.where(ok, f3c, 0), L_ & ok, S_ & ok, w24, Wm, Wy); J['fall3']['long less short without'] = a_; J['fall3']['long less short within'] = b_
    out(f"   LONG less SHORT within half-year and dry time {fm(a_)}; with the fall of the last three hours added to the strata (none or a rise; 1; 2; 3; 4 or more) {fm(b_)}")
    out('\n(9) Added after my checker read the page\'s draft (check-self-62): the winter half without December to February')
    k = np.isin(mo, (9, 10, 2)); d = wdiff(R, SD, L_ & k, S_ & k, w24, Wm, Wy); J['seasons']['October, November and March'] = d; out(f"   October, November and March together: {fm(d)}")
    open(B + 'out/after2.out', 'w').write('\n'.join(lines_) + '\n'); json.dump(J, open(B + 'out/after2.json', 'w'), indent=1, default=float)
