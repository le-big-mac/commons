# chain1.py: the first links of Le Verrier's own chain, from his printed tables as typed. (1) The 33 conditions of page
# 222 against the means of his 115 equations (no. 78, typed for an earlier piece). (2) His multipliers by the rule of his
# page 226 (the unknown's coefficient times the number of observations times the exactness, the largest made 10, then whole
# numbers; tenths below two; hundredths for the first condition), and the six normal equations of each system they give,
# against the ones he prints (pages 227 to 229).
import numpy as np, os, sys
H = os.path.expanduser
def load():
    C = [l.rstrip('\n').split('\t') for l in open(H('~/lvmethod/data/cond33.tsv')) if l[:1].isdigit()]; assert len(C) == 33
    n = np.array([int(c[2]) for c in C]); X = np.array([[float(x) for x in c[3:7]] for c in C]); K = np.array([float(c[7]) for c in C])
    P = {}
    for l in open(H('~/lvmethod/data/pull6.tsv')):
        if not l[:1].isdigit(): continue
        c = l.split('\t'); P.setdefault(int(c[0]), []).append([float(c[4]), float(c[5]), float(c[6])])
    P = {k: np.array(v) for k, v in P.items()}; assert all(v.shape == (33, 3) for v in P.values()) and len(P) == 6
    return n, X, K, P
EX = np.array([0.25] + [0.5] * 6 + [1.0] * 26)          # his "exactness" (page 233, no. 136)
GB = {1: (-1, 0), 2: (0, -1), 3: (0, 0), 4: (0, 1), 5: (1, -1), 6: (1, 0)}
def mult(col, n, ex=EX):
    raw = col * n * ex; s = raw * 10.0 / np.abs(raw).max(); m = np.where(np.abs(s) >= 2, np.round(s), np.round(s, 1)); m[0] = np.round(s[0], 2); return m
def normals(n, X, K, Pk):
    """The six normal equations of one system: rows for d(eps), d(n), d(e), e d(varpi), m'h', m'l'; columns: those six unknowns, the constant, m'."""
    U = np.column_stack([X, Pk[:, 1], Pk[:, 2]]); M = np.column_stack([mult(U[:, j], n) for j in range(6)]); full = np.column_stack([U, K, Pk[:, 0]])
    return M.T @ full, M
PRINTED = {
 1: [[223.891, 2422.98, 90.493, -72.176, -122984, -1106, -1979.8, 1247.8], [79.857, 4078.15, 119.623, 152.282, -13757, -176022, 3461.5, -5564.6], [46.151, 1879.95, 200.115, 12.100, -133430, -102218, -1815.5, -4409.6],
     [-37.616, 2652.65, 14.346, 296.034, 136126, -223226, 6463.5, -6994.5], [-74.264, -326.99, -155.655, 140.122, 180870, -29533, 4909.7, -142.5], [-0.023, -3577.15, -136.758, -262.286, -34355, 257344, -4610.5, 8755.4]],
 2: [[223.891, 2422.98, 90.493, -72.176, -44285, -62321, -1979.8, -3246.1], [79.857, 4078.15, 119.623, 152.282, 55671, -61966, 3461.5, -3093.2], [46.151, 1879.95, 200.115, 12.100, 501, -71654, -1815.5, -4687.2],
     [-37.616, 2652.65, 14.346, 296.034, 113701, -15522, 6463.5, 791.4], [-70.619, 2546.86, 6.334, 305.878, 122628, -8733, 7281.3, 894.8], [-83.089, -2470.76, -181.201, -33.689, -6237, 73914, 990.2, 4346.5]],
 3: [[223.891, 2422.98, 90.493, -72.176, -77109, -7016, -1979.8, 683.2], [79.857, 4078.15, 119.623, 152.282, -15226, -80356, 3461.5, -3630.4], [46.151, 1879.95, 200.115, 12.100, -56536, -42633, -1815.5, -4427.9],
     [-37.616, 2652.65, 14.346, 296.034, 56791, -96462, 6463.5, -3336.9], [-103.511, -771.71, -147.268, 124.185, 79194, -8099, 4388.9, 1334.2], [-14.807, -3712.25, -132.741, -250.180, -9701, 108039, -4629.5, 5278.6]],
 4: [[223.891, 2422.98, 90.493, -72.176, -56306, 51833, -1979.8, 4779.3], [79.857, 4078.15, 119.623, 152.282, -72723, -35820, 3461.5, -2168.6], [46.151, 1879.95, 200.115, 12.100, -67337, 19723, -1815.5, -2030.8],
     [-37.616, 2652.65, 14.346, 296.034, -40469, -99978, 6463.5, -5717.0], [-79.817, -3047.68, -183.508, -94.169, 81489, 6450, -337.4, 2297.9], [78.612, -1494.49, 56.381, -255.729, 7231, 98619, -6633.4, 4939.3]],
 5: [[223.891, 2422.98, 90.493, -72.176, -48546, -73762, -1979.8, -5124.0], [79.857, 4078.15, 119.623, 152.282, 41189, -62580, 3461.5, -3274.3], [46.151, 1879.95, 200.115, 12.100, -1217, -59079, -1815.5, -5657.8],
     [-37.616, 2652.65, 14.346, 296.034, 92098, -15692, 6463.5, 2486.6], [-90.416, 2185.54, -0.420, 291.139, 100890, 262, 7069.4, 2957.5], [-109.027, -2757.93, -168.265, -37.145, 985, 71090, 672.6, 5181.9]],
 6: [[223.891, 2422.98, 90.493, -72.176, -86817, -15026, -1979.8, -2.0], [79.857, 4078.15, 119.623, 152.282, -22546, -70122, 3461.5, -4030.6], [46.151, 1879.95, 200.115, 12.100, -46570, -34572, -1815.5, -5956.2],
     [-37.616, 2652.65, 14.346, 296.034, 44597, -77779, 6463.5, -2545.3], [-132.163, -1140.80, -140.443, 114.969, 76454, 156, 4088.7, 2285.0], [-25.161, -3594.14, -117.442, -229.778, -1575, 83190, -4540.7, 4826.6]]}
