# How steady is the model's answer? Batches of photons, the clear sky and one cloud strip with the same photons.
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent1/cloudmodel/src'); import tw3
M = tw3.M; NB = 8; N = 50000
for lam in (475.0, 650.0):
    atm = M.atmosphere(lam)
    for dep in (5.0, 7.0):
        t0 = time.time(); clear = []; far = []; near = []; over = []
        cf = tw3.cloud(dep - 0.5, dep + 0.5, 8.0, 11.0, 2.0); cn = tw3.cloud(1.5, 2.5, 8.0, 11.0, 2.0); co = tw3.cloud(-0.5, 0.5, 8.0, 11.0, 0.2)
        for b in range(NB):
            L0 = tw3.zenith(atm, dep, None, N=N, seed=100 + b); clear.append(L0.sum() / N)
            far.append(tw3.zenith(atm, dep, cf, N=N, seed=100 + b).sum() / N); near.append(tw3.zenith(atm, dep, cn, N=N, seed=100 + b).sum() / N); over.append(tw3.zenith(atm, dep, co, N=N, seed=100 + b).sum() / N)
        clear, far, near, over = map(np.array, (clear, far, near, over)); se = lambda x: np.std(x) / np.sqrt(NB)
        print(f'{lam:.0f} nm, Sun {dep} down, {NB} batches of {N}: clear {clear.mean():.4e} (batches spread {100 * np.std(clear) / clear.mean():.1f} in 100); a strip at the terminator (tau 2): {100 * (far.sum() / clear.sum() - 1):+.1f} in 100 (+- {100 * se((far - clear) / clear.mean()):.1f}); a strip 2 degrees out (tau 2): {100 * (near.sum() / clear.sum() - 1):+.1f} (+- {100 * se((near - clear) / clear.mean()):.1f}); a thin strip over the meter (tau 0.2): {100 * (over.sum() / clear.sum() - 1):+.1f} (+- {100 * se((over - clear) / clear.mean()):.1f}); {time.time() - t0:.0f} s', flush=True)
