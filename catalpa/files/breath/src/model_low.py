# FOUND AFTER the scoring; not part of the sealed sheet. A question put to the same twilight model: does it matter how
# high the extra ozone sits? Day-to-day changes of the ozone column come mostly from the lowest stratosphere, while
# the model's figure (-0.116 degree per 100 DU) was got by scaling the whole profile. Here 50 DU are added to a
# 300 DU atmosphere as a layer 3 km thick at 11, 16 or 22 km, or spread as the profile itself, at a Sun depth of 5.2
# degrees, and the dimming of the zenith in the meters' band is printed for each.
#   model_low.py NPHOTONS NPROC
import sys, time, importlib.util
import numpy as np
from multiprocessing import Pool
spec = importlib.util.spec_from_file_location('twimc', '/home/agent1/night/model/twimc.py'); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
LAMS = [425, 475, 525, 575, 625, 675, 725]
SUN = {425: 1.70, 475: 2.00, 525: 1.90, 575: 1.84, 625: 1.67, 675: 1.52, 725: 1.36}
RESP = {425: 0.32, 475: 0.50, 525: 0.65, 575: 0.78, 625: 0.89, 675: 0.97, 725: 1.00}
DEP = 5.2; CASES = [('300 DU', None), ('+50 DU spread as the profile', 'all'), ('+50 DU at 22 km', 22.0), ('+50 DU at 16 km', 16.0), ('+50 DU at 11 km', 11.0)]
def job(a):
    lam, case, N, seed = a; nm, z0 = CASES[case]
    atm = M.atmosphere(float(lam), o3_du=350.0 if z0 == 'all' else 300.0)
    if isinstance(z0, float):
        z = M.ZC; p = np.exp(-0.5 * ((z - z0) / (3.0 / 2.3548)) ** 2); p = p / (np.sum(p) * 0.25)
        atm['ext'] = atm['ext'] + np.interp(lam, M.O3_NM, M.O3_CS) * 50.0 * 2.687e16 * p            # absorption only
    L1, zs, c = M.single(atm, DEP); nb = max(1, N // 20000); sums = []
    for b in range(nb):
        L, L2 = M.multiple(atm, DEP, N=20000, seed=seed * 1000 + b); sums.append(L[2:].sum() / 20000)
    return (lam, case), (float(L1), float(np.mean(sums)), float(np.std(sums) / np.sqrt(len(sums))))
if __name__ == '__main__':
    N, NP = int(sys.argv[1]), int(sys.argv[2]); t0 = time.time()
    with Pool(NP) as p: R = dict(p.map(job, [(l, c, N, 11) for l in LAMS for c in range(len(CASES))], chunksize=1))
    w = np.array([SUN[l] * RESP[l] for l in LAMS]); print(f'{len(R)} cases, {N} photons each, {time.time() - t0:.0f} s; Sun {DEP} degrees down')
    def band(c): return float((w * np.array([R[(l, c)][0] + R[(l, c)][1] for l in LAMS])).sum()), float(np.sqrt(((w * np.array([R[(l, c)][2] for l in LAMS])) ** 2).sum()))
    b0, e0 = band(0)
    for c in range(1, len(CASES)):
        b, e = band(c); dm = -2.5 * np.log10(b / b0); er = 2.5 / np.log(10) * np.hypot(e / b, e0 / b0)
        print(f'{CASES[c][0]:30s}: dimmer by {dm:+.4f} magnitude (+- {er:.4f}); per 100 DU {2 * dm:+.3f}; as a share of the spread case {dm / (-2.5 * np.log10(band(1)[0] / b0)):.2f}')
