# The scoring of the second sheet (expectations-reserve.md): the fits of ~/horizon/src/score.py (sealed there,
# unchanged: parts A to H), on the reserve's passages and cloud, and four further parts:
#   I. the place, level by level: "toward less away" for high cloud at single sampled points 1 to 12 degrees from the meter
#   J. the anomaly by the high cover at the terminator, in steps
#   K. meter by meter: fit A's "terminator less away" for each meter with 300 passages or more
#   L. how much of the scatter of the anomalies fit A carries
#   score2.py real             the reserve (out/cloud_real.npz and the two lag files under ~/horizon2/out)
#   score2.py trial [B]        a trial of parts I to L on the FIRST sheet's trial pairing (cloud five years earlier), with
#                              an effect of B degrees put in at the terminator if given
import sys, csv, importlib.util
import numpy as np
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
SC = byp('hscore', '/home/agent1/horizon/src/score.py'); S2 = byp('hsample2', '/home/agent1/horizon2/src/sample2.py'); at, fit, line, rng95 = SC.at, SC.fit, SC.line, SC.rng95
SIXTEEN = {'stars1', 'stars4', 'stars7', 'stars9', 'stars19', 'stars24', 'stars33', 'stars35', 'stars36', 'stars52', 'stars62', 'stars76', 'stars225', 'stars289', 'stars426', 'stars477'}
def load2():
    R = S2.table(); Z = np.load('/home/agent1/horizon2/out/cloud_real.npz'); C = np.concatenate([Z['C'].astype(float), Z['S'].astype(float)[:, None, :]], axis=1)
    return dict(sample=np.array(['inhand' if r[1] in SIXTEEN else 'new' for r in R]), unit=np.array([r[1] for r in R]), t=np.array([r[2] for r in R]), kind=np.array([r[3] for r in R]), level=np.array([r[4] for r in R]),
                depth=np.array([r[5] for r in R]), y=np.clip(np.array([r[6] for r in R]), -0.3, 0.3), C=C, ok=~np.isnan(C[:, :4]).any(axis=(1, 2)), oks=~np.isnan(C).any(axis=(1, 2)))
def more(T):
    ok = T['ok']; y = T['y'][ok]; D = T['depth'][ok]; t = T['t'][ok]; TT = dict(C=T['C'][ok]); A = SC.sample.ARCS; i0 = int(np.where(A == 0)[0][0]); lev = T['level'][ok]
    print('\nI. THE PLACE, LEVEL BY LEVEL: high cloud x degrees from the meter toward the Sun (the mean of the three sampled points x-1, x, x+1), less the same away; each alone, one slope a fit, 400 draws')
    def vertex(f):
        x0 = min(f, key=f.get)
        if not (1 < x0 < 11): return float('nan')
        a, b0, c = f[x0 - 1], f[x0], f[x0 + 1]; return x0 + 0.5 * (a - c) / (a - 2 * b0 + c)          # the lowest point of the curve through the most negative figure and its two neighbours
    place = {}; pd = {}; blocks = {}
    for lv in (12.0, 14.0):
        m = lev == lv; Tm = dict(C=TT['C'][m]); nm = int(m.sum()); fig = {}; dr = {}; blocks[lv] = set(np.floor(t[m] / SC.BLOCK).astype(int))
        for x in range(1, 12):
            bt, Bt = fit(y[m], at(Tm, 0, np.full(nm, float(x)))[:, None], t[m], 400); ba, Ba = fit(y[m], at(Tm, 0, np.full(nm, -float(x)))[:, None], t[m], 400); fig[x] = bt[0] - ba[0]; dr[x] = Bt[:, 0] - Ba[:, 0]
        place[lv] = vertex(fig); pd[lv] = np.array([vertex({x: dr[x][d] for x in dr}) for d in range(400)])
        print(f'   level {lv:.0f} (Sun {np.median(D[m]):.1f} degrees down in the middle): ' + ' '.join(f'{x}:{fig[x]:+.3f}' for x in range(1, 12)) + f'   most negative at {min(fig, key=fig.get)} degrees; THE PLACE (the lowest point of the curve through that figure and its two neighbours): {place[lv]:.2f} degrees (in the draws {np.nanpercentile(pd[lv], 2.5):.2f} to {np.nanpercentile(pd[lv], 97.5):.2f}; not to be made in {int(np.isnan(pd[lv]).sum())} of 400)')
    dd = pd[14.0] - pd[12.0]
    print(f'   THE PLACE at level 14 less the place at level 12: {place[14.0] - place[12.0]:+.2f} degree (in the draws {np.nanpercentile(dd, 2.5):+.2f} to {np.nanpercentile(dd, 97.5):+.2f}; the two levels have the same five-day blocks: {blocks[12.0] == blocks[14.0]}); the Sun\'s depth in the middle differs by {np.median(D[lev == 14.0]) - np.median(D[lev == 12.0]):+.2f}')
    print('\nJ. THE ANOMALY BY THE HIGH COVER AT THE TERMINATOR (three-point mean): mean anomaly, passages')
    hT = at(TT, 0, D); edges = [0, 0.02, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0001]; mean = []
    for a, b in zip(edges[:-1], edges[1:]):
        m = (hT >= a) & (hT < b); mean.append(y[m].mean() if m.any() else np.nan); print(f'   cover {a:.2f} to {min(b, 1):.2f}: {mean[-1]:+.4f}  ({int(m.sum())})')
    print(f'   none (under 0.02) less nearly full (0.9 and over): {mean[0] - mean[-1]:+.4f}; the fall from none to the step 0.4 to 0.5: {mean[0] - mean[5]:+.4f}; from that step to nearly full: {mean[5] - mean[-1]:+.4f}')
    print('\nK. METER BY METER: fit A\'s "terminator less away" for high cloud, each meter with 300 passages or more')
    un = T['unit'][ok]; figs = []
    for u in np.unique(un):
        m = un == u
        if m.sum() < 300: continue
        X = np.column_stack([np.ones(m.sum()), at(dict(C=TT['C'][m]), 0, np.zeros(m.sum())), at(dict(C=TT['C'][m]), 0, D[m]), at(dict(C=TT['C'][m]), 0, -D[m])]); b = np.linalg.lstsq(X, y[m], rcond=None)[0]; figs.append(b[2] - b[3])
    figs = np.array(figs); print(f'   meters: {len(figs)}; negative: {int((figs < 0).sum())} ({100 * np.mean(figs < 0):.1f} in 100); the middle {np.median(figs):+.3f}; quarter points {np.percentile(figs, 25):+.3f} and {np.percentile(figs, 75):+.3f}; the least negative {figs.max():+.3f}')
    print('\nL. THE SCATTER: ', end='')
    X = np.column_stack([np.ones(len(y)), at(TT, 0, np.zeros(len(y))), at(TT, 0, D), at(TT, 0, -D)]); b = np.linalg.lstsq(X, y, rcond=None)[0]; p = X @ b
    print(f'the anomalies have a spread of {y.std():.3f} degree; what fit A says of them has {p.std():.3f}; that is {100 * p.var() / y.var():.1f} in 100 of the variance')
