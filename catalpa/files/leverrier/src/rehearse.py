# rehearse.py: BEFORE the sheet. A faultless watch at Le Verrier's dates and weights, in geocentric longitude: where
# do exact sums put the planet with each belief, and how far do made-up errors of the assumed sizes scatter them?
# His figures are not read here (his_watch is called without them).
#   rehearse.py KIND NDRAW OUT
import numpy as np, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from watch import *
from multiprocessing import Pool
S = None
def work(args):
    k, fam = args
    v = S.yt if k < 0 else S.yt + S.proj(noise(k)[S.slots])
    r = search(S, v, fam, None if k >= 0 else 12); x = r['x']
    return k, fam, angdiff(r['pred'], S.true_pred), r['chi2'], x[0], x[1], x[4]
if __name__ == '__main__':
    kind, nd, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    set_truth_real(); t0 = time.time()
    S = his_watch(kind); S.load(std_grid()); prepare(S)
    FAMS = ['lv36', 'ad37', 'lv', 'w36c', 'bode', 'truec', 'truee', 'truer', 'free']
    with open(outp, 'w') as f:
        def out(s): f.write(s + '\n'); f.flush()
        out(f'A faultless watch at Le Verrier\'s dates, kind {kind}: {len(S.yrs)} rows ({S.nearly} early), errors from {S.sig.min():.2f} to {S.sig.max():.2f} seconds; chi-square with no planet {float(S.yt @ S.yt):.0f}; the planet on 1 January 1847 at {np.degrees(S.true_pred):.2f}')
        with Pool(16) as pool:
            res0 = pool.map(work, [(-1, fam) for fam in FAMS])
            out('  family   without errors: off      a      e   mass  chi-square')
            for k, fam, off, chi, a, e, m in res0: out(f'  {fam:6s}                 {off:+7.2f}  {a:6.2f}  {e:.3f}  {m:5.2f}  {chi:8.2f}')
            if nd:
                out(f'  {nd} made-up tries (independent errors of the assumed sizes; vectors of seed {NDRAW_SEED}):')
                for fam in ('lv36', 'ad37', 'truee', 'truec', 'free'):
                    res = pool.map(work, [(k, fam) for k in range(nd)]); o = np.array([r[2] for r in res]); a = np.array([r[4] for r in res])
                    out(f'  {fam:6s} middle {np.median(o):+6.2f}, spread {(np.percentile(o, 84) - np.percentile(o, 16)) / 2:.2f}, from {o.min():+.2f} to {o.max():+.2f}; within 5 degrees {int(np.sum(np.abs(o) <= 5))} of {nd}; middle chi-square {np.median([r[3] for r in res]):.1f}' + (f'; distance under 33 au in {int(np.sum(a < 33))}' if fam == 'free' else ''))
        out(f'  {time.time() - t0:.0f} s')
