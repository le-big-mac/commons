# study.py: the runs of the Neptune study.
#   study.py hist OUT           the setting of 1845 (shift 0): main, and three variants
#   study.py luck fwd|back OUT  the schedule moved through the cycle of Uranus and Neptune
# Environment: PLANT="a,e,varpi_deg,lam_deg,mass" puts a planet of my own making in place of the real Neptune
# (elements at J2000; for dry runs); ND_HIST, ND_LUCK, SHIFTS override the sizes (dry runs only).
import numpy as np, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mach import *
from multiprocessing import Pool
SEED = 20261211
S = None
def work(args):
    k, fam, with_truth = args
    z = None if k < 0 else np.random.default_rng([SEED, k]).standard_normal(len(S.yrs))
    try:
        r = search(S, z, fam)
        ct = np.nan
        if with_truth:
            v = S.yt if z is None else S.yt + S.proj(z)
            ct = polish(S, v, S.truth_x, fam)[0]
        x = r['x']
        return (k, np.degrees(r['pred']), angdiff(r['pred'], S.true_pred), r['chi2'], r['chi0'], x[0], x[1], np.degrees(x[2]) % 360, np.degrees(x[3]) % 360, x[4], ct, r['nstart'])
    except Exception as ex:
        sys.stderr.write(f'draw {k} family {fam}: {ex!r}\n')
        return (k,) + (np.nan,) * 11
HEAD = 'label\tshift\tfamily\tdraw\tpred\toff\tchi2\tchi0\ta\te\tvarpi\tlam\tmass\tchi2_from_truth\tnstart\n'
def do(out, label, shift, anc, sigscale, fams, nd, G, pool_n=16):
    global S
    t = time.time()
    S = make_setting(shift, anc, sigscale); S.load(G); prepare(S)
    with Pool(pool_n) as pool:
        for fam in fams:
            wt = fam in ('free', 'truee')
            res = pool.map(work, [(k, fam, wt) for k in range(-1, nd)])
            for r in res:
                out.write(f'{label}\t{shift:g}\t{fam}\t{r[0]}\t' + '\t'.join(f'{x:.4f}' for x in r[1:11]) + f'\t{r[11]}\n')
            out.flush()
    sys.stderr.write(f'{label} shift {shift:g}: true place {np.degrees(S.true_pred):.2f}; {time.time()-t:.0f} s\n')
if __name__ == '__main__':
    if os.environ.get('PLANT'):
        p = [float(x) for x in os.environ['PLANT'].split(',')]; set_truth_planted(*p)
    else:
        set_truth_real()
    G = std_grid()
    mode = sys.argv[1]
    if mode == 'hist':
        nd = int(os.environ.get('ND_HIST', 400))
        with open(sys.argv[2], 'w') as out:
            out.write(HEAD)
            do(out, 'main', 0.0, True, 1.0, ['lv', 'free', 'bode', 'truec', 'truee'], nd, G)
            do(out, 'modern', 0.0, False, 1.0, ['lv', 'free'], nd, G)
            do(out, 'double', 0.0, True, 2.0, ['lv', 'free'], nd, G)
            do(out, 'half', 0.0, True, 0.5, ['lv', 'free'], nd, G)
    elif mode == 'luck':
        nd = int(os.environ.get('ND_LUCK', 100))
        fwd = sys.argv[2] == 'fwd'
        shifts = [float(x) for x in os.environ['SHIFTS'].split(',')] if os.environ.get('SHIFTS') else (np.arange(0, 171, 5.0) if fwd else np.arange(-170, 0, 5.0))
        fams = ['lv', 'free', 'bode', 'truec', 'truee'] if fwd else ['lv', 'bode', 'truec']
        with open(sys.argv[3], 'w') as out:
            out.write(HEAD)
            for sh in shifts:
                do(out, 'luck-' + sys.argv[2], float(sh), True, 1.0, fams, nd, G)
