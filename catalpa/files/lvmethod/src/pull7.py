# pull7.py (13 December 2026, a look after everything): could a different distance, place or mass of the planet bring exact
# gravity's circular pull to his printed column cm? A scan of the distance (6 au nearer to 8 further, by halves) and of the
# place in 1800 (30 degrees either way, by twos), with the mass as he has it and with the mass free.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pull import *
if __name__ == '__main__':
    set_truth_real(); S = his_watch('main'); prepare(S); n, X, K, P = load(); G, nobs, yrs = groups(n); lines = []
    def out(s=''): print(s, flush=True); lines.append(s)
    mean = lambda v: np.array([float((v[g] * nobs[g]).sum() / nobs[g].sum()) for g in G]); Q, _ = np.linalg.qr(X); pj = lambda v: v - Q @ (Q.T @ v); rms = lambda v: float(np.sqrt((v ** 2).mean()))
    p = np.radians(-(5028.796195 * (-2.0) + 1.1054348 * 4.0) / 3600.0); M1 = 1e-4 * GMALL[0] / GMN; A_U = 19.18273
    out("His column cm less exact gravity's circular pull, root mean square at his 33 dates with Uranus's four corrections out (seconds, for one unit of his mass): as his distance and place stand; at the best distance and place of the scan; and the same with the mass free")
    for k in range(1, 7):
        g_, b_ = GB[k]; a = A_U / (0.51 + 0.02 * g_); lam0 = np.radians(252.0 + 18.0 * b_) + p; hc = pj(P[k][:, 0]); res = []
        for da in np.arange(-6.0, 8.01, 0.5):
            for dl in np.arange(-30, 30.1, 2.0):
                x0 = pj(mean(raw_b(S, a + da, 0.0, 0.0, lam0 + np.radians(dl), M1))); s = float(x0 @ hc) / float(x0 @ x0); res.append((rms(hc - x0), da, dl, s, rms(hc - s * x0)))
        r0 = [r for r in res if r[1] == 0 and r[2] == 0][0]; b1 = min(res); b2 = min(res, key=lambda r: r[4])
        out(f'  pair {k} (distance {a:.2f}): his column {rms(hc):.1f}; as it stands {r0[0]:.2f} (mass free, {r0[3]:.2f} of his: {r0[4]:.2f}); best of the scan: {b1[1]:+.1f} au, {b1[2]:+.0f} degrees: {b1[0]:.2f}; with the mass free: {b2[1]:+.1f} au, {b2[2]:+.0f} degrees, {b2[3]:.2f} of his mass: {b2[4]:.2f}')
    open(H('~/lvmethod/out/pull7.out'), 'w').write('\n'.join(lines) + '\n')
