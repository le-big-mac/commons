# multi.py: the multipliers Le Verrier actually used in his first four normal equations, recovered from his print. Each of
# those equations has the same 33 multipliers in all six systems, so its printed coefficients give 23 sums (5 that do not
# change, 18 from the six systems' m'h', m'l' and m' columns). Ten of the modern conditions' multipliers are tried at every
# whole number near the rule's value; the other 23 then follow from the 23 sums; the answer wanted is the one where they
# all fall on his grid (whole numbers; tenths below two).
import numpy as np, sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chain1 import *
def sums(n, X, K, P, r):
    F = [X[:, 0], X[:, 1], X[:, 2], X[:, 3], K]; b = [PRINTED[1][r][c] for c in (0, 1, 2, 3, 6)]
    for k in range(1, 7):
        F += [P[k][:, 1], P[k][:, 2], P[k][:, 0]]; b += [PRINTED[k][r][4], PRINTED[k][r][5], PRINTED[k][r][7]]
    return np.array(F), np.array(b)
def recover(n, X, K, P, r, free, span=1):
    F, b = sums(n, X, K, P, r); raw = X[:, r] * n * EX ** 2; sc = np.abs(F).sum(1); A = F / sc[:, None]; s = float((A @ raw) @ (b / sc)) / float((A @ raw) @ (A @ raw)); m0 = raw * s
    rest = [i for i in range(33) if i not in free]; Fr = F[:, rest]; Ff = F[:, free]; inv = np.linalg.inv(Fr); cond = np.linalg.cond(Fr)
    base = np.round(m0[free]); combos = np.array(list(itertools.product(range(-span, span + 1), repeat=len(free))), float) + base
    sol = (b[None, :] - combos @ Ff.T) @ inv.T          # (ncombo, 23): the other multipliers
    grid = np.where(np.abs(sol) >= 1.95, np.round(sol), np.round(sol, 1)); miss = np.abs(sol - grid); score = miss.max(1)
    o = np.argsort(score)[:4]; out = []
    for j in o:
        m = np.zeros(33); m[free] = combos[j]; m[rest] = grid[j]; res = b - F @ m; out.append((float(score[j]), m, res, float(np.abs(res / sc).max())))
    return out, m0, cond, sc
if __name__ == '__main__':
    n, X, K, P = load(); np.set_printoptions(linewidth=260, suppress=True, precision=2); lines = []
    def out(s=''): print(s, flush=True); lines.append(s)
    FREE = {1: [8, 10, 12, 14, 17, 19, 22, 24, 27, 30], 2: [8, 10, 12, 14, 17, 19, 22, 24, 27, 30], 3: [8, 10, 12, 14, 17, 19, 22, 24, 27, 30]}
    for r in (1, 2, 3):
        res, m0, cond, sc = recover(n, X, K, P, r, FREE[r]); out(f'equation {r + 1}: condition number of the 23 sums in the 23 solved multipliers {cond:.1e}; the rule (early conditions by the square of their exactness, scale fitted): ' + ' '.join(f'{x:.2f}' for x in m0))
        for sco, m, rs, w in res: out(f'   furthest solved multiplier from the grid {sco:.3f}; worst miss of a sum as a part of its absolute terms {w:.1e}: ' + ' '.join(f'{x:g}' for x in m))
    open(os.path.expanduser('~/lvmethod/out/multi.out'), 'w').write('\n'.join(lines) + '\n')