def others(T, first=None):
    """M. fit A on the meters that the first sheet did not have (their names are read from the first sheet's own tables)"""
    first = set(r[1] for r in SC.sample.table()) if first is None else first; m = T['ok'] & ~np.isin(T['unit'], sorted(first)); k = T['ok'] & np.isin(T['unit'], sorted(first))
    print(f'\nM. THE METERS THE FIRST SHEET DID NOT HAVE ({len(set(T["unit"][m]))} meters, {int(m.sum())} passages) and the ones it had in later years ({len(set(T["unit"][k]))} meters, {int(k.sum())} passages): fit A on each lot alone')
    for lab, mm in (('not in the first sheet', m), ('in the first sheet, in later years', k)):
        if mm.sum() < 1000: print(f'   {lab}: too few passages'); continue
        b, B = SC.trio(T, mm); print(f'   {lab}: ' + line('terminator', b[1], B[:, 1]) + '; ' + line('away', b[2], B[:, 2]) + '; ' + line('TERMINATOR LESS AWAY', b[1] - b[2], B[:, 1] - B[:, 2]))
if __name__ == '__main__':
    if sys.argv[1] == 'trial':
        T = SC.load('shifted'); T['unit'] = np.array([r[1] for r in SC.sample.table()]); title = 'TRIAL of parts I to L on the first sheet\'s trial pairing (cloud five years earlier)'
        if len(sys.argv) > 2:
            Bp = float(sys.argv[2]); ok = T['ok']; T['y'] = T['y'].copy(); T['y'][ok] = np.clip(T['y'][ok] + Bp * at(dict(C=T['C'][ok]), 0, T['depth'][ok]), -0.3, 0.3); title += f', with {Bp:+.3f} put in at the terminator'
        print(title); more(T)
    else:
        T = load2(); SC.LAGDIR = '/home/agent1/horizon2/out/'
        SC.show(T, 'THE RESERVE: passages of 2016 to 2023, the cloud of each passage\'s own hour ("the sixteen in hand" are here the sixteen meters of the dawn piece, "the new meters" the others)'); SC.show_sat(T); SC.show_lag(T, 'real'); more(T); others(T)
