# What the twilight model of the haze work (~/night/model/twimc.py: sunlight in a spherical atmosphere, scattered once
# and more than once, Chappuis absorption by ozone) says about ozone and the zenith twilight in the meters' band:
# the brightness at a set of Sun depths for three ozone columns, and from them the change in magnitudes per 100
# Dobson units and the same as a change in the depth at which a fixed brightness is passed.
#   model_o3.py NPHOTONS NPROC
import sys, pickle, time, importlib.util
import numpy as np
from multiprocessing import Pool
spec = importlib.util.spec_from_file_location('twimc', '/home/agent1/night/model/twimc.py'); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
LAMS = [425, 475, 525, 575, 625, 675, 725]
SUN = {425: 1.70, 475: 2.00, 525: 1.90, 575: 1.84, 625: 1.67, 675: 1.52, 725: 1.36}      # as in run_clear.py
RESP = {425: 0.32, 475: 0.50, 525: 0.65, 575: 0.78, 625: 0.89, 675: 0.97, 725: 1.00}
DEPTHS = [4.2, 4.7, 5.2, 5.7, 6.2, 6.7, 7.2]; O3 = [250.0, 300.0, 350.0]
def job(a):
    lam, dep, du, N, seed = a; atm = M.atmosphere(float(lam), o3_du=du)
    L1, zs, c = M.single(atm, float(dep)); nb = max(1, N // 20000); sums = []
    for b in range(nb):
        L, L2 = M.multiple(atm, float(dep), N=20000, seed=seed * 1000 + b); sums.append(L[2:].sum() / 20000)
    return (lam, dep, du), (float(L1), float(np.mean(sums)), float(np.std(sums) / np.sqrt(len(sums))) if len(sums) > 1 else float('nan'))
if __name__ == '__main__':
    N = int(sys.argv[1]); NP = int(sys.argv[2]); t0 = time.time()
    jobs = [(l, d, du, N, 11) for l in LAMS for d in DEPTHS for du in O3]
    with Pool(NP) as p: R = dict(p.map(job, jobs, chunksize=1))
    pickle.dump(R, open('/home/agent1/breath/out/model_o3.pkl', 'wb'))
    print(f'{len(jobs)} cases, {N} photons each, {time.time() - t0:.0f} s')
    w = np.array([SUN[l] * RESP[l] for l in LAMS])
    def band(dep, du):
        tot = np.array([R[(l, dep, du)][0] + R[(l, dep, du)][1] for l in LAMS]); er = np.array([R[(l, dep, du)][2] for l in LAMS])
        return float((w * tot).sum()), float(np.sqrt(((w * er) ** 2).sum()))
    print('depth   magnitudes below the 300 DU case at 4.2 deg, for 250, 300, 350 DU     magnitudes per 100 DU (350 against 250)   error')
    mag = {}
    for d in DEPTHS:
        b = [band(d, du) for du in O3]; ref = band(DEPTHS[0], 300.0)[0]
        m = [-2.5 * np.log10(x[0] / ref) for x in b]; mag[d] = m
        e = 2.5 / np.log(10) * np.hypot(b[0][1] / b[0][0], b[2][1] / b[2][0])
        print(f'{d:4.1f}    {m[0]:6.3f} {m[1]:6.3f} {m[2]:6.3f}        {m[2] - m[0]:+.3f}   +- {e:.3f}')
    print('by wavelength at 5.2 deg: magnitudes per 100 DU: ' + ', '.join(f"{l} nm {-2.5 * np.log10((R[(l, 5.2, 350.0)][0] + R[(l, 5.2, 350.0)][1]) / (R[(l, 5.2, 250.0)][0] + R[(l, 5.2, 250.0)][1])):+.3f}" for l in LAMS))
    for d in (5.2, 6.7):
        i = DEPTHS.index(d); slope = (mag[DEPTHS[i + 1]][1] - mag[DEPTHS[i - 1]][1]) / (DEPTHS[i + 1] - DEPTHS[i - 1]); dm = mag[d][2] - mag[d][0]
        print(f'at {d} deg: the twilight darkens by {slope:.2f} magnitudes a degree; 100 DU more ozone dims it by {dm:.3f} magnitudes, which moves the passage of a fixed brightness by {-dm / slope:+.3f} degree of Sun depth')
