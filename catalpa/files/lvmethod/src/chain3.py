# chain3.py: the last links of his chain, and the mend. (1) The sum of squares of what is left in the 33 conditions, at
# each of the six systems, as a function of the mass; the second-degree functions of gamma and beta through the six
# systems; held to the ones he prints (page 234). (2) His three equations solved: gamma, beta and the mass, held to his.
# (3) From them the planet's elements and its heliocentric longitude on 1 January 1847, by his own formulas (pages 198,
# 235, 236), held to his 326 degrees 32 minutes. (4) The same with -12.6 for +11.9 in condition (7): the constants of his
# normal equations change by the multiplier of condition 7 times -24.5; everything else is his.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chain2 import *
SYS = [1, 2, 3, 4, 5, 6]
def quad6(f):
    """The second-degree function of gamma and beta through the six systems' values f[k]: constant, gamma, beta, gamma^2, beta^2, gamma*beta."""
    c0 = f[3]; cb = (f[4] - f[2]) / 2; cbb = (f[4] + f[2]) / 2 - c0; cg = (f[6] - f[1]) / 2; cgg = (f[6] + f[1]) / 2 - c0; cgb = c0 + cg - cb + cgg + cbb - f[5]
    return np.array([c0, cg, cb, cgg, cbb, cgb])
HIS_S = np.array([[644.40, -337.27, 34.33, 99.42, 42.50, 32.50], [-600.20, 17.29, 121.88, 41.97, 186.26, 108.98], [184.63, 70.18, -54.90, 12.30, -48.90, -11.58]])          # his sum of squares: the parts free of m', in m', in m'^2 (from his three equations, page 234)
HIS_H = np.array([[0.08837, 0.02806, -0.01531, -0.00659, -0.00521, -0.00304], [-0.21454, -0.03634, 0.09779, 0.02188, 0.05419, -0.04287]])          # h' = first + second / m' (page 235)
HIS_L = np.array([[0.01748, 0.00590, -0.04241, -0.00002, 0.01989, -0.02568], [0.10140, 0.04346, 0.20595, -0.04145, -0.03380, 0.01221]])
def val(c, g, b): return c[0] + c[1] * g + c[2] * b + c[3] * g * g + c[4] * b * b + c[5] * g * b
def solve(S, near=1.0727):
    """The least of S0 + S1 m' + S2 m'^2 over gamma, beta and m' (his way: gamma and beta from the two linear equations at a trial m', then the third)."""
    def gb(m):
        c = S[0] + m * S[1] + m * m * S[2]; A = np.array([[2 * c[3], c[5]], [c[5], 2 * c[4]]]); return np.linalg.solve(A, -np.array([c[1], c[2]]))
    def third(m):
        g, b = gb(m); return val(S[1], g, b) + 2 * m * val(S[2], g, b)
    grid = np.arange(0.40, 2.5001, 0.01); f = np.array([third(x) for x in grid]); roots = []
    for j in range(len(grid) - 1):
        if (f[j] > 0) != (f[j + 1] > 0):
            lo, hi, flo = grid[j], grid[j + 1], f[j]
            for _ in range(60):
                mid = 0.5 * (lo + hi); fm = third(mid)
                if (fm > 0) == (flo > 0): lo, flo = mid, fm
                else: hi = mid
            roots.append(0.5 * (lo + hi))
    assert roots, 'no root'; m = min(roots, key=lambda x: abs(x - near)); g, b = gb(m); return m, g, b
def place(m, g, b, H, L, A_U=19.18273):
    """His formulas: alpha = 0.51 + 0.02 gamma; epsilon' = 252 + 18 beta (1 January 1800); h', l' = e' sin, cos of the perihelion; then 47 years on, with the precession 39' 20''."""
    alpha = 0.51 + 0.02 * g; a = A_U / alpha; T = a ** 1.5; eps = 252.0 + 18.0 * b; h = val(H[0], g, b) + val(H[1], g, b) / m; l = val(L[0], g, b) + val(L[1], g, b) / m
    e = np.hypot(h, l); w = np.degrees(np.arctan2(h, l)) % 360; prec = 39 / 60 + 20 / 3600; Lm = eps + 360.0 * 47.0 / T + prec; w47 = w + prec; M = np.radians((Lm - w47) % 360); E = M
    for _ in range(60): E = M + e * np.sin(E)
    v = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2)); return dict(alpha=alpha, a=a, T=T, eps=eps, h=h, l=l, e=e, w=w, L=Lm % 360, v=(w47 + np.degrees(v)) % 360, r=a * (1 - e * np.cos(E)))
