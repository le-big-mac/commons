# lean.py: the lean of M_verylow in the sixty worlds (-0.09, 2.6 of its standard errors) chased on EIGHTY OTHER shifted worlds (the same years, two and three weeks either way).
# Shifted pairings only: the wind beside the turns of the barometer of another year.
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, numpy as np, multiprocessing as mp
sys.path.insert(0, os.path.expanduser('~/blow/src'))
import blow as Bl
G = Bl.G; SEL = BOT = WD = WM = WY = None
SH = tuple((k, off) for k in list(range(-10, 0)) + list(range(1, 11)) for off in (-21, -14, 14, 21))
def one(job):
    k, off = job; C, used, kept = SEL; R = Bl.events_from(BOT, used, kept, shift=(365 * k + off) * Bl.DAY); O = Bl.about(R, WD, kept); F = Bl.figures(R, O, WM, WY)
    return {n: F[n]['v'] for n in Bl.FIGS} | {'hold_' + n: Bl.hold(F[n]) for n in Bl.FIGS}
if __name__ == '__main__':
    out = lambda s: print(s, flush=True)
    data = G.load_cache(out); SEL = Bl.E.select(data); C, used, kept = SEL; BOT = Bl.find_bottoms(data, kept); CL = Bl.climate(data, used, kept); WD = Bl.winds(Bl.raw_winds(data, kept), kept, CL); WM = Bl.weights_months(400); WY = Bl.weights_years(400)
    assert all((365 * k + off) != 0 for k, off in SH)
    with mp.get_context('fork').Pool(4) as pool: res = pool.map(one, SH, chunksize=1)
    out('Eighty other worlds (365 k days, with two or three weeks added or taken away), nothing planted: the mean of each figure, its spread, the mean over its standard error, and in how many its range holds nought')
    for n in Bl.FIGS: v = np.array([r[n] for r in res]); out(f"   {n:10s} mean {v.mean():+.4f}; spread {v.std():.3f}; mean over its standard error {v.mean() / (v.std() / np.sqrt(len(v))):+.1f}; range holds nought in {sum(r['hold_' + n] for r in res)} of {len(res)}")
