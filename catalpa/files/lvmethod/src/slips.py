# slips.py: looked at afterwards. Can a plain slip turn the values of his third equation at the masses 0.9 and 1.1
# (-46.24 and +25.47 by the equation as he prints it) into the values he prints (-20.691 and +3.204)? The third equation is
# a sum of six terms (a*m' + b) * f, with f = gamma^2, gamma*beta, beta^2, gamma, beta, 1. Tried: (1) in each term the mass
# factor replaced by one of eight readings (right; kept at 1; squared; inverse; 2m'-1; half way to 1; square root; 2-m');
# (2) the gamma and beta of another trial mass; (3) a single coefficient changed by whatever gives his value at 0.9.
import itertools, numpy as np, os
A = np.array([24.60, -23.16, -97.80, 140.36, -109.80, 369.26]); B = np.array([41.97, 108.98, 186.26, 17.29, 121.88, -600.20])
TR = {0.9: (1.19502, -0.71657, -20.691), 1.0: (1.09949, -0.67870, -8.624), 1.1: (1.00273, -0.63945, 3.204)}          # his printed gamma, beta and N
def F(g, b): return np.array([g * g, g * b, b * b, g, b, 1.0])
lines = []
def out(s=''): print(s, flush=True); lines.append(s)
out('By his printed equation and his printed gamma and beta: ' + '; '.join(f"m' {m}: N {float(((A * m + B) * F(TR[m][0], TR[m][1])).sum()):+.3f} (he prints {TR[m][2]:+.3f})" for m in TR))
opts = {'right': lambda m: m, 'kept at 1': lambda m: 1.0, 'squared': lambda m: m * m, 'inverse': lambda m: 1 / m, '2m-1': lambda m: 2 * m - 1, 'half way': lambda m: (1 + m) / 2, 'square root': lambda m: np.sqrt(m), '2-m': lambda m: 2 - m}; names = list(opts); best = []; n = 0
for combo in itertools.product(range(len(names)), repeat=6):
    n += 1; miss = 0.0
    for m in (0.9, 1.1):
        g, b, N = TR[m]; fac = np.array([opts[names[c]](m) for c in combo]); miss = max(miss, abs(float(((A * fac + B) * F(g, b)).sum()) - N))
    best.append((miss, combo))
best.sort(); within = sum(1 for x in best if x[0] <= 0.0015); n1 = sum(1 for x in best if sum(c != 0 for c in x[1]) <= 1); b1 = min(x for x in best if sum(c != 0 for c in x[1]) == 1); b2 = min(x for x in best if sum(c != 0 for c in x[1]) == 2)
out(f'(1) {n} readings of the mass factor, term by term: within 0.0015 of both his outer values: {within}. The nearest of all misses by {best[0][0]:.3f} and needs {sum(c != 0 for c in best[0][1])} different mistakes at once ({", ".join(names[c] for c in best[0][1])}); with one term misread the nearest misses by {b1[0]:.2f}; with two, by {b2[0]:.2f}')
out('(2) the gamma and beta of another trial mass put into the third equation: ' + '; '.join(f"mass {m} with the pair of {m2}: {float(((A * m + B) * F(TR[m2][0], TR[m2][1])).sum()):+.2f}" for m in (0.9, 1.1) for m2 in (0.9, 1.0, 1.1) if m2 != m))
out('(3) one coefficient changed by what would give his N at 0.9; what N then is at 1.1 (he prints +3.204) and at 1.0 (he prints -8.624):')
for j, lab in enumerate(('gamma^2', 'gamma*beta', 'beta^2', 'gamma', 'beta', 'the constant')):
    for part in ('with the mass', 'free of it'):
        g, b, N9 = TR[0.9]; d = (N9 - float(((A * 0.9 + B) * F(g, b)).sum())) / (F(g, b)[j] * (0.9 if part == 'with the mass' else 1.0)); g1, b1_, _ = TR[1.1]; g0, b0, _ = TR[1.0]
        out(f"    {lab}, the part {part}: changed by {d:+.2f}; N at 1.1 {float(((A * 1.1 + B) * F(g1, b1_)).sum()) + d * F(g1, b1_)[j] * (1.1 if part == 'with the mass' else 1.0):+.2f}; at 1.0 {float(((A + B) * F(g0, b0)).sum()) + d * F(g0, b0)[j]:+.2f}")
open(os.path.expanduser('~/lvmethod/out/slips.out'), 'w').write('\n'.join(lines) + '\n')
