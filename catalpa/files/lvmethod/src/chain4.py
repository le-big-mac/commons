# chain4.py: written after the two readers' reports (13 December 2026), to make their figures again by my own program.
# (1) The slip of his last step, which the checker found: at the trial masses 0.9 and 1.1 the two numbers in each of the
#     five brackets of his third equation taken the other way round. (2) His last step done his way, slip and all, on his
#     printed sum and on the sum with the constant of 1771 mended. (3) The mend under more readings: no multipliers at
#     all; the weight of condition 7 in the sum nought, a 40th, a 20th. (4) How rough his surface is at his own solution.
#     (5) What the last figures of his arithmetic do to the lowest point (random disturbances of the leftovers).
import numpy as np, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chain3 import *
def gb_at(S, m):
    c = S[0] + m * S[1] + m * m * S[2]; return np.linalg.solve(np.array([[2 * c[3], c[5]], [c[5], 2 * c[4]]]), -np.array([c[1], c[2]]))
def N_right(S, m, g, b): return val(S[1], g, b) + 2 * m * val(S[2], g, b)
def N_swapped(S, m, g, b):
    """The third equation with the two numbers of each of its five brackets taken the other way round (the one that goes with m' left alone, the other multiplied by m'); the last term as it stands."""
    A = 2 * S[2]; B = S[1]; f = np.array([1.0, g, b, g * g, b * b, g * b]); return float(((B[1:] * m + A[1:]) * f[1:]).sum() + A[0] * m + B[0])
def his_way(S):
    """His last step as he did it: gamma and beta from the first two equations at 0.9, 1.0, 1.1; N by the swapped brackets; a curve through the three N; the mass where it passes nought; gamma and beta there from the first two equations."""
    x = np.array([0.9, 1.0, 1.1]); y = np.array([N_swapped(S, m, *gb_at(S, m)) for m in x]); c = np.polyfit(x, y, 2); r = [z.real for z in np.roots(c) if abs(z.imag) < 1e-9]; m = min(r, key=lambda z: abs(z - 1.0727)); g, b = gb_at(S, m); return m, g, b, y