if __name__ == '__main__':
    n, X, K, P = load(); lines = []
    def out(s=''): print(s, flush=True); lines.append(s)
    # (1) the conditions against the means of the 115 equations
    R = [l.rstrip('\n').split('\t') for l in open(H('~/leverrier/data/lv78.tsv')) if l[:1].isdigit()]; assert len(R) == 115
    E = [r for r in R if r[1] == '0']; M = [r for r in R if r[1] != '0']; G = [[E[0]], E[1:4], E[4:6], E[6:8], [E[8]], E[9:11], [E[11]]]; j = 0
    for k in range(7, 33):
        g = []; tot = 0
        while tot < n[k]: g.append(M[j]); tot += int(M[j][5]); j += 1
        assert tot == n[k], (k + 1, tot, n[k]); G.append(g)
    assert j == len(M)
    out('(1) The 33 conditions of his page 222 against the means of his 115 equations (each weighed by its number of observations): the largest difference in each column, and the conditions that differ by more than the rounding of the 115')
    worst = np.zeros(5); bad = []
    for k, g in enumerate(G):
        w = np.array([int(r[5]) for r in g], float); assert w.sum() == n[k]; mean = np.array([[float(r[c]) for c in range(6, 11)] for r in g]).T @ w / w.sum(); pr = np.concatenate([X[k], [K[k]]]); d = pr - mean; worst = np.maximum(worst, np.abs(d))
        tol = np.array([0.0006, 0.006, 0.0006, 0.0006, 0.06])          # the 115 equations are printed to three places (their constants to one)
        if np.any(np.abs(d) > tol): bad.append((k + 1, [f'{x:+.4f}' for x in d]))
    out(f'    largest differences: A {worst[0]:.4f}, B {worst[1]:.3f}, C {worst[2]:.4f}, D {worst[3]:.4f}, K {worst[4]:.2f}; rows beyond the rounding: {len(bad)}')
    for b in bad: out(f'      condition {b[0]}: printed less mean (A, B, C, D, K): {", ".join(b[1])}')
    # (2) the normal equations
    out(); out('(2) The normal equations formed by his rule from the typed tables, against his print (printed; mine; printed less mine), system by system')
    names = ['d(eps)', 'd(n)', 'd(e)', 'e d(varpi)', "m'h'", "m'l'"]; cols = ['d(eps)', 'd(n)', 'd(e)', 'e d(varpi)', "m'h'", "m'l'", 'constant', "m'"]
    for k in sorted(PRINTED):
        N, Mk = normals(n, X, K, P[k]); pr = np.array(PRINTED[k]); out(f'  system {k} (gamma {GB[k][0]:+d}, beta {GB[k][1]:+d}):')
        for r in range(6):
            out(f'    equation of {names[r]:10s}: ' + '; '.join(f'{cols[c]} {pr[r, c]:g} {N[r, c]:.3f} ({pr[r, c] - N[r, c]:+.3f})' for c in range(8)))
        if k == 1: out('    multipliers of the first four equations (conditions 1 to 33): ' + ' | '.join(' '.join(f'{x:g}' for x in Mk[:, c]) for c in range(4)))
    open(H('~/lvmethod/out/chain1.out'), 'w').write('\n'.join(lines) + '\n')
