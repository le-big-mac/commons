# chain2.py: the next link of his chain. For each of the six systems his printed six normal equations are solved for the
# four corrections of Uranus's orbit and m'h', m'l' as functions of the mass m'; these are put into the 33 conditions,
# which leaves for each condition  p + q*m'  (seconds). He prints those as second-degree functions of gamma and beta
# (pages 229 to 233); here they are made again at the six systems and held to the printed ones.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chain1 import *
def solved(Nk):
    """The six unknowns as a + b*m' from the printed normal equations (rows: equations; columns: six unknowns, constant, m')."""
    Nk = np.array(Nk); M = Nk[:, :6]; return -np.linalg.solve(M, Nk[:, 6]), -np.linalg.solve(M, Nk[:, 7])
def residuals(n, X, K, Pk, Nk, dK=None):
    a, b = solved(Nk); U = np.column_stack([X, Pk[:, 1], Pk[:, 2]]); KK = K if dK is None else K + dK
    return KK + U @ a, Pk[:, 0] + U @ b, a, b
# his printed final equations, as far as typed: i: (p-part: constant, gamma, beta, gamma^2, beta^2, gamma*beta), (q-part: the same)
FINAL = {1: ((42.8, 52.10, 2.00, -9.60, 5.10, -1.7), (-52.8, -23.15, 30.30, -0.85, 9.60, 11.4)), 2: ((25.7, -17.20, 18.40, 6.60, -7.10, -21.3), (-8.7, -2.45, 0.00, 1.35, 3.00, -0.6)),
         3: ((-0.8, -15.65, 2.40, 5.55, -19.50, -14.0), (-6.5, 7.80, 2.30, 0.70, 4.90, -1.5)), 4: ((-5.5, -5.50, -0.35, 1.00, -17.15, -10.1), (1.8, 5.65, -0.30, -5.35, -2.30, -7.2)),
         5: ((-6.2, 9.15, -3.05, -6.65, -10.15, -3.3), (2.7, 1.30, -2.30, 2.60, 1.60, 1.0)), 6: ((-7.0, 11.55, -3.65, -8.65, -6.35, -0.8), (4.6, -1.00, -1.05, 3.40, 0.95, 1.5)),
         7: ((5.1, 11.25, -3.65, -7.55, -3.85, 1.6), (3.5, -1.60, -0.35, 3.70, 1.55, 2.3)),          # the seven old conditions, his page 231 (typed after the checker's report, which had read them first)
         30: ((1.2, 0.40, 0.80, -0.40, -1.50, -1.8), (0.9, 0.05, 0.45, 0.25, 0.05, 0.6)), 31: ((3.4, -1.00, 0.90, -0.50, -2.00, -2.5), (-1.7, -0.40, 0.85, 0.30, 0.55, 0.3)),
         32: ((6.5, -1.30, 1.35, -0.70, -2.35, -2.4), (-3.9, -1.15, 1.00, 0.85, 1.30, 0.2)), 33: ((13.5, -4.05, 1.60, -0.35, -3.10, -3.3), (-8.2, -1.70, 0.70, 0.70, 2.50, -0.9))}
def poly(c, g, b): return c[0] + c[1] * g + c[2] * b + c[3] * g * g + c[4] * b * b + c[5] * g * b
if __name__ == '__main__':
    n, X, K, P = load(); lines = []
    def out(s=''): print(s, flush=True); lines.append(s)
    out("For each system: his six unknowns as a + b*m' (from his printed normal equations), and what is left in the conditions he prints polynomials for (mine; his polynomial's value)")
    for k in range(1, 7):
        p, q, a, b = residuals(n, X, K, P[k], PRINTED[k]); g, be = GB[k]
        out(f'  system {k} (gamma {g:+d}, beta {be:+d}): d(eps) {a[0]:+8.2f} {b[0]:+8.2f} m\'; d(n) {a[1]:+8.4f} {b[1]:+8.4f} m\'; d(e) {a[2]:+8.2f} {b[2]:+8.2f} m\'; e d(varpi) {a[3]:+8.2f} {b[3]:+8.2f} m\'; m\'h\' {a[4]:+8.5f} {b[4]:+8.5f} m\'; m\'l\' {a[5]:+8.5f} {b[5]:+8.5f} m\'')
        for i in sorted(FINAL):
            out(f'      condition {i}: p {p[i - 1]:+7.2f} (his {poly(FINAL[i][0], g, be):+7.2f}); q {q[i - 1]:+7.2f} (his {poly(FINAL[i][1], g, be):+7.2f})')
    d = []
    for k in range(1, 7):
        p, q, a, b = residuals(n, X, K, P[k], PRINTED[k]); g, be = GB[k]
        for i in sorted(FINAL): d += [abs(p[i - 1] - poly(FINAL[i][0], g, be)), abs(q[i - 1] - poly(FINAL[i][1], g, be))]
    d = np.array(d); out(f'The {len(FINAL)} printed final equations typed (conditions {", ".join(str(i) for i in sorted(FINAL))}) at the six systems: {len(d)} figures; within 0.3 of the replay: {int((d <= 0.3).sum())}; the largest difference {d.max():.2f}; root mean square {np.sqrt((d ** 2).mean()):.2f}')
    m_, g_, b_ = 1.072714, 1.02925, -0.65030; out("His printed final equations (1) to (7) at his stated solution (m' 1.072714, gamma 1.02925, beta -0.65030): " + ' '.join(f'{poly(FINAL[i][0], g_, b_) + m_ * poly(FINAL[i][1], g_, b_):+.2f}' for i in range(1, 8)) + '; his page 238 prints -19.9 +5.5 -7.4 -4.0 +4.9 +3.7 and none for the seventh')
    open(os.path.expanduser('~/lvmethod/out/chain2.out'), 'w').write('\n'.join(lines) + '\n')
