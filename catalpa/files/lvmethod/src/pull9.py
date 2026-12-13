# pull9.py (13 December 2026): pull.py's and pull8.py's comparisons made again with the two entries of his table put
# right (the middle pair, conditions 4 and 7: chain5.py), to see what the slip does to them. His theory's figure is then
# what his own formula gives; as printed it is what his reckoning used.
import numpy as np, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pull import *
from chain3 import quad6, val, SYS
if __name__ == '__main__':
    set_truth_real(); S = his_watch('main'); prepare(S); n, X, K, P = load(); G, nobs, yrs = groups(n); lines = []; J5 = json.load(open(H('~/lvmethod/out/numbers5.json')))
    def out(s=''): print(s, flush=True); lines.append(s)
    P2 = {k: P[k].copy() for k in SYS}; P2[3][3, 0] = J5['new4']; P2[3][6, 0] = J5['new7']
    mean = lambda v: np.array([float((v[g] * nobs[g]).sum() / nobs[g].sum()) for g in G]); Q, _ = np.linalg.qr(X); pj = lambda v: v - Q @ (Q.T @ v); rms = lambda v: float(np.sqrt((v ** 2).mean()))
    p = np.radians(-(5028.796195 * (-2.0) + 1.1054348 * 4.0) / 3600.0); M1 = 1e-4 * GMALL[0] / GMN; A_U = 19.18273; hstep = 0.02; two = lambda v: f'{rms(pj(v)):5.2f} (modern {rms(pj(v)[7:]):5.2f})'
    out('(1) The middle pair, the circle\'s pull: his column less exact gravity\'s (the planet\'s elements about the centre of mass), root mean square at the 33 dates with Uranus\'s four corrections out')
    x0 = mean(raw_b(S, A_U / 0.51, 0.0, 0.0, np.radians(252.0) + p, M1)); out(f'    his column as printed: {rms(pj(P[3][:, 0])):.2f}; the difference {rms(pj(P[3][:, 0] - x0)):.2f}. With the two entries put right: {rms(pj(P2[3][:, 0])):.2f}; the difference {rms(pj(P2[3][:, 0] - x0)):.2f}')
    out('(2) At his stated solution: his theory\'s figure for the pull (carried to his solution by the second-degree surface through his six pairs) less exact gravity\'s for the planet he describes, corrections out')
    m, g, b = 1.072714, 1.02925, -0.65030; hh, ll = -0.10437, 0.02621; a = A_U / (0.51 + 0.02 * g); lam = np.radians(252.0 + 18.0 * b) + p; e = float(np.hypot(hh, ll)); w = float(np.arctan2(hh, ll)) + p; exact = mean(raw_b(S, a, e, w, lam, m * M1)); R9 = {}
    for lab, P_ in (('the table as printed', P), ('the two entries put right', P2)):
        col = lambda c: np.array([val(quad6({k: P_[k][i, c] for k in SYS}), g, b) for i in range(33)]); cm, ch, cl = col(0), col(1), col(2); his = m * (cm + hh * ch + ll * cl)
        out(f'    {lab}: his figure {two(his)}; exact gravity {two(exact)}; his less exact {two(his - exact)}; at condition 4 his figure, corrections out, {pj(his)[3]:+.1f} and exact gravity {pj(exact)[3]:+.1f}'); R9[lab] = dict(his=rms(pj(his)), exact=rms(pj(exact)), diff=rms(pj(his - exact)), diff_modern=rms(pj(his - exact)[7:]), his_modern=rms(pj(his)[7:]))
    json.dump(R9, open(H('~/lvmethod/out/numbers9.json'), 'w'), indent=1); open(H('~/lvmethod/out/pull9.out'), 'w').write('\n'.join(lines) + '\n')
