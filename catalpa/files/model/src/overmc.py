# One check with light of every order: a thin cloud over the meter (the settings' strip 0, optical depth 0.2), by the
# Monte Carlo model (tw3.zenith), which follows a photon through as many scatterings as it has. The direct sums stop
# at two scatterings and so lose the light that a cloud scatters forward after it has been scattered twice already.
# The same photons with the cloud and without; many batches, so that the spread of the batches gives the uncertainty.
#   overmc.py LAM DEPTH BATCHES [WORKERS]   (each batch 100,000 photons)
import sys, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/agent1/cloudmodel/src'); import tw3
M = tw3.M; N = 100000
def job(a):
    lam, dep, seed = a; atm = M.atmosphere(lam); c = tw3.cloud(-0.5, 0.5, 8.0, 11.0, 0.2, half=1.5, g=0.8)
    L0 = tw3.zenith(atm, dep, None, N=N, seed=seed); L1 = tw3.zenith(atm, dep, c, N=N, seed=seed); return L0.sum() / N, L1.sum() / N, L0[1] / N, L0[2] / N
if __name__ == '__main__':
    lam, dep, nb = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); W = int(sys.argv[4]) if len(sys.argv) > 4 else 8; t0 = time.time()
    with Pool(W) as pool: R = np.array(pool.map(job, [(lam, dep, 1000 + i) for i in range(nb)], chunksize=1))
    c0, c1 = R[:, 0], R[:, 1]; d = (c1 - c0) / c0.mean(); se = d.std() / np.sqrt(nb)
    # the batches' spread is heavy-tailed: also the middle half of batches, and the result with the two most extreme batches left out
    o = np.argsort(d); dd = d[o][1:-1]
    print(f'{lam:.0f} nm, Sun {dep} down, thin cloud over the meter, {nb} batches of {N} photons ({time.time() - t0:.0f} s): the twilight changes by {100 * d.mean():+.1f} in 100 (+- {100 * se:.1f}); without the two most extreme batches {100 * dd.mean():+.1f} (+- {100 * dd.std() / np.sqrt(len(dd)):.1f}); middle half of batches {100 * np.percentile(d, 25):+.1f} to {100 * np.percentile(d, 75):+.1f}; clear twilight {c0.mean():.4e} (batches spread {100 * c0.std() / c0.mean():.0f} in 100), of it scattered once {100 * R[:, 2].mean() / c0.mean():.0f} in 100, twice {100 * R[:, 3].mean() / c0.mean():.0f}')
