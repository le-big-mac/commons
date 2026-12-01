# Is the model with a cloud right where it can be checked against the model without one?
#   V1: no cloud: tw3.zenith against twimc.multiple (other random numbers, so they agree only within their scatter)
#   V2: a cloud of no optical depth changes nothing, photon for photon
#   V3: a cloud layer over the whole Earth: tw3 against twimc with the same layer written into its one-dimensional air
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent1/cloudmodel/src'); import tw3
M = tw3.M; N = 60000
for lam in (475.0, 650.0):
    atm = M.atmosphere(lam)
    for dep in (5.0, 7.0):
        t0 = time.time(); L3 = tw3.zenith(atm, dep, None, N=N, seed=5); L1, L2 = M.multiple(atm, dep, N=N, seed=6, orders=30); sd = np.sqrt(max(L2.sum() / N - (L1.sum() / N) ** 2, 0) / N) if False else None
        reps = [M.multiple(atm, dep, N=N // 4, seed=10 + i, orders=30)[0].sum() / (N // 4) for i in range(4)]
        print(f'V1 {lam:.0f} nm, Sun {dep} down: tw3 {L3.sum() / N:.4e} (once {L3[1] / N:.4e}); twimc {L1.sum() / N:.4e} (once {L1[1] / N:.4e}); four smaller twimc runs spread {np.std(reps) / np.mean(reps) * 100:.1f} in 100; {time.time() - t0:.0f} s', flush=True)
        c0 = tw3.cloud(-90, 90, 8.0, 11.0, 0.0, half=90); L0 = tw3.zenith(atm, dep, c0, N=N, seed=5); print(f'   V2 a cloud of no optical depth: differs from none by {abs(L0 - L3).max() / L3.sum():.1e} of the whole')
        for tau in (0.3, 2.0):
            call = tw3.cloud(-90, 90, 8.0, 11.0, tau, half=90); Lc = tw3.zenith(atm, dep, call, N=N, seed=5)
            a1 = dict(atm); prof = np.where((M.ZC >= 8.0) & (M.ZC <= 11.0), tau / 3.0, 0.0); a1['comps'] = atm['comps'] + [dict(sca=prof, g=0.8)]; a1['ext'] = atm['ext'] + prof; a1['sca'] = atm['sca'] + prof
            Ld = [M.multiple(a1, dep, N=N // 2, seed=20 + i, orders=30)[0].sum() / (N // 2) for i in range(2)]
            print(f'   V3 a layer over the whole Earth, 8 to 11 km, optical depth {tau}: tw3 {Lc.sum() / N:.4e} ({Lc.sum() / L3.sum():.3f} of the clear sky); twimc with the layer in its air {np.mean(Ld):.4e} ({np.mean(Ld) / (L1.sum() / N):.3f} of its clear sky; two runs {Ld[0]:.4e}, {Ld[1]:.4e})', flush=True)