def dms(x): x = x % 360; d = int(x); mi = int((x - d) * 60); return f"{d} {mi:02d} {(x - d - mi / 60) * 3600:04.1f}"
def sums_of_squares(n, X, K, P, W, dK=None, dconst=None):
    """At each system: the parts of the sum of squares, and the solved m'h', m'l' (a and b parts). dconst[k]: a change of the six constants of system k's normal equations."""
    S = {j: {} for j in range(3)}; hl = {j: {} for j in range(4)}
    for k in SYS:
        Nk = np.array(PRINTED[k], float)
        if dconst is not None: Nk = Nk.copy(); Nk[:, 6] += dconst[k]
        p, q, a, b = residuals(n, X, K, P[k], Nk, dK); S[0][k] = float((W * p * p).sum()); S[1][k] = float(2 * (W * p * q).sum()); S[2][k] = float((W * q * q).sum())
        hl[0][k], hl[1][k], hl[2][k], hl[3][k] = b[4], a[4], b[5], a[5]
    return np.array([quad6(S[j]) for j in range(3)]), np.array([quad6(hl[0]), quad6(hl[1])]), np.array([quad6(hl[2]), quad6(hl[3])])
def leftovers(n, X, K, P, m, g, b, dK=None, dconst=None):
    pp, qq = {}, {}
    for k in SYS:
        Nk = np.array(PRINTED[k], float)
        if dconst is not None: Nk = Nk.copy(); Nk[:, 6] += dconst[k]
        pp[k], qq[k], _, _ = residuals(n, X, K, P[k], Nk, dK)
    return np.array([val(quad6({k: pp[k][i] for k in SYS}), g, b) + m * val(quad6({k: qq[k][i] for k in SYS}), g, b) for i in range(33)])
def m7(n, X, P, power, grid):
    """The multipliers of condition 7 in the six normal equations of each system, by his rule (page 226): the coefficient times the number of observations times the exactness (to the given power), the largest made 10; to tenths (his grid for a multiplier below two) or as they come."""
    w = n * EX ** power; out = {}
    for k in SYS:
        U = np.column_stack([X, P[k][:, 1], P[k][:, 2]]); raw = U * w[:, None]; s = raw[6] * 10.0 / np.abs(raw).max(0); out[k] = np.round(s, 1) if grid else s
    return out
