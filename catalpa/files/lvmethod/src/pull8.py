# pull8.py (13 December 2026, a look after everything): at his own stated solution, his theory's figure for the unseen
# planet's pull at each of his 33 dates (his pages 223 to 225, carried to his solution by the second-degree surface through
# his six pairs) beside exact gravity's pull of that same planet (his printed elements and mass, by the integrator), and
# beside exact gravity's taken to the first power of the planet's eccentricity. Each with what Uranus's four corrections
# can absorb taken out.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pull import *
from chain3 import quad6, val, SYS
if __name__ == '__main__':
    set_truth_real(); S = his_watch('main'); prepare(S); n, X, K, P = load(); G, nobs, yrs = groups(n); lines = []
    def out(s=''): print(s, flush=True); lines.append(s)
    mean = lambda v: np.array([float((v[g] * nobs[g]).sum() / nobs[g].sum()) for g in G]); yr33 = mean(yrs); Q, _ = np.linalg.qr(X); pj = lambda v: v - Q @ (Q.T @ v); rms = lambda v: float(np.sqrt((v ** 2).mean()))
    p = np.radians(-(5028.796195 * (-2.0) + 1.1054348 * 4.0) / 3600.0); M1 = 1e-4 * GMALL[0] / GMN; A_U = 19.18273; hstep = 0.02
    m, g, b = 1.072714, 1.02925, -0.65030; hh, ll = -0.10437, 0.02621; a = A_U / (0.51 + 0.02 * g); lam = np.radians(252.0 + 18.0 * b) + p; e = float(np.hypot(hh, ll)); w = float(np.arctan2(hh, ll)) + p
    col = lambda c: np.array([val(quad6({k: P[k][i, c] for k in SYS}), g, b) for i in range(33)]); cm, ch, cl = col(0), col(1), col(2); his = m * (cm + hh * ch + ll * cl)
    exact = mean(raw_b(S, a, e, w, lam, m * M1)); x0 = mean(raw_b(S, a, 0.0, 0.0, lam, m * M1)); gx = mean((raw_b(S, a, hstep, 0.0, lam, m * M1) - raw_b(S, a, hstep, np.pi, lam, m * M1)) / (2 * hstep)); gy = mean((raw_b(S, a, hstep, np.pi / 2, lam, m * M1) - raw_b(S, a, hstep, -np.pi / 2, lam, m * M1)) / (2 * hstep))
    first = x0 + e * (np.cos(w) * gx + np.sin(w) * gy); hc, hs = m * cm, m * (hh * ch + ll * cl); fs = e * (np.cos(w) * gx + np.sin(w) * gy)
    out(f"At his stated solution (distance {a:.3f}, eccentricity {e:.5f}, mass {m * M1:.2f} Neptunes), the unseen planet's pull on Uranus's geocentric longitude at his 33 dates, seconds of arc, what Uranus's four corrections can absorb taken out; root mean square over the 33, and over the 26 modern groups alone:")
    two = lambda v: f'{rms(pj(v)):5.1f} (modern {rms(pj(v)[7:]):4.1f})'
    out(f'  his theory\'s figure: {two(his)}; its circle part {two(hc)}; its part with the planet\'s eccentricity {two(hs)}')
    out(f'  exact gravity for the same planet: {two(exact)}; taken to the first power of the eccentricity: {two(first)} (the circle part {two(x0)}; the part with the eccentricity {two(fs)})')
    out(f'  his figure less exact gravity: {two(his - exact)}')
    out(f'  his figure less the exact first-power pull: {two(his - first)}; of that, the circle parts differ by {two(hc - x0)} and the parts with the eccentricity by {two(hs - fs)}')
    out(f'  the exact first-power pull less exact gravity (what lies beyond the first power of the eccentricity): {two(first - exact)}')
    out('  date by date (year; his figure, exact gravity, his less exact; all with the corrections out): ' + '; '.join(f'{yr33[i]:.0f}: {pj(his)[i]:+.1f} {pj(exact)[i]:+.1f} {pj(his - exact)[i]:+.1f}' for i in range(33)))
    open(H('~/lvmethod/out/pull8.out'), 'w').write('\n'.join(lines) + '\n')