if __name__ == '__main__':
    n, X, K, P = load(); lines = []; J = {}
    def out(s=''): print(s, flush=True); lines.append(s)
    WHIS = np.where(EX == 1, 1.0, n * EX ** 2 / 10.0); S, H, L = sums_of_squares(n, X, K, P, WHIS); TRUE = float(open(os.path.expanduser('~/lvmethod/out/truth.out')).read().split('from the mean equinox of that day ')[1].split(' ')[0])
    HISN = {0.9: (1.19502, -0.71657, -20.691), 1.0: (1.09949, -0.67870, -8.624), 1.1: (1.00273, -0.63945, 3.204)}
    out("(1) His third equation at his three trial masses, with his printed gamma and beta: as printed; with the two numbers of each of the five brackets taken the other way round; what he prints")
    for m, (g, b, hn) in HISN.items(): out(f"    m' {m}: as printed {N_right(HIS_S, m, g, b):+8.3f}; brackets the other way round {N_swapped(HIS_S, m, g, b):+8.3f}; he prints {hn:+8.3f}")
    J['swapped'] = {str(m): N_swapped(HIS_S, m, g, b) for m, (g, b, hn) in HISN.items()}
    m, g, b, y = his_way(HIS_S); pw = place(m, g, b, HIS_H, HIS_L); me, ge, be = solve(HIS_S); pe = place(me, ge, be, HIS_H, HIS_L)
    out(f"(2) His last step done his way on his printed sum: m' {m:.6f}, gamma {g:+.5f}, beta {b:+.5f} (he states 1.072714, +1.02925, -0.65030); the place {pw['v']:.3f}, {pw['v'] - TRUE:+.2f} from Neptune. Done rightly: m' {me:.5f}, the place {pe['v']:.3f}, {pe['v'] - TRUE:+.2f} from Neptune. The slip of the last step is worth {pe['v'] - pw['v']:+.2f} degrees")
    J.update(his_way=dict(mass=m, gamma=g, beta=b, place=pw['v']), rightly=dict(mass=me, place=pe['v']), neptune=TRUE)
    out(); out("(3) The constant of condition (7) put at -12.6 for +11.9: how far the place moves, the last step done rightly (the lowest point of his surface) and done his way (slip and all), by the reading of the multipliers of condition 7 and by the weight of condition 7 in his sum")
    dK = np.zeros(33); dK[6] = -12.6 - 11.9; J['mend'] = {}
    READ = [('a half, to tenths', 1, True), ('a half, not rounded', 1, False), ('a quarter, to tenths', 2, True), ('a quarter, not rounded', 2, False), ('none at all', None, None)]
    for wname, w7 in (('a 40th', 0.025), ('nought', 0.0), ('a 20th', 0.05)):
        W = WHIS.copy(); W[6] = w7; S0_, H0_, L0_ = sums_of_squares(n, X, K, P, W)
        for name, power, grid in READ:
            M7 = m7(n, X, P, power, grid) if power else {k: np.zeros(6) for k in SYS}; S2, H2, L2 = sums_of_squares(n, X, K, P, W, dK, {k: M7[k] * dK[6] for k in SYS}); Sm, Hm, Lm = HIS_S + (S2 - S0_), HIS_H + (H2 - H0_), HIS_L + (L2 - L0_)
            mr, gr, br = solve(Sm); vr = place(mr, gr, br, Hm, Lm)['v']; mh, gh, bh, _ = his_way(Sm); vh = place(mh, gh, bh, Hm, Lm)['v']
            # which multipliers do the work: the first four alone, the last two alone (at a 40th)
            extra = ''
            if w7 == 0.025 and power:
                for lab, mask in (('the first four alone', np.array([1, 1, 1, 1, 0, 0.0])), ('the last two alone', np.array([0, 0, 0, 0, 1, 1.0]))):
                    S3, H3, L3 = sums_of_squares(n, X, K, P, W, dK, {k: M7[k] * mask * dK[6] for k in SYS}); m3, g3, b3 = solve(HIS_S + (S3 - S0_)); extra += f'; {lab}: {place(m3, g3, b3, HIS_H + (H3 - H0_), HIS_L + (L3 - L0_))["v"] - pe["v"]:+.2f}'
            out(f"    weight of condition 7 in the sum {wname:7s} | multipliers {name:22s} | done rightly {vr - pe['v']:+.2f} (then {vr - TRUE:+.2f} from Neptune) | done his way {vh - pw['v']:+.2f} (then {vh - TRUE:+.2f} from Neptune){extra}")
            J['mend'][f'{wname} | {name}'] = dict(rightly=vr - pe['v'], rightly_off=vr - TRUE, his_way=vh - pw['v'], his_way_off=vh - TRUE)
    out(); out('(4) His surface at his own solution')
    vs = lambda S_, m_, g_, b_: val(S_[0], g_, b_) + m_ * val(S_[1], g_, b_) + m_ * m_ * val(S_[2], g_, b_)
    L142 = [l.rstrip('\n').split('\t') for l in open(os.path.expanduser('~/leverrier/data/lv142.tsv')) if not l.startswith('#') and not l.startswith('group')]; hm = np.array([float(x[2]) for x in L142[:26]]); he = np.array([float(x[2]) for x in L142[26:]])
    r0 = leftovers(n, X, K, P, 1.072714, 1.02925, -0.65030); old_his = float((WHIS[:6] * he ** 2).sum() + WHIS[6] * 13.84 ** 2)
    out(f"    his printed surface at his stated solution: {vs(HIS_S, 1.072714, 1.02925, -0.65030):.2f}; at its own lowest point: {vs(HIS_S, me, ge, be):.2f}; the surface made again, at his stated solution: {vs(S, 1.072714, 1.02925, -0.65030):.2f}, at the lowest point of his printed one: {vs(S, me, ge, be):.2f}")
    out(f"    the squares of the 26 modern leftovers he prints on page 238 for that solution: {float((hm ** 2).sum()):.1f}; the old ones at the weights of the surface (his six printed, and 13.84 for 1771 by his own equation (7)): {old_his:.1f}; together {float((hm ** 2).sum()) + old_his:.1f}; by the replay's leftovers: {float((WHIS * r0 ** 2).sum()):.1f}")
    J['surface'] = dict(at_stated=vs(HIS_S, 1.072714, 1.02925, -0.65030), at_least=vs(HIS_S, me, ge, be), modern_squares=float((hm ** 2).sum()), old_weighted=old_his, replay=float((WHIS * r0 ** 2).sum()), again_at_stated=vs(S, 1.072714, 1.02925, -0.65030), again_at_printed_least=vs(S, me, ge, be))
    out(); out('(5) The last figures: the leftovers at the six systems (the part free of the mass and the part that goes with it, each of the 33 conditions) disturbed at random, the surface laid again, its lowest point found again')
    pp, qq = {}, {}
    for k in SYS: pp[k], qq[k], _, _ = residuals(n, X, K, P[k], PRINTED[k])
    def least_of(pp_, qq_):
        S_ = np.array([quad6({k: float((WHIS * pp_[k] ** 2).sum()) for k in SYS}), quad6({k: float(2 * (WHIS * pp_[k] * qq_[k]).sum()) for k in SYS}), quad6({k: float((WHIS * qq_[k] ** 2).sum()) for k in SYS})]); m_, g_, b_ = solve(S_, near=1.08); return place(m_, g_, b_, H, L)['v'], S_
    v0, S_0 = least_of(pp, qq); rng = np.random.default_rng(20261213); J['draws'] = {}
    for sd in (0.03, 0.1, 0.14, 0.25):
        mv = []; dc = []
        for _ in range(1000):
            p2 = {k: pp[k] + sd * rng.standard_normal(33) for k in SYS}; q2 = {k: qq[k] + sd * rng.standard_normal(33) for k in SYS}
            try: v_, S_ = least_of(p2, q2); mv.append(v_ - v0); dc.append(np.sqrt(((S_ - S_0) ** 2).mean()))
            except AssertionError: pass
        mv = np.array(mv); out(f"    disturbed by {sd:.2f} second (root mean square), {len(mv)} draws: the lowest point moves by {np.sqrt((mv ** 2).mean()):.2f} degree (root mean square); beyond half a degree in {100 * np.mean(np.abs(mv) > 0.5):.0f} in a hundred, beyond a degree in {100 * np.mean(np.abs(mv) > 1.0):.0f}; the 18 coefficients of the sum change by {np.mean(dc):.1f} (root mean square)")
        J['draws'][str(sd)] = dict(rms=float(np.sqrt((mv ** 2).mean())), beyond_half=float(np.mean(np.abs(mv) > 0.5)), beyond_one=float(np.mean(np.abs(mv) > 1.0)), coef=float(np.mean(dc)), n=len(mv))
    d = np.sqrt(((S - HIS_S) ** 2).mean()); out(f"    my replay of his sum differs from his print by {d:.1f} in its 18 coefficients (root mean square; the largest {np.abs(S - HIS_S).max():.1f}); its lowest point is {v0 - pe['v']:+.2f} from that of his printed sum")
    J['coef_rms'] = float(d); json.dump(J, open(os.path.expanduser('~/lvmethod/out/numbers4.json'), 'w'), indent=1, default=float)
    open(os.path.expanduser('~/lvmethod/out/chain4.out'), 'w').write('\n'.join(lines) + '\n')