if __name__ == '__main__':
    n, X, K, P = load(); lines = []
    def out(s=''): print(s, flush=True); lines.append(s)
    np.set_printoptions(linewidth=250, suppress=True, precision=2)
    out('(1) The sum of squares through the six systems: constant, gamma, beta, gamma^2, beta^2, gamma*beta')
    WHIS = np.where(EX == 1, 1.0, n * EX ** 2 / 10.0)          # found by trial against his printed sum: a modern condition counts one; an early one its number of observations times the square of its exactness, over ten
    for name, W in (('each condition by the square of its exactness', EX ** 2), ('a modern condition one; an early one its observations times the square of its exactness, over ten', WHIS)):
        S, H, L = sums_of_squares(n, X, K, P, W); out(f'  {name}:'); [out(f"     the part {lab}: mine {' '.join(f'{x:9.2f}' for x in S[j])} | his {' '.join(f'{x:9.2f}' for x in HIS_S[j])}") for j, lab in enumerate(("free of m'", "in m'    ", "in m'^2  "))]
    W = WHIS; S, H, L = sums_of_squares(n, X, K, P, W)
    out("    h' and l' through the six systems (the part free of m' and the part over m'): mine, his"); [out(f"     {lab}: {' '.join(f'{x:8.5f}' for x in mine)} | {' '.join(f'{x:8.5f}' for x in his)}") for lab, mine, his in (("h' free", H[0], HIS_H[0]), ("h' over m'", H[1], HIS_H[1]), ("l' free", L[0], HIS_L[0]), ("l' over m'", L[1], HIS_L[1]))]
    out(); out('(2), (3) The solution and the place on 1 January 1847')
    def tell(name, S_, H_, L_):
        m, g, b = solve(S_); pl = place(m, g, b, H_, L_); out(f"  {name}: m' {m:.5f}, gamma {g:+.5f}, beta {b:+.5f}; alpha {pl['alpha']:.6f}, a' {pl['a']:.4f}, period {pl['T']:.3f}; epsilon' {dms(pl['eps'])}; h' {pl['h']:+.5f}, l' {pl['l']:+.5f}, e' {pl['e']:.5f}, perihelion (1800) {dms(pl['w'])}; mean longitude 1847 {dms(pl['L'])}; heliocentric longitude on 1 January 1847 {dms(pl['v'])} ({pl['v']:.3f}); distance {pl['r']:.2f}"); return pl['v'], m, g, b, pl
    out("  his print: m' 1.072714, gamma +1.02925, beta -0.65030; alpha 0.530585, a' 36.1539, period 217.387; epsilon' 240 17 41; h' -0.10437, l' +0.02621, e' 0.10761, perihelion (1800) 284 05 48; mean longitude 1847 318 47 04; heliocentric longitude 326 32; distance 33.06")
    v_his = tell('his printed sum of squares and his printed h\', l\', solved again', HIS_S, HIS_H, HIS_L)[0]
    v_mine = tell('the sum of squares and h\', l\' made again from his tables', S, H, L)[0]
    r0 = leftovers(n, X, K, P, 1.072714, 1.02925, -0.65030); L142 = [l.rstrip('\n').split('\t') for l in open(os.path.expanduser('~/leverrier/data/lv142.tsv')) if not l.startswith('#') and not l.startswith('group')]; hm = np.array([float(x[2]) for x in L142[:26]]); he = [float(x[2]) for x in L142[26:]]
    out(); out('What is left in the 33 conditions at his printed solution, by the replay, beside what he prints on his page 238:')
    out('  the old sightings (1690; 1712 and 1715; 1750; 1753 and 1756; 1764; 1768 and 1769; 1771): mine ' + ' '.join(f'{x:+.1f}' for x in r0[:7]) + '; his ' + ' '.join(f'{x:+.1f}' for x in he) + ' and none for 1771')
    out(f'  the 26 modern groups: mine less his, root mean square {np.sqrt(((r0[7:] - hm) ** 2).mean()):.2f}, largest {np.abs(r0[7:] - hm).max():.2f}; root mean square of his {np.sqrt((hm ** 2).mean()):.2f}, of mine {np.sqrt((r0[7:] ** 2).mean()):.2f}')
    out(); out("His three trial masses (page 234): gamma and beta from his first two equations, and the value N of the left side of his third; mine by his printed equations, then his print")
    def trial(mm):
        c = HIS_S[0] + mm * HIS_S[1] + mm * mm * HIS_S[2]; g_, b_ = np.linalg.solve(np.array([[2 * c[3], c[5]], [c[5], 2 * c[4]]]), -np.array([c[1], c[2]])); return g_, b_, val(HIS_S[1], g_, b_) + 2 * mm * val(HIS_S[2], g_, b_)
    HISN = {0.9: (1.19502, -0.71657, -20.691), 1.0: (1.09949, -0.67870, -8.624), 1.1: (1.00273, -0.63945, 3.204)}
    for mm, (hg, hb, hn) in HISN.items():
        g_, b_, N_ = trial(mm); out(f"  m' {mm}: gamma {g_:+.5f} (his {hg:+.5f}); beta {b_:+.5f} (his {hb:+.5f}); N {N_:+8.3f} (his {hn:+8.3f}); N with his own printed gamma and beta {val(HIS_S[1], hg, hb) + 2 * mm * val(HIS_S[2], hg, hb):+8.3f}")
    x = np.array([0.9, 1.0, 1.1]); yh = np.array([HISN[k][2] for k in (0.9, 1.0, 1.1)]); cq = np.polyfit(x, yh, 2); rt = [r_.real for r_ in np.roots(cq) if abs(r_.imag) < 1e-9 and 0.9 < r_.real < 1.2]
    out(f"  the mass at which his three printed values of N pass through nought (a curve through the three): {rt[0]:.5f} (he gives 1.072714); by a straight line from the last two: {1.0 + 0.1 * 8.624 / (8.624 + 3.204):.5f}")
    out(f"  the mass at which his printed third equation is met, with gamma and beta from the first two: {solve(HIS_S)[0]:.5f}")
    TRUE = float(open(os.path.expanduser('~/lvmethod/out/truth.out')).read().split('from the mean equinox of that day ')[1].split(' ')[0]); v_stated = place(1.072714, 1.02925, -0.65030, HIS_H, HIS_L)['v']
    out(f"  the place by his stated solution, by his own formulas: {dms(v_stated)} ({v_stated:.3f}; he prints 326 32); by the solution of his printed equations: {dms(v_his)} ({v_his:.3f}); Neptune was at {TRUE:.3f}: his stated place is {v_stated - TRUE:+.2f} from it, the solution of his equations {v_his - TRUE:+.2f}")
    out(); out('(4) The constant of condition (7) put at -12.6 for +11.9. The multipliers of condition 7 are not printed; by his rule they are (system: d(eps), d(n), d(e), e d(varpi), m\'h\', m\'l\'):')
    dK = np.zeros(33); dK[6] = -12.6 - 11.9; res = {}; res2 = {}; left71 = {}; J = dict(mended={})
    for name, power, grid in (('exactness one half, to tenths', 1, True), ('exactness one half, as they come', 1, False), ('its square (a quarter), to tenths', 2, True), ('its square (a quarter), as they come', 2, False)):
        M7 = m7(n, X, P, power, grid); out(f'  {name}: ' + '; '.join(f"{k}: {' '.join(f'{x:+.2f}' for x in M7[k])}" for k in SYS))
        S2, H2, L2 = sums_of_squares(n, X, K, P, W, dK, {k: M7[k] * dK[6] for k in SYS})
        v, m, g, b, pl = tell('    mended, on his printed functions (his print plus the change)', HIS_S + (S2 - S), HIS_H + (H2 - H), HIS_L + (L2 - L)); res[name] = v - v_his
        v2 = tell('    mended, on the functions made again', S2, H2, L2)[0]; r1 = leftovers(n, X, K, P, m, g, b, dK, {k: M7[k] * dK[6] for k in SYS}); res2[name] = v2 - v_mine; left71[name] = r1[6]; J['mended'][name] = dict(m7={k: [float(x) for x in M7[k]] for k in SYS}, move=float(v - v_his), move_again=float(v2 - v_mine), mass=float(m), gamma=float(g), beta=float(b), place=float(v), a=float(pl['a']), e=float(pl['e']), left_old=[float(x) for x in r1[:7]], modern_rms=float(np.sqrt((r1[7:] ** 2).mean()))); out(f'    the place moves by {v - v_his:+.2f} degrees (on the functions made again: {v2 - v_mine:+.2f}); left at the old sightings then: ' + ' '.join(f'{x:+.1f}' for x in r1[:7]) + f'; the 26 modern groups, root mean square {np.sqrt((r1[7:] ** 2).mean()):.2f}')
    out(); out(f'With the constant of 1771 mended, the solution of the equations puts the planet (degrees from Neptune): ' + '; '.join(f'{k}: {v_his + x - TRUE:+.2f}' for k, x in res.items()))
    out(); out('The move of his place, by the reading of his rule for the multipliers of condition 7: ' + '; '.join(f'{k}: {x:+.2f}' for k, x in res.items()))
    with open(os.path.expanduser('~/lvmethod/out/summary.tsv'), 'w') as f:
        f.write('what\tdegrees_from_neptune\n'); f.write(f'his stated solution\t{v_stated - TRUE:+.3f}\n'); f.write(f'his printed equations solved\t{v_his - TRUE:+.3f}\n'); f.write(f'the sum of squares made again, solved\t{v_mine - TRUE:+.3f}\n')
        for k, x in res.items(): f.write(f'1771 mended, his printed functions: {k}\t{v_his + x - TRUE:+.3f}\n')
        for k, x in res2.items(): f.write(f'1771 mended, functions made again: {k}\t{v_mine + x - TRUE:+.3f}\n')
    import json
    ms, gs, bs = solve(HIS_S); pls = place(ms, gs, bs, HIS_H, HIS_L); mm_, gm_, bm_ = solve(S); plm = place(mm_, gm_, bm_, H, L); pst = place(1.072714, 1.02925, -0.65030, HIS_H, HIS_L)
    J.update(left_mine=[float(x) for x in r0], left_his_old=he, left_his_modern=[float(x) for x in hm], S_mine=S.tolist(), S_his=HIS_S.tolist(), trial={str(mm): dict(zip(('gamma', 'beta', 'N'), [float(x) for x in trial(mm)])) for mm in HISN}, trial_his={str(k): v_ for k, v_ in HISN.items()}, root_of_his_N=float(rt[0]),
             printed_solved=dict(mass=float(ms), gamma=float(gs), beta=float(bs), **{k: float(v_) for k, v_ in pls.items()}), again_solved=dict(mass=float(mm_), gamma=float(gm_), beta=float(bm_), **{k: float(v_) for k, v_ in plm.items()}), stated=dict(mass=1.072714, gamma=1.02925, beta=-0.65030, **{k: float(v_) for k, v_ in pst.items()}), neptune=TRUE)
    json.dump(J, open(os.path.expanduser('~/lvmethod/out/numbers.json'), 'w'), indent=1)
    out('What is left at 1771 once the constant is mended and the equations solved again: ' + '; '.join(f'{k}: {x:+.1f}' for k, x in left71.items()))
    open(os.path.expanduser('~/lvmethod/out/chain3.out'), 'w').write('\n'.join(lines) + '\n')
