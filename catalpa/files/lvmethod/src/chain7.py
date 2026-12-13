# chain7.py (13 December 2026): the findings of the checker's report check-self-42 made again by my own program.
# (1) All 33 of his printed leftover formulas (pages 231 to 233: eleven typed by me in chain2.py, twenty-two by the
#     checker, data/final22.tsv) at the six pairs: are the values whole tenths of a second; how far from the reworking.
# (2) His sum of squares made from them, beside his printed sum; the seven old weights fitted freely; the weight of
#     1771 at nought, a 40th, a 20th.
# (3) The mends laid on his own leftovers, with nothing taken from his printed sum.
# (4) The trace of the wrong entry in his six equations: the first four equations use the same multipliers in every
#     pair, so the four mass sums of one pair can be foretold from those of the other five; what the middle pair's
#     differ by is his multipliers for the date of 1756 times the error (less those of 1771 times its error).
# (5) The entry put right with the traced multipliers in the first four equations and each reading in the last two.
# (6) The made-up worlds of chain5.py again: their change of the sum laid on his printed surface; and how far the
#     leftovers stand from the least of the sum, in his print and in the made-up worlds.
import numpy as np, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chain3 import *
from chain2 import FINAL, poly
from chain5 import mults
H = os.path.expanduser
if __name__ == '__main__':
    n, X, K, P = load(); lines = []; J = {}; J5 = json.load(open(H('~/lvmethod/out/numbers5.json')))
    def out(s=''): print(s, flush=True); lines.append(s)
    WHIS = np.where(EX == 1, 1.0, n * EX ** 2 / 10.0); TRUE = float(open(H('~/lvmethod/out/truth.out')).read().split('from the mean equinox of that day ')[1].split(' ')[0])
    new4, new7 = J5['new4'], J5['new7']; d4, d7 = new4 - P[3][3, 0], new7 - P[3][6, 0]; dK = np.zeros(33); dK[6] = -12.6 - 11.9; P2 = {k: P[k].copy() for k in SYS}; P2[3][3, 0] = new4; P2[3][6, 0] = new7
    F33 = dict(FINAL)
    for l in open(H('~/lvmethod/data/final22.tsv')):
        if l.startswith('#') or not l.strip(): continue
        a, b, c = l.split('|'); F33[int(a)] = (tuple(float(x) for x in b.split()), tuple(float(x) for x in c.split()))
    assert sorted(F33) == list(range(1, 34)) and all(len(F33[i][0]) == 6 == len(F33[i][1]) for i in F33)
    ph = {k: np.array([poly(F33[i][0], *GB[k]) for i in range(1, 34)]) for k in SYS}; qh = {k: np.array([poly(F33[i][1], *GB[k]) for i in range(1, 34)]) for k in SYS}          # his own leftovers at the six pairs
    def parts(P_, KK, dconst=None, dm_=None, NE=None):
        pq = {}; hl = {j: {} for j in range(4)}
        for k in SYS:
            Nk = np.array((NE or PRINTED)[k], float)
            if dconst is not None: Nk[:, 6] += dconst[k]
            if dm_ is not None and k in dm_: Nk[:, 7] += dm_[k]
            p_, q_, a_, b_ = residuals(n, X, KK, P_[k], Nk); pq[k] = (p_, q_); hl[0][k], hl[1][k], hl[2][k], hl[3][k] = b_[4], a_[4], b_[5], a_[5]
        return {k: pq[k][0] for k in SYS}, {k: pq[k][1] for k in SYS}, np.array([quad6(hl[0]), quad6(hl[1])]), np.array([quad6(hl[2]), quad6(hl[3])])
    def sums(p, q, W=WHIS): return np.array([quad6({k: float((W * p[k] ** 2).sum()) for k in SYS}), quad6({k: float(2 * (W * p[k] * q[k]).sum()) for k in SYS}), quad6({k: float((W * q[k] ** 2).sum()) for k in SYS})])
    def low(S_, H_, L_, near=1.0727):
        m_, g_, b_ = solve(S_, near=near); return place(m_, g_, b_, H_, L_)['v']
    HS, HH, HL = np.array(HIS_S), np.array(HIS_H), np.array(HIS_L); p0, q0, H0, L0 = parts(P, K); rms = lambda v: float(np.sqrt(np.mean(np.asarray(v) ** 2)))
    out('(1) His 33 printed leftover formulas at the six pairs (396 values: 33 conditions, the part free of the mass and the part with it)')
    allv = np.concatenate([ph[k] for k in SYS] + [qh[k] for k in SYS]); tenth = np.abs(allv * 10 - np.round(allv * 10)); dp = np.concatenate([ph[k] - p0[k] for k in SYS]); dq = np.concatenate([qh[k] - q0[k] for k in SYS])
    out(f'    whole tenths of a second (to 0.001): {int((tenth < 0.01).sum())} of {len(allv)}; his formulas less the reworking: the free part {rms(dp):.2f} (largest {np.abs(dp).max():.2f}), the part with the mass {rms(dq):.2f} ({np.abs(dq).max():.2f})')
    J['tenths'] = int((tenth < 0.01).sum()); J['diff_free'] = rms(dp); J['diff_mass'] = rms(dq)
    out(); out('(2) His sum of squares made from his own printed formulas, beside his printed sum (18 coefficients): root mean square and largest difference')
    for lab, w7 in (('the weights as found (an old sighting: observations times exactness squared over ten; 1771 a 40th)', 0.025), ('1771 at nought', 0.0), ('1771 at a 20th', 0.05)):
        W = WHIS.copy(); W[6] = w7; Sx = sums(ph, qh, W); out(f'    {lab}: from his own formulas {rms(Sx - HS):.2f} (largest {np.abs(Sx - HS).max():.2f}); from the reworking {rms(sums(p0, q0, W) - HS):.2f} ({np.abs(sums(p0, q0, W) - HS).max():.2f})'); J.setdefault('sumfit', {})[str(w7)] = [rms(Sx - HS), float(np.abs(Sx - HS).max())]
    Sh = sums(ph, qh); vh = low(Sh, HH, HL); vp = low(HS, HH, HL); vr = low(sums(p0, q0), H0, L0, 1.08); out(f'    the lowest point of the sum made from his own formulas: {vh - TRUE:+.2f} from Neptune; of his printed sum {vp - TRUE:+.2f}; of the reworking\'s own sum {vr - TRUE:+.2f}'); J['low'] = dict(his_formulas=float(vh - TRUE), printed=float(vp - TRUE), reworking=float(vr - TRUE))
    unit = lambda i: np.array([quad6({k: float(ph[k][i] ** 2) for k in SYS}), quad6({k: float(2 * ph[k][i] * qh[k][i]) for k in SYS}), quad6({k: float(qh[k][i] ** 2) for k in SYS})]).ravel()
    A = np.column_stack([unit(i) for i in range(7)]); rest = HS.ravel() - sum(unit(i) for i in range(7, 33)); w, res, rk, sv = np.linalg.lstsq(A, rest, rcond=None); r_ = rest - A @ w; cov = np.linalg.inv(A.T @ A) * float(r_ @ r_) / (18 - 7); se = np.sqrt(np.diag(cov))
    out('    the seven old weights that best give his 18 printed coefficients (each modern group counting one): ' + ', '.join(f'{w[i]:.4f} (give or take {se[i]:.4f}; by the rule {WHIS[i]:.4f})' for i in range(7)) + f'; left over {rms(r_):.2f}'); J['weights'] = dict(fit=[float(x) for x in w], se=[float(x) for x in se], rule=[float(x) for x in WHIS[:7]])
    out(); out('(3) The mends laid on his own leftovers (his formulas at the six pairs; nothing taken from his printed sum), 1771 at a 40th: the lowest point moves by (degrees; plus is forward); beside it the same mend laid on his printed sum as in chain5.py')
    READ = (('a half, to tenths', 1, True), ('a half, not rounded', 1, False), ('a quarter, to tenths', 2, True), ('a quarter, not rounded', 2, False), ('none at all', None, None)); J['own'] = {}
    def on_his(args):
        p1, q1, H1, L1 = parts(*args); Ha, La = HH + (H1 - H0), HL + (L1 - L0); pa = {k: ph[k] + (p1[k] - p0[k]) for k in SYS}; qa = {k: qh[k] + (q1[k] - q0[k]) for k in SYS}
        return low(sums(pa, qa), Ha, La) - vh, low(HS + (sums(p1, q1) - sums(p0, q0)), Ha, La) - vp
    for name, power, grid in READ:
        M4 = mults(n, X, P, power, grid, 3) if power else {k: np.zeros(6) for k in SYS}; M7 = mults(n, X, P, power, grid, 6) if power else {k: np.zeros(6) for k in SYS}; dm_ = {3: M4[3] * d4 + M7[3] * d7}; dc = {k: M7[k] * dK[6] for k in SYS}
        a = on_his((P2, K, None, dm_)); b = on_his((P, K + dK, dc, None)); c = on_his((P2, K + dK, dc, dm_))
        out(f'    {name:22s} | the table put right {a[0]:+.2f} ({a[1]:+.2f}) | 1771 put right {b[0]:+.2f} ({b[1]:+.2f}) | both {c[0]:+.2f} ({c[1]:+.2f}); with both right it stands {vh + c[0] - TRUE:+.2f} from Neptune ({vp + c[1] - TRUE:+.2f})'); J['own'][name] = dict(table=[float(a[0]), float(a[1])], y1771=[float(b[0]), float(b[1])], both=[float(c[0]), float(c[1])])
    out(); out('(4) The trace. For each pair: its column for a planet on a circle (33 dates) written as a combination of the 22 other columns whose sums are printed (Uranus\'s four, the constants, the twelve columns of the shape, the other five pairs\' columns of the mass); its four printed mass sums (the first four of its six equations) less the same combination of the printed sums')
    def trace(k, col, NE, TAB=P):
        """The first four of the six equations are sums over the 33 dates with multipliers that are the same in every pair. Every printed sum of those four equations is such a sum of a known column: the four columns of Uranus's corrections and the constants (common to the pairs), and for each pair its two columns of the shape and its column of the mass. The column col (pair k's column of the mass) is written as a combination of all the others (22 columns); the same combination of their printed sums foretells pair k's four mass sums."""
        cols = [X[:, j] for j in range(4)] + [K]; sm = [np.array(NE[1], float)[:4, j] for j in range(4)] + [np.array(NE[1], float)[:4, 6]]
        for j in SYS:
            cols += [TAB[j][:, 1], TAB[j][:, 2]]; sm += [np.array(NE[j], float)[:4, 4], np.array(NE[j], float)[:4, 5]]
            if j != k: cols.append(TAB[j][:, 0]); sm.append(np.array(NE[j], float)[:4, 7])
        B = np.column_stack(cols); sc = np.abs(B).max(0); c, *_ = np.linalg.lstsq(B / sc, col, rcond=None); c = c / sc; e = col - B @ c
        return np.array(NE[k], float)[:4, 7] - sum(c[i] * sm[i] for i in range(len(sm))), rms(e), c
    clean = []
    for k in SYS:
        if k == 3: continue
        d, e, c = trace(k, P[k][:, 0], PRINTED); clean += list(d); out(f'    pair {k}: {" ".join(f"{x:+.2f}" for x in d)} (the combination leaves {e:.2f} second in the column)')
    T, e3, c3 = trace(3, P2[3][:, 0], PRINTED); Tp, e3p, _ = trace(3, P[3][:, 0], PRINTED)
    out(f'    the five clean pairs: root mean square {rms(clean):.2f}, largest {np.abs(clean).max():.2f}'); out(f'    the middle pair, its column as it should be: T = {" ".join(f"{x:+.2f}" for x in T)} (the combination leaves {e3:.2f}); its column as printed: {" ".join(f"{x:+.2f}" for x in Tp)} ({e3p:.2f})')
    J['trace'] = dict(T=[float(x) for x in T], clean_rms=rms(clean), clean_max=float(np.abs(clean).max()), printed=[float(x) for x in Tp])
    out('    what T would be by each reading of his rule (the multipliers of the fourth date times the error of its entry, plus those of the seventh times its error):')
    for name, power, grid in READ[:4]:
        M4 = mults(n, X, P, power, grid, 3)[3][:4]; M7 = mults(n, X, P, power, grid, 6)[3][:4]; Tr = -(M4 * d4 + M7 * d7); out(f'      {name:22s}: {" ".join(f"{x:+.2f}" for x in Tr)}; less T: {" ".join(f"{x:+.2f}" for x in Tr - T)}; the multipliers of the fourth date {" ".join(f"{x:+.2f}" for x in M4)}, of the seventh {" ".join(f"{x:+.2f}" for x in M7)}'); J['trace'][name] = [float(x) for x in Tr]
    M7q = mults(n, X, P, 2, True, 6)[3][:4]; M4t = (T + d7 * M7q) / (-d4); out(f'    his multipliers for the fourth date read off T, those of the seventh taken by the quarter reading to tenths ({" ".join(f"{x:+.1f}" for x in M7q)}): {" ".join(f"{x:+.2f}" for x in M4t)}'); J['trace']['M4'] = [float(x) for x in M4t]
    out('    the method tried where the answer is known: six equations made by each reading of his rule from the table as printed, the sums rounded as he prints them. There the foretelling is out by a little that is nearly the same in every world (the combination does not fit the column exactly, and what it leaves is multiplied too). For the middle pair, T found less T planted:')
    def full(power, grid):
        w_ = n * EX ** power; Mx = {}
        for k in SYS:
            U = np.column_stack([X, P[k][:, 1], P[k][:, 2]]); raw = U * w_[:, None]; s_ = raw * 10.0 / np.abs(raw).max(0); Mx[k] = np.round(s_, 1) if grid else s_
        return Mx
    errs = []; bias = {k: [] for k in SYS}
    for name, power, grid in READ[:4]:
        Mx = full(power, grid); NE = {k: Mx[k].T @ np.column_stack([X, P[k][:, 1], P[k][:, 2], K, P[k][:, 0]]) for k in SYS}
        for k in SYS: NE[k][:, 4:6] = np.round(NE[k][:, 4:6]); NE[k][:, 6:] = np.round(NE[k][:, 6:], 1); NE[k][:, :4] = np.round(NE[k][:, :4], 3)          # rounded as he prints them
        Tt, _, _ = trace(3, P2[3][:, 0], NE); true = -(Mx[3][3, :4] * d4 + Mx[3][6, :4] * d7); errs += list(Tt - true); bias[3].append(Tt - true); out(f'      world made with "{name}": {" ".join(f"{x:+.2f}" for x in Tt - true)}')
        for k in SYS:
            if k != 3: bias[k].append(trace(k, P[k][:, 0], NE)[0])
    bias = {k: np.mean(bias[k], axis=0) for k in SYS}; spread = max(float(np.abs(np.array(v) - bias[3]).max()) for v in [errs[i:i + 4] for i in range(0, 16, 4)])
    out(f'      their mean {" ".join(f"{x:+.2f}" for x in bias[3])}; no world further from that mean than {spread:.2f}')
    cc = []
    for k in SYS:
        if k != 3: cc += list(trace(k, P[k][:, 0], PRINTED)[0] - bias[k])
    Tc = T - bias[3]; out(f'    with that taken out: the five clean pairs of his print: root mean square {rms(cc):.2f}, largest {np.abs(cc).max():.2f}; the middle pair: T = {" ".join(f"{x:+.2f}" for x in Tc)}')
    M4t = (Tc + d7 * M7q) / (-d4); out(f'    his multipliers for the fourth date read off that T (those of the seventh taken as {" ".join(f"{x:+.1f}" for x in M7q)}): {" ".join(f"{x:+.2f}" for x in M4t)}')
    J['trace'].update(Tc=[float(x) for x in Tc], bias=[float(x) for x in bias[3]], spread=spread, clean_rms_c=rms(cc), clean_max_c=float(np.abs(cc).max()), M4c=[float(x) for x in M4t], planted_rms=rms(errs), planted_max=float(np.abs(errs).max()))
    for name, power, grid in READ[:4]:
        Tr = np.array(J['trace'][name]); out(f'      {name:22s} less that T: {" ".join(f"{x:+.2f}" for x in Tr - Tc)}; in units of the clean pairs\' scatter ({rms(cc):.2f}): {" ".join(f"{x / rms(cc):+.1f}" for x in Tr - Tc)}')
    out(f'      none at all            less that T: {" ".join(f"{x:+.2f}" for x in -Tc)}; in units of the scatter: {" ".join(f"{x / rms(cc):+.1f}" for x in -Tc)}')
    out(); out('(5) The entry put right with that T in the first four equations and each reading of his rule in the fifth and sixth; laid on his own leftovers (and on his printed sum): the lowest point moves; with 1771 right too (its six multipliers by the same reading) it stands from Neptune; 1771 alone moves it')
    J['traced'] = {}
    for name, power, grid, fac in (('a quarter, not rounded', 2, False, 1.0), ('a quarter, to tenths', 2, True, 1.0), ('1.2 times a quarter', 2, False, 1.2), ('a half, not rounded', 1, False, 1.0), ('a half, to tenths', 1, True, 1.0), ('none at all in those two', None, None, 1.0)):
        M4 = mults(n, X, P, power, grid, 3) if power else {k: np.zeros(6) for k in SYS}; M7 = mults(n, X, P, power, grid, 6) if power else {k: np.zeros(6) for k in SYS}
        d3 = np.concatenate([-Tc, fac * (M4[3][4:] * d4 + M7[3][4:] * d7)]); dc = {k: fac * M7[k] * dK[6] for k in SYS}; a = on_his((P2, K, None, {3: d3})); b = on_his((P, K + dK, dc, None)); c = on_his((P2, K + dK, dc, {3: d3}))
        out(f'    {name:26s} | the table put right {a[0]:+.2f} ({a[1]:+.2f}) | with 1771 right too it stands {vh + c[0] - TRUE:+.2f} ({vp + c[1] - TRUE:+.2f}) | 1771 alone {b[0]:+.2f} ({b[1]:+.2f})'); J['traced'][name] = dict(table=[float(a[0]), float(a[1])], all_off=[float(vh + c[0] - TRUE), float(vp + c[1] - TRUE)], y1771=[float(b[0]), float(b[1])])
    out(); out('(6) The made-up worlds of chain5.py: the change of the sum that the planted wrong entries make there, laid on his printed surface; and how far the leftovers stand from the least of the sum (how much the sum at a pair could fall if its six unknowns were at their best for it, the mass at 1.03)')
    def could_fall(p, q, k, m=1.03):
        r = p[k] + m * q[k]; U = np.column_stack([X, P[k][:, 1], P[k][:, 2]]); G = U.T @ (WHIS[:, None] * U); g = U.T @ (WHIS * r); return float(g @ np.linalg.solve(G, g)), float((WHIS * r * r).sum())
    out('    his own printed leftovers: ' + '; '.join(f'pair {k}: {could_fall(ph, qh, k)[0]:.1f} of {could_fall(ph, qh, k)[1]:.1f}' for k in SYS)); J['fall_his'] = {k: could_fall(ph, qh, k) for k in SYS}
    J['made'] = {}
    for name, power, grid in READ[:4]:
        Mx = full(power, grid); ne = lambda P_, KK: {k: Mx[k].T @ np.column_stack([X, P_[k][:, 1], P_[k][:, 2], KK, P_[k][:, 0]]) for k in SYS}; KR = K + dK
        pr, qr, Hr, Lr = parts(P2, KR, NE=ne(P2, KR)); ps, qs, Hs, Ls = parts(P, KR, NE=ne(P, KR)); vr_ = low(sums(pr, qr), Hr, Lr, 1.0); vs_ = low(sums(ps, qs), Hs, Ls, 1.0); laid = low(HS + (sums(ps, qs) - sums(pr, qr)), HH + (Hs - Hr), HL + (Ls - Lr)) - vp
        out(f'    world made with "{name}": the wrong entries planted move its own lowest point {vs_ - vr_:+.2f}; the same change of the sum laid on his printed surface moves his {laid:+.2f}; in that world the sum at the middle pair could fall by {could_fall(pr, qr, 3)[0]:.1f} of {could_fall(pr, qr, 3)[1]:.1f}'); J['made'][name] = dict(own=float(vs_ - vr_), laid=float(laid), fall=could_fall(pr, qr, 3))
    from chain1 import normals
    out('    and where the lowest point falls when his six equations are formed afresh from his own figures by a reading of his rule (from Neptune, degrees): with the two entries and the number for 1771 as he had them, and with all put right')
    J['afresh'] = {}
    for name, power, grid in READ[:4] + (('his rule as stated (whole numbers; tenths under two; exactness a half)', 0, None),):
        if power: Mx = full(power, grid); ne = lambda P_, KK: {k: Mx[k].T @ np.column_stack([X, P_[k][:, 1], P_[k][:, 2], KK, P_[k][:, 0]]) for k in SYS}
        else: ne = lambda P_, KK: {k: normals(n, X, KK, P_[k])[0] for k in SYS}
        res = []
        for P_, KK in ((P, K), (P2, K + dK)):
            p_, q_, H_, L_ = parts(P_, KK, NE=ne(P_, KK)); res.append(low(sums(p_, q_), H_, L_, 1.0) - TRUE)
        out(f'    {name}: as he had them {res[0]:+.2f}; all put right {res[1]:+.2f}'); J['afresh'][name] = [float(res[0]), float(res[1])]
    out(); out('(7) The row his page 209 prints under 1715,27 (the sighting of 7 March 1715, which is 1715.18): his formula for the middle pair, the pull on the place seen from the Sun, for the mass')
    from chain5 import formula
    GR = np.pi / 200.0
    for lab, yr in (('at 1715.27', 1715.27), ('on 7 March 1715', 1715.0 + (31 + 28 + 6.5) / 365.0)):
        t_ = np.array([yr - 1800.0]); lU = (192.78 + (400.0 / 84.0139) * t_) * GR; (dm_, _, _), (rm_, _, _) = formula(3, t_, lU, lU - 186.12 * GR); out(f'    {lab}: {dm_[0]:+.2f} (and {rm_[0] / 100:+.2f} for the hundredth of the distance); he prints +50.8 and -2.4'); J.setdefault('row1715', {})[lab] = float(dm_[0])
    json.dump(J, open(H('~/lvmethod/out/numbers7.json'), 'w'), indent=1); open(H('~/lvmethod/out/chain7.out'), 'w').write('\n'.join(lines) + '\n')
