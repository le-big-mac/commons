# t_jplwatch.py: a watch drawn from OUTSIDE my own model (a fresh reader's point: the faultless watch is made by the
# same programs that then fit it, so a fault in the new geocentric layer or in my model of the sky would cancel in
# every dry run). Here the "observed" places are JPL's own (ephemeris DE441: Uranus as seen from the Earth's centre
# at 12 h of each of the 115 dates, straight lines, ecliptic of J2000); the "computed" ones are my theory without
# Neptune, as always. The estimator must give on this watch what it gives on my own faultless one.
import numpy as np, sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from watch import *
from multiprocessing import Pool
S = None
def one(args):
    fam, v = args; r = search(S, v, fam, 12); return fam, angdiff(r['pred'], S.true_pred), r['chi2'], r['x'][0], r['x'][4]
if __name__ == '__main__':
    set_truth_real(); S = his_watch('main')
    U = []
    for f in sorted(glob.glob(os.path.expanduser('~/leverrier/jpl/uranus-*.txt')), key=lambda p: int(p.split('-')[-1].split('.')[0])):
        t = open(f).read(); assert 'GEOMETRIC cartesian states' in t and 'Uranus Barycenter (7)' in t and 'Earth (399)' in t
        for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().splitlines():
            p = [x.strip() for x in l.split(',')]; U.append((float(p[0]), float(p[2]), float(p[3])))
    U = np.array(U); assert len(U) == 115 and np.allclose(U[:, 0], [r['jd'] for r in S.rows])
    lon_jpl = np.arctan2(U[:, 2], U[:, 1])
    # my own true longitude at the same dates: the theory's (S.y is true less theory, in seconds) put back
    gm, St = mach.truth_states(S.yrs); E = earth_of(S.times)
    lon_mine = np.arctan2(St[:, 3, 1] - St[:, 0, 1] - E[:, 1], St[:, 3, 0] - St[:, 0, 0] - E[:, 0])
    d = ((lon_jpl - lon_mine + np.pi) % (2 * np.pi) - np.pi) * AS
    print(f'JPL\'s Uranus as seen from the Earth less my own integration\'s, at the 115 dates: from {d.min():+.3f} to {d.max():+.3f} seconds of arc, root mean square {np.sqrt((d**2).mean()):.3f}')
    y = S.y + d                                    # JPL's places less my theory without Neptune
    S.load(std_grid()); prepare(S); v = S.proj(S.w * y)
    print(f'chi-square with no planet: the JPL-drawn watch {float(v @ v):.0f}; my faultless watch {float(S.yt @ S.yt):.0f}')
    FAMS = ['lv36', 'ad37', 'lv', 'truec', 'truee', 'free']
    with Pool(12) as pool: A = {r[0]: r for r in pool.map(one, [(f, v) for f in FAMS])}; B = {r[0]: r for r in pool.map(one, [(f, S.yt) for f in FAMS])}
    print('  family   the JPL-drawn watch: off  chi-square      a   mass | my faultless watch: off  chi-square      a   mass')
    for f in FAMS: print(f'  {f:6s}                  {A[f][1]:+7.2f}  {A[f][2]:8.2f}  {A[f][3]:6.2f}  {A[f][4]:5.2f} |             {B[f][1]:+7.2f}  {B[f][2]:8.2f}  {B[f][3]:6.2f}  {B[f][4]:5.2f}')
    print(f'largest difference of off between the two: {max(abs(A[f][1] - B[f][1]) for f in FAMS):.2f} degree')
