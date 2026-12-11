# study.py: the runs of the Neptune study.
#   study.py hist OUT           the watch of 1845 (shift 0): main, and five variants
#   study.py luck fwd|back OUT  the watch moved through the cycle of Uranus and Neptune
# Environment: PLANT="a,e,varpi_deg,lam_deg,mass" puts a planet of my own making in place of the real Neptune
# (elements at J2000; a mass of 1e-9 is a world with no planet); ND_HIST, ND_LUCK, SHIFTS, FAMS, CORES change the
# sizes (rehearsals only).
import numpy as np, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mach import *
from multiprocessing import Pool
SEED_FWD, SEED_BACK = 20261211, 20261212      # the backward cycle has noise draws of its own
NCHECK = 10                                   # draws on which every sector is refined, as a check on the search
CORES = int(os.environ.get('CORES', 16))
S = None; SEED = SEED_FWD
WITH_TRUTH = ('truec', 'truee', 'truer', 'free')      # families that hold the real orbit (nearly): a start from it is a check
def work(args):
    k, fam, K = args
    z = None if k < 0 else np.random.default_rng([SEED, k]).standard_normal(NSLOT)
    try:
        v = data_vector(S, z)
        r = search(S, v, fam, K)
        ct = polish(S, v, S.truth_x, fam)[0] if fam in WITH_TRUTH else np.nan
        call = np.nan
        if 0 <= k < NCHECK and r['nstart'] < 12 and K is None:
            call = search(S, v, fam, 12)['chi2']
        x = r['x']
        return (k, np.degrees(r['pred']), angdiff(r['pred'], S.true_pred), r['chi2'], r['chi0'], x[0], x[1], np.degrees(x[2]) % 360,
                np.degrees(x[3]) % 360, x[4], ct, call, r['nstart'], r['nfev'], r['status'], 0)
    except Exception as ex:
        sys.stderr.write(f'draw {k} family {fam}: {ex!r}\n')
        return (k,) + (np.nan,) * 11 + (0, 0, 0, 1)
HEAD = 'label\tshift\tfamily\tdraw\tpred\toff\tchi2\tchi0\ta\te\tvarpi\tlam\tmass\tchi2_from_truth\tchi2_all_sectors\tnstart\tnfev\tstatus\tfailed\n'
def family_rows(pool, fam, nd):
    res = pool.map(work, [(k, fam, None) for k in range(-1, nd)])
    chk = [(r[3], r[11]) for r in res if 0 <= r[0] < NCHECK and not np.isnan(r[11])]
    nmiss = sum(1 for c, call in chk if call < c - 0.5)
    if nmiss >= 2:       # the six starts missed a lower hollow in two or more of the ten checked draws: every sector, every draw
        sys.stderr.write(f'  family {fam}: {nmiss} of {len(chk)} checked draws end lower from all sectors; redone with all sectors\n')
        res = pool.map(work, [(k, fam, 12) for k in range(-1, nd)])
    return res
def write(out, label, shift, fam, res):
    for r in res:
        out.write(f'{label}\t{shift:g}\t{fam}\t{r[0]}\t' + '\t'.join(f'{x:.4f}' for x in r[1:12]) + f'\t{r[12]}\t{r[13]}\t{r[14]}\t{r[15]}\n')
    out.flush()
def do(out, label, shift, kind, fams, nd, G, scales=((1.0, None, None),)):
    """scales: (factor on every error, label for it, its families); the first is the setting itself."""
    global S
    t = time.time()
    S = make_setting(shift, kind); S.load(G, procs=CORES); prepare(S)
    for k, lab, fs in scales:
        rescale(S, k)
        with Pool(CORES) as pool:
            for fam in (fs or fams):
                write(out, lab or label, shift, fam, family_rows(pool, fam, nd))
    sys.stderr.write(f'{label} shift {shift:g}: true place {np.degrees(S.true_pred):.2f}; {time.time()-t:.0f} s\n')
ALL = ['lv36', 'ad37', 'lv', 'w36c', 'bode', 'truec', 'truee', 'truer', 'free']
THEIRS = ['lv36', 'ad37', 'lv', 'truee']
if __name__ == '__main__':
    if os.environ.get('PLANT'):
        set_truth_planted(*[float(x) for x in os.environ['PLANT'].split(',')])
    else:
        set_truth_real()
    G = std_grid()
    fams_env = os.environ['FAMS'].split(',') if os.environ.get('FAMS') else None
    mode = sys.argv[1]
    if mode == 'hist':
        nd = int(os.environ.get('ND_HIST', 400))
        with open(sys.argv[2], 'w') as out:
            out.write(HEAD)
            do(out, 'main', 0.0, 'adams', fams_env or ALL, nd, G, scales=((1.0, None, None), (2.0, 'double', fams_env or THEIRS), (0.5, 'half', fams_env or THEIRS)))
            do(out, 'f1690', 0.0, 'f1690', fams_env or THEIRS, nd, G)
            do(out, 'modern', 0.0, 'modern', fams_env or THEIRS, nd, G)
            do(out, 'rich', 0.0, 'rich', fams_env or (THEIRS + ['truec']), nd, G)
    elif mode == 'luck':
        nd = int(os.environ.get('ND_LUCK', 100))
        fwd = sys.argv[2] == 'fwd'
        SEED = SEED_FWD if fwd else SEED_BACK
        shifts = [float(x) for x in os.environ['SHIFTS'].split(',')] if os.environ.get('SHIFTS') else (np.arange(0, 171, 5.0) if fwd else np.arange(-170, 0, 5.0))
        fams = fams_env or (ALL if fwd else ['lv36', 'w36c', 'truec'])
        with open(sys.argv[3], 'w') as out:
            out.write(HEAD)
            for sh in shifts:
                do(out, 'luck-' + sys.argv[2], float(sh), 'adams', fams, nd, G)
