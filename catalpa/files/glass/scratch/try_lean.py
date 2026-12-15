# try_lean.py: on the SHIFTED worlds only (the glass of another year), the mean of LONG less SHORT and MIDDLE less SHORT under several choices of strata. No unshifted pairing.
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, numpy as np, multiprocessing as mp
sys.path.insert(0, os.path.expanduser('~/glass/src'))
import glass as G
V = G.V; DATA = SEL = WM = WY = None
def strata(R, kind):
    dc = G.dry_class(R); h3 = (R['t'] % 1440) // 180; h1 = (R['t'] % 1440) // 60; am = R['s'] * 12 + R['month']
    fine = np.clip(np.where(R['dry'] < 1440, R['dry'] // 60, np.where(R['dry'] < 4320, 24 + (R['dry'] - 1440) // 360, 32 + np.minimum((R['dry'] - 4320) // 1440, 5))), 0, 40)
    return {'airfield, month, dry8 (the sheet)': am * 8 + dc, 'airfield, month only': am, 'airfield, month, dry8, quarter of day': (am * 8 + dc) * 4 + R['dayq'], 'month, dry8, 3-hour block': (R['month'] * 8 + dc) * 8 + h3,
            'month, dry8, hour': (R['month'] * 8 + dc) * 24 + h1, 'month, fine dry': R['month'] * 41 + fine, 'month, fine dry, 3-hour block': (R['month'] * 41 + fine) * 8 + h3, 'month, dry8': R['month'] * 8 + dc,
            'half-year, fine dry, hour': (R['half'] * 41 + fine) * 24 + h1}[kind]
KINDS = ['airfield, month only', 'airfield, month, dry8 (the sheet)', 'month, dry8', 'airfield, month, dry8, quarter of day', 'month, dry8, 3-hour block', 'month, dry8, hour', 'month, fine dry', 'month, fine dry, 3-hour block', 'half-year, fine dry, hour']
def one(job):
    k, off = job; R = G.rows(DATA, *SEL, shift=(365 * k + off) * G.DAY); c = G.classes(R); o = {}
    for kind in KINDS:
        st = strata(R, kind)
        for nm, a, b in (('LS', c['L'], c['S']), ('MS', c['M'], c['S']), ('LM', c['L'], c['M']), ('FN', c['G'], c['N'])): o[kind, nm] = V.diff(R, st, a, b, R['w24'], WM, WY)['v']
    # the hour of the onset by class, and the mean w24 by hour of onset (all cases): the tide's fingerprint
    o['hours'] = [np.bincount(((R['t'][c[x]] % 1440) // 180).astype(int), minlength=8) for x in ('S', 'M', 'L', 'N')]
    return o
if __name__ == '__main__':
    out = lambda s: print(s, flush=True)
    DATA = G.load_cache(out); SEL = G.E.select(DATA); WM = G.weights_months(2); WY = G.weights_years(2)
    with mp.get_context('fork').Pool(4) as pool: res = pool.map(one, G.SHIFTS, chunksize=1)
    out('Means over the 60 shifted worlds (nothing planted) of the difference of wet hours, by the strata used; then the spread across worlds')
    for kind in KINDS: out(f"   {kind:42s} " + '  '.join(f"{nm} {np.nanmean([o[kind, nm] for o in res]):+.3f} ({np.nanstd([o[kind, nm] for o in res]):.3f})" for nm in ('LS', 'MS', 'LM', 'FN')))
    H = np.sum([np.array(o['hours']) for o in res], axis=0).astype(float)
    out('The share of each class\'s cases (all worlds together) by 3-hour block of the onset, 00 to 21 h UT: ')
    for x, row in zip(('SHORT', 'MIDDLE', 'LONG', 'NOT FALLING'), H): out(f"   {x:12s} " + ' '.join(f"{100 * v / row.sum():5.1f}" for v in row))
