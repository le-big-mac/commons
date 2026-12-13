# pull.py (13 December 2026, a look after everything; nothing predicted): Le Verrier's own figures for the unseen planet's
# pull on Uranus (his pages 223 to 225: for six assumed pairs of the planet's distance and place, at his 33 dates, the pull
# on the geocentric longitude as  cm*m' + ch*m'h' + cl*m'l') beside exact gravity's for the same planet: the exact pull of
# a circular planet of the same distance, place and mass (by the integrator), and its exact slopes in e cos(perihelion)
# and e sin(perihelion) at a circle. Both with whatever Uranus's own four corrections can absorb taken out (his A, B, C, D
# of page 222), since the two reckonings need not share their constants.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from first import *
from chain1 import load, GB
import machg, mach, dates78
H = os.path.expanduser
def raw(S, a, e, w, lam, m):
    """Uranus's geocentric longitude with the planet less without, seconds of arc, at the 115 dates (nothing taken out)."""
    mu = S.gm4[0] + m * GMN; stt = kepler_state(mu, np.array([a]), np.array([e]), np.array([w]), np.array([lam]), S.t0, S.t0)[0]; tr = np.ascontiguousarray(np.concatenate([[m * GMN], stt]), float)
    machg._libg.integrate(4, machg._ptr(S._gm), machg._ptr(S._st), S.t0, len(S._tt), machg._ptr(S._tt), machg._ptr(S._ea), machg._ptr(tr), mach.HTRIAL, 3, 0, machg._ptr(S._out))
    return ((S._out[:-1, 0] - S._th + np.pi) % (2 * np.pi) - np.pi) * AS
def raw_b(S, a, e, w, lam, m):
    """The same, the planet's elements counted about the centre of mass of the Sun and the three planets (not about the Sun): a is then the distance that goes with the planet's mean motion by Kepler's law for the Sun alone, as in his theory (n' = 2 pi / a^1.5 years); the true ellipse about the centre of mass has the semi-axis (mu_all / n'^2)^(1/3)."""
    gm = S.gm4; st = S.st4.reshape(4, 6); bc = (gm[:, None] * st).sum(0) / gm.sum(); mu = gm.sum() + m * GMN; n1 = 2 * np.pi / (a ** 1.5 * 365.25); ab = (mu / n1 ** 2) ** (1.0 / 3.0)
    stt = bc + kepler_state(mu, np.array([ab]), np.array([e]), np.array([w]), np.array([lam]), S.t0, S.t0)[0] - st[0]; tr = np.ascontiguousarray(np.concatenate([[m * GMN], stt]), float)
    machg._libg.integrate(4, machg._ptr(S._gm), machg._ptr(S._st), S.t0, len(S._tt), machg._ptr(S._tt), machg._ptr(S._ea), machg._ptr(tr), mach.HTRIAL, 3, 0, machg._ptr(S._out))
    return ((S._out[:-1, 0] - S._th + np.pi) % (2 * np.pi) - np.pi) * AS
def groups(n):
    R = dates78.rows(); E = [i for i, r in enumerate(R) if r['span'] == 0]; M = [i for i, r in enumerate(R) if r['span'] != 0]; G = [[E[0]], E[1:4], E[4:6], E[6:8], [E[8]], E[9:11], [E[11]]]; j = 0
    for k in range(7, 33):
        g = []; tot = 0
        while tot < n[k]: g.append(M[j]); tot += R[M[j]]['nobs']; j += 1
        assert tot == n[k]; G.append(g)
    return G, np.array([r['nobs'] for r in R], float), np.array([r['yr'] for r in R])
if __name__ == '__main__':
    set_truth_real(); S = his_watch('main'); prepare(S); n, X, K, P = load(); G, nobs, yrs = groups(n); lines = []
    def out(s=''): print(s, flush=True); lines.append(s)
    mean = lambda v: np.array([float((v[g] * nobs[g]).sum() / nobs[g].sum()) for g in G]); yr33 = mean(yrs)
    Q, _ = np.linalg.qr(X); pj = lambda v: v - Q @ (Q.T @ v); rms = lambda v: float(np.sqrt((v ** 2).mean()))
    p = np.radians(-(5028.796195 * (-2.0) + 1.1054348 * 4.0) / 3600.0); M1 = 1e-4 * GMALL[0] / GMN; A_U = 19.18273; h = 0.02
    out(f"His figures for the planet's pull beside exact gravity's first-power pull, for his six assumed pairs. One unit of his m' is {M1:.4f} Neptunes; his longitudes are from the equinox of 1800, {np.degrees(p):.3f} degrees from that of J2000. In seconds of arc, at his 33 dates, each column with what Uranus's four corrections can absorb taken out.")
    out('  pair (gamma, beta): distance, place in 1800 | the circle\'s pull cm: his rms, exact rms, difference rms | the slope ch: his, exact, difference | the slope cl: his, exact, difference')
    keep = {}
    for RAW, lab in ((raw, 'the planet\'s elements about the Sun'), (raw_b, 'the planet\'s elements about the centre of mass, its mean motion as his')):
      out(f'  -- {lab} --')
      for k in range(1, 7):
        g_, b_ = GB[k]; a = A_U / (0.51 + 0.02 * g_); lam = np.radians(252.0 + 18.0 * b_) + p
        x0 = RAW(S, a, 0.0, 0.0, lam, M1); gx = (RAW(S, a, h, 0.0, lam, M1) - RAW(S, a, h, np.pi, lam, M1)) / (2 * h); gy = (RAW(S, a, h, np.pi / 2, lam, M1) - RAW(S, a, h, -np.pi / 2, lam, M1)) / (2 * h)
        mine = [mean(x0), mean(gy * np.cos(p) - gx * np.sin(p)), mean(gx * np.cos(p) + gy * np.sin(p))]; his = [P[k][:, 0], P[k][:, 1], P[k][:, 2]]; keep[k] = (mine, his)
        out(f'  {k} ({g_:+d}, {b_:+d}): {a:6.3f}, {252 + 18 * b_:3d} | ' + ' | '.join(f'{rms(pj(his[c])):7.1f} {rms(pj(mine[c])):7.1f} {rms(pj(his[c] - mine[c])):7.1f}' for c in range(3)))
    out(); out('The middle pair (gamma 0, beta 0), condition by condition: the year; cm his, exact; ch his, exact; cl his, exact (nothing taken out)')
    mine, his = keep[3]
    for i in range(33): out(f'  {i + 1:2d} {yr33[i]:7.2f} | {his[0][i]:7.1f} {mine[0][i]:7.1f} | {his[1][i]:7.0f} {mine[1][i]:7.0f} | {his[2][i]:7.0f} {mine[2][i]:7.0f}')
    open(H('~/lvmethod/out/pull.out'), 'w').write('\n'.join(lines) + '\n')
