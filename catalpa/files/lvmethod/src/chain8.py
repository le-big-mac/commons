# chain8.py (13 December 2026, a look after the rewrite; nothing predicted): how he formed his six equations.
# (1) His multipliers recovered from his print. Each of the first four of his six equations (those for Uranus's four
#     corrections) has the same 33 multipliers in every pair, so it has 23 printed sums: against Uranus's four columns,
#     the constants, and for each of the six pairs its two columns of the shape and its column of the mass. A lattice
#     search finds the multipliers on his grid (whole numbers; tenths under two; the old sightings to hundredths) that
#     give all 23 sums to the last printed figure.
# (2) The convention read off them, applied to the twelve equations that differ from pair to pair (those for m'h' and
#     m'l'): which of their 96 printed sums come back.
# (3) The one that does not: the constant of the fifth equation of the second pair. Which figure his reckoning used.
# (4) Plain readings of how it may have arisen, by kind.
# (5) That constant put right: where the lowest point of his surface goes.
# (6) The four slips together, with his multipliers as recovered.
import numpy as np, sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chain3 import *
from chain2 import FINAL, poly
from chain4 import his_way as _his_way
from lll import lll
from cvp import enumerate_close
sys.setrecursionlimit(10000); H = os.path.expanduser
def his_way(S):
    try: return _his_way(S)
    except ValueError: return float('nan'), float('nan'), float('nan'), None
n, X, K, P = load(); WHIS = np.where(EX == 1, 1.0, n * EX ** 2 / 10.0)
def convention(raw, top, cut=2.0):
    """His convention as recovered: the products scaled so that the largest is 'top' (just short of 11); whole numbers by cutting off the fraction; tenths (rounded) below two."""
    x = raw / np.abs(raw).max() * top; return np.where(np.abs(x) >= cut, np.trunc(x), np.round(x, 1)), x
def search(V, S, sig, x, fixed, eps=0.5, R2=40.0, gold='his', cut=2.0, drop=(), maxsol=2000, sd_old=None, sd_tenth=None):
    """Multipliers near the scaled products x that give the sums S. fixed: None (all free: whole numbers above the cut, tenths below, the old seven to hundredths) or an array of the whole-number multipliers to hold (then only the tenths and the old seven are free)."""
    g = np.where(np.abs(x) >= cut, 1.0, 0.1)          # his page 226: whole numbers, or tenths when under two; 'for the first equation only' hundredths
    if gold == 'his': g[0] = 0.01 if abs(x[0]) < cut else g[0]
    else: g[:7] = np.where(np.abs(x[:7]) >= cut, g[:7], gold)
    W = 1.0 / (2 * sig); W = W.copy()
    for j in drop: W[j] = 0.0
    if fixed is None:
        free = np.arange(33); mu0 = np.where(np.abs(x) >= cut, x - 0.5 * np.sign(x), x); pw = np.sqrt(eps) * np.where(g < 0.05, 3.0, 1.0); base = np.zeros(33)
    else:
        free = np.array([i for i in range(33) if g[i] < 0.5]); mu0 = x.copy(); pw = np.where(np.arange(33) < 7, 1.0 / sd_old, 1.0 / sd_tenth); base = np.where(g >= 0.5, fixed, 0.0)
    B = np.hstack([(V[free] * g[free][:, None]) * W[None, :], np.diag(pw[free] * g[free])[:, :]]); t = np.concatenate([(S - V.T @ base) * W, pw[free] * mu0[free]])
    Bred, U = lll(B); sols, cnt, perp = enumerate_close(Bred, t, R2, limit=2000000, maxsol=maxsol); out = []
    for d2, c in sols:
        mu = base.copy(); mu[free] = (c @ U) * g[free]; r = (V.T @ mu - S) / sig; keep = [j for j in range(len(S)) if j not in drop]; out.append((float(r[keep] @ r[keep]), float(d2), mu, r))
    out.sort(key=lambda z: z[1]); return out
if __name__ == '__main__':
    lines = []; J = {}; TRUE = float(open(H('~/lvmethod/out/truth.out')).read().split('from the mean equinox of that day ')[1].split(' ')[0]); J5 = json.load(open(H('~/lvmethod/out/numbers5.json')))
    def out(s=''): print(s, flush=True); lines.append(s)
    f = lambda v, d=2: ' '.join(f'{z:.{d}f}'.rstrip('0').rstrip('.') if abs(z) > 1e-9 else '0' for z in v); rms = lambda v: float(np.sqrt(np.mean(np.asarray(v) ** 2)))
    # ---------- (1) ----------
    cols = [X[:, j] for j in range(4)] + [K]; names = ['A', 'B', 'C', 'D', 'K']; sig = [0.001, 0.01, 0.001, 0.001, 0.1]
    for k in SYS: cols += [P[k][:, 1], P[k][:, 2], P[k][:, 0]]; names += [f'h{k}', f'l{k}', f'm{k}']; sig += [1.0, 1.0, 0.1]
    V23 = np.column_stack(cols); sig23 = np.array(sig)
    def printed23(eq):
        s = [np.array(PRINTED[1], float)[eq, j] for j in range(4)] + [np.array(PRINTED[1], float)[eq, 6]]
        for k in SYS: s += [np.array(PRINTED[k], float)[eq, 4], np.array(PRINTED[k], float)[eq, 5], np.array(PRINTED[k], float)[eq, 7]]
        return np.array(s)
    out('(1) The first four of his six equations: 33 multipliers, the same in every pair; 23 printed sums each. Every set of multipliers on his grid as he states it on his page 226 (whole numbers; tenths under two; hundredths for the first of the 33 equations only) within a radius of the products coefficient x number of observations x exactness squared, scaled so that the largest is just short of 11; those that give the 23 sums')
    M = {}; J['shared'] = {}
    for eq in range(4):
        raw = X[:, eq] * n * EX ** 2; cv, x = convention(raw, 10.995); sols = search(V23, printed23(eq), sig23, x, None)
        assert sols and len(sols) < 2000, (eq, len(sols)); b = min(sols, key=lambda z: z[0]); good = [s for s in sols if s[0] < 3 * b[0]]; modern = set(tuple(np.round(s[2][7:], 1)) for s in good); whole = set(tuple(np.round(s[2][np.abs(x) >= 2.0], 1)) for s in sols)
        nxt = sorted(s[0] for s in sols)[1] if len(sols) > 1 else float('nan')
        agree = max((int((np.abs(convention(raw, top)[0][7:] - b[2][7:]) < 1e-9).sum()), float(top)) for top in np.arange(10.5, 11.3, 0.0005)); cvb = convention(raw, agree[1])[0]
        out(f'  equation {eq + 1}: {len(sols)} sets within the radius; the best gives the 23 sums to {np.sqrt(b[0] / 23):.1f} units of their last figures (root mean square; {np.abs(b[3]).max():.1f} at most); the next best to {np.sqrt(nxt / 23):.1f}; the whole-number multipliers are the same in all {len(sols)}: {"yes" if len(whole) == 1 else "NO, " + str(len(whole)) + " ways"}; sets within three times the best misfit: {len(good)}, differing in ' + (', '.join(sorted(set(str(i + 1) for s in good for i in range(33) if abs(s[2][i] - b[2][i]) > 1e-9))) or 'nothing'))
        out('     found:      ' + f(b[2])); out('     products x: ' + f(x))
        others = sorted([s_ for s_ in good if np.abs(s_[2] - b[2]).max() > 1e-9], key=lambda z: z[0]); far = None
        if others:
            o = others[0]; wh = np.abs(o[2]) >= 2.0; far = dict(rms=float(np.sqrt(o[0] / 23)), largest=float(np.abs(o[2]).max()), whole=int(wh.sum()), by_rule=max(int((np.abs(convention(raw, top)[0][wh] - o[2][wh]) < 1e-9).sum()) for top in np.arange(9.0, 13.0, 0.002)), differs=int((np.abs(o[2] - b[2]) > 1e-9).sum()))
            out(f'     the other set within three times the best misfit: it gives the sums to {far["rms"]:.1f} units; it differs from the best in {far["differs"]} of the 33; its largest multiplier is {far["largest"]:g}; of its {far["whole"]} whole numbers the rule (at any scale of the largest from 9 to 13) gives at most {far["by_rule"]}')
        out(f'     the convention (largest {agree[1]:.3f}; whole numbers cut, tenths rounded) gives {agree[0]} of the 26 modern ones; where it differs (condition, convention, found): ' + str([(i + 1, float(cvb[i]), float(np.round(b[2][i], 1))) for i in range(7, 33) if abs(cvb[i] - b[2][i]) > 1e-9]) + f'; by rounding to the nearest instead of cutting, the convention would give {int((np.abs(np.where(np.abs(x) >= 2, np.rint(x), np.round(x, 1))[7:] - b[2][7:]) < 1e-9).sum())} of the 26')
        fine = search(V23, printed23(eq), sig23, x, None, gold=0.01, maxsol=60); bf = min(fine, key=lambda z: z[0]); out(f'     with all seven old sightings allowed hundredths instead: the best gives the sums to {np.sqrt(bf[0] / 23):.1f} units, the old seven {f(bf[2][:7])}; the 26 modern ones the same as above: {"yes" if np.abs(bf[2][7:] - b[2][7:]).max() < 1e-9 else "no"}')
        M[eq] = b[2].copy(); J['shared'][str(eq + 1)] = dict(found=[float(z) for z in b[2]], misfit=float(b[0]), worst=float(np.abs(b[3]).max()), nsets=len(sols), next=float(nxt), modern_unique=len(modern) == 1, whole_unique=len(whole) == 1, near=len(good), far=far, top=agree[1], agree=agree[0], round_agree=int((np.abs(np.where(np.abs(x) >= 2, np.rint(x), np.round(x, 1))[7:] - b[2][7:]) < 1e-9).sum()), fine_misfit=float(bf[0]), fine_old=[float(z) for z in bf[2][:7]])
    out(f'  his multipliers for the date of 1756 (condition 4) in those four equations: {f([M[e][3] for e in range(4)])}; for 1771 (condition 7): {f([M[e][6] for e in range(4)])}')
    # ---------- (2) ----------
    SIG8 = np.array([0.001, 0.01, 0.001, 0.001, 1.0, 1.0, 0.1, 0.1]); NM = ['A', 'B', 'C', 'D', 'h', 'l', 'K', 'm']
    def cols8(k): return np.column_stack([X, P[k][:, 1], P[k][:, 2], K, P[k][:, 0]])
    def best8(k, e, drop=()):
        raw = P[k][:, 1 if e == 4 else 2] * n * EX ** 2; S = np.array(PRINTED[k], float)[e]; seen = {}; best = None
        for top in np.arange(10.4, 11.2, 0.001):
            cv, x = convention(raw, top); key = tuple(cv[np.abs(x) >= 2.0])
            if key in seen: continue
            seen[key] = top; sols = search(cols8(k), S, SIG8, x, cv, R2=60.0, drop=drop, maxsol=6, sd_old=0.08, sd_tenth=0.12)
            if sols and (best is None or sols[0][1] < best[0][1]): best = (sols[0], float(top), cv, x)
        return best
    out(); out('(2) The twelve equations that differ from pair to pair (the fifth, for m\'h\', and the sixth, for m\'l\'): eight printed sums each. The whole-number multipliers held at the convention (the scale of the largest tried from 10.4 to 11.2); the tenths within a tenth or two of it; the seven old ones near their products, in tenths (hundredths for the first). What the eight printed sums then miss by, in units of their last figures; and the sum of the constants foretold from the other seven sums alone')
    PS = {}; J['pairs'] = {}
    for k in SYS:
        for e in (4, 5):
            b = best8(k, e); bk = best8(k, e, drop=(6,)); S = np.array(PRINTED[k], float)[e]; solk = bk[0]; fore = float(cols8(k)[:, 6] @ solk[2])
            if b is None:
                out(f'  pair {k}, equation {e + 1}: NO set of multipliers within the radius gives its eight sums | the constants\' sum: printed {S[6]:.1f}, foretold from the other seven {fore:.1f}, printed less foretold {S[6] - fore:+.1f}')
                PS[(k, e)] = (solk[2].copy(), solk[2].copy()); J['pairs'][f'{k}-{e + 1}'] = dict(misses=None, rms=None, top=bk[1], K_printed=float(S[6]), K_foretold=fore, found=None, found_without_K=[float(z) for z in solk[2]], products=[float(z) for z in bk[3]]); continue
            sol, top, cv, x = b; ndiff = int((np.abs(sol[2][7:] - cv[7:]) > 1e-9).sum())
            out(f'  pair {k}, equation {e + 1}: largest {top:.3f}; misses ' + ' '.join(f'{NM[j]} {sol[3][j]:+.1f}' for j in range(8)) + f' (root mean square {np.sqrt(sol[0] / 8):.1f}); tenths that differ from the convention: {ndiff}; the old seven: {f(sol[2][:7])} (their products: {f(x[:7])}) | the constants\' sum: printed {S[6]:.1f}, foretold from the other seven {fore:.1f}, printed less foretold {S[6] - fore:+.1f}')
            PS[(k, e)] = (sol[2].copy(), solk[2].copy()); J['pairs'][f'{k}-{e + 1}'] = dict(misses=[float(z) for z in sol[3]], rms=float(np.sqrt(sol[0] / 8)), top=top, K_printed=float(S[6]), K_foretold=fore, found=[float(z) for z in sol[2]], found_without_K=[float(z) for z in solk[2]], products=[float(z) for z in x])
    out('  the scale of the largest at which the convention gives the whole-number multipliers found, equation by equation (the four shared, then the twelve): from, to')
    wins = []
    def window(raw, found):
        ok = [float(top) for top in np.arange(10.3, 11.3001, 0.0002) if all(abs(convention(raw, top)[0][i] - found[i]) < 1e-9 for i in range(33) if abs(convention(raw, top)[1][i]) >= 2.0 and abs(found[i]) >= 2.0 and i >= 7) and int((np.abs(convention(raw, top)[1][7:]) >= 2.0).sum()) == int((np.abs(found[7:]) >= 2.0).sum())]
        return (min(ok), max(ok)) if ok else (float('nan'), float('nan'))
    for eq in range(4): wins.append(window(X[:, eq] * n * EX ** 2, M[eq]))
    for k in SYS:
        for e in (4, 5): wins.append(window(P[k][:, 1 if e == 4 else 2] * n * EX ** 2, PS[(k, e)][1] if (k, e) == (2, 4) else PS[(k, e)][0]))
    out('    ' + '; '.join(f'{a_:.4f} to {b_:.4f}' for a_, b_ in wins)); lo_, hi_ = max(a_ for a_, b_ in wins), min(b_ for a_, b_ in wins); out(f'    one scale serves all sixteen: from {lo_:.4f} to {hi_:.4f}' if lo_ <= hi_ else f'    no one scale serves all sixteen ({lo_:.4f} > {hi_:.4f})'); J['windows'] = dict(each=[[a_, b_] for a_, b_ in wins], lo=lo_, hi=hi_)
    mu25 = PS[(2, 4)][1]; S25 = np.array(PRINTED[2], float)[4]; r25 = (cols8(2).T @ mu25 - S25) / SIG8; KR = float(cols8(2)[:, 6] @ mu25); J['K5'] = dict(printed=float(S25[6]), right=KR, diff=float(S25[6] - KR), misses_other=[float(z) for z in r25])
    out(f'  the fifth equation of the second pair, its constant left out of the fit: the other seven sums miss by ' + ' '.join(f'{NM[j]} {r25[j]:+.1f}' for j in range(8) if j != 6) + f'; multipliers: {f(mu25)}'); out(f'  its constant by those multipliers: {KR:.1f}; he prints {S25[6]:.1f}: {S25[6] - KR:+.1f}')
    # ---------- (3) ----------
    F33 = dict(FINAL)
    for l in open(H('~/lvmethod/data/final22.tsv')):
        if l.startswith('#') or not l.strip(): continue
        a, b, c = l.split('|'); F33[int(a)] = (tuple(float(z) for z in b.split()), tuple(float(z) for z in c.split()))
    ph = {k: np.array([poly(F33[i][0], *GB[k]) for i in range(1, 34)]) for k in SYS}; qh = {k: np.array([poly(F33[i][1], *GB[k]) for i in range(1, 34)]) for k in SYS}
    def parts(K5=None, P_=P, KK=K, dconst=None, dm_=None):
        p, q, hl, sol = {}, {}, {j: {} for j in range(4)}, {}
        for k in SYS:
            Nk = np.array(PRINTED[k], float)
            if K5 is not None and k == 2: Nk[4, 6] = K5
            if dconst is not None: Nk[:, 6] += dconst[k]
            if dm_ is not None and k in dm_: Nk[:, 7] += dm_[k]
            p[k], q[k], a_, b_ = residuals(n, X, KK, P_[k], Nk); hl[0][k], hl[1][k], hl[2][k], hl[3][k] = b_[4], a_[4], b_[5], a_[5]; sol[k] = (a_, b_)
        return p, q, np.array([quad6(hl[0]), quad6(hl[1])]), np.array([quad6(hl[2]), quad6(hl[3])]), sol
    def sums(p, q): return np.array([quad6({k: float((WHIS * p[k] ** 2).sum()) for k in SYS}), quad6({k: float(2 * (WHIS * p[k] * q[k]).sum()) for k in SYS}), quad6({k: float((WHIS * q[k] ** 2).sum()) for k in SYS})])
    def low(S_, H_, L_, near=1.0727):
        best = None
        for nr in (near, 1.0, 1.1, 1.2):
            try:
                m_, g_, b_ = solve(S_, near=nr); c = S_[0] + m_ * S_[1] + m_ * m_ * S_[2]; val_ = float(c @ np.array([1, g_, b_, g_ * g_, b_ * b_, g_ * b_]))
                if best is None or val_ < best[0] - 1e-9: best = (val_, place(m_, g_, b_, H_, L_)['v'], m_, g_, b_)
            except Exception: pass
        return best[1], best[2], best[3], best[4]
    HS, HH, HL = np.array(HIS_S), np.array(HIS_H), np.array(HIS_L); p0, q0, H0, L0, sol0 = parts()
    HIS134 = ((-45.630, 22.985), (-0.0410, 0.2032), (-32.912, 46.794), (66.225, -37.480), (-0.25814, 0.098473), (-0.13834, 0.079769))          # his own solution of the second set, his page 230, as I read it on the scan
    out(); out('(3) Which constant did his reckoning use? His own printed solution of the second set (no. 134, his page 230), and his 33 printed leftover formulas at the second pair, beside the printed equations solved with each constant')
    out('    his page 230, the parts free of the mass: ' + ' '.join(f'{a:+.5g}' for a, b in HIS134) + '; the parts with the mass: ' + ' '.join(f'{b:+.5g}' for a, b in HIS134)); J['which'] = {}
    for lab, K5 in ((f'with {S25[6]:.1f}, as printed', None), (f'with {KR:.1f}', KR)):
        p1, q1, H1, L1, sol = parts(K5); d = ph[2] - p1[2]; a_, b_ = sol[2]
        out(f'    {lab}: solved, free of the mass: ' + ' '.join(f'{z:+.5g}' for z in a_) + f'; his leftover formulas less the reworking at that pair: root mean square {rms(d):.2f}, largest {np.abs(d).max():.2f}; the sum of squares at that pair (mass 1.03) {float((WHIS * (p1[2] + 1.03 * q1[2]) ** 2).sum()):.0f}'); J['which'][lab] = dict(solution=[float(z) for z in a_], rms=rms(d), largest=float(np.abs(d).max()))
    N2 = np.array(PRINTED[2], float); ah = np.array([a for a, b in HIS134]); bh = np.array([b for a, b in HIS134]); rf = N2[:, :6] @ ah + N2[:, 6]; rm = N2[:, :6] @ bh + N2[:, 7]
    out('    his own printed solution put back into his six printed equations of the second pair: what is left, the part free of the mass: ' + ' '.join(f'{z:+.1f}' for z in rf) + '; the part with the mass: ' + ' '.join(f'{z:+.1f}' for z in rm) + f'; and in the fifth with {KR:.1f} for its constant: {rf[4] - (S25[6] - KR):+.1f}')
    J['which']['back'] = dict(free=[float(z) for z in rf], mass=[float(z) for z in rm], fifth_right=float(rf[4] - (S25[6] - KR)))
    # ---------- (4) ----------
    out(); out(f'(4) How the {S25[6] - KR:+.1f} may have arisen: plain slips in adding the 33 products multiplier x constant, by kind; those that change the sum by that much to within 1.0')
    pr = mu25 * K; want = S25[6] - KR; hits = []; tried = 0
    kinds = [('a product left out', lambda i: -pr[i]), ('a product taken with the wrong sign', lambda i: -2 * pr[i]), ('a product entered at a tenth of itself', lambda i: -0.9 * pr[i]), ('a product entered at ten times itself', lambda i: 9 * pr[i]), ('a product entered twice', lambda i: pr[i]),
             ('the multiplier of the condition before used', lambda i: (mu25[i - 1] - mu25[i]) * K[i] if i > 0 else None), ('the multiplier of the condition after used', lambda i: (mu25[i + 1] - mu25[i]) * K[i] if i < 32 else None),
             ('the constant of the condition before used', lambda i: mu25[i] * (K[i - 1] - K[i]) if i > 0 else None), ('the constant of the condition after used', lambda i: mu25[i] * (K[i + 1] - K[i]) if i < 32 else None),
             ('the multiplier taken with the wrong sign and the product left as it was (no change)', lambda i: None), ('the constant read with its two last figures changed over', lambda i: mu25[i] * (float(f'{abs(K[i]):.1f}'[:-3] + f'{abs(K[i]):.1f}'[-1] + '.' + f'{abs(K[i]):.1f}'[-3]) * np.sign(K[i]) - K[i]) if abs(K[i]) >= 1 else None),
             ('the multiplier a whole number too large', lambda i: np.sign(mu25[i]) * K[i] if abs(mu25[i]) >= 2 else None), ('the multiplier a whole number too small', lambda i: -np.sign(mu25[i]) * K[i] if abs(mu25[i]) >= 2 else None)]
    for name, fn in kinds:
        for i in range(33):
            d = fn(i)
            if d is None: continue
            tried += 1
            if abs(d - want) < 1.0: hits.append((name, i + 1, float(d)))
    out(f'    {tried} single slips of {len(kinds) - 1} kinds tried; within 1.0 of {want:+.1f}: {len(hits)}')
    for name, i, d in hits: out(f'      {name}: condition {i} (multiplier {mu25[i - 1]:g}, constant {K[i - 1]:g}, product {pr[i - 1]:+.2f}): the sum changes by {d:+.2f}')
    # two products left out, or two signs
    pairs2 = [(i + 1, j + 1, float(-pr[i] - pr[j])) for i, j in itertools.combinations(range(33), 2) if abs(-pr[i] - pr[j] - want) < 0.5]; out(f'    two products left out together, within 0.5: {len(pairs2)} of {33 * 32 // 2} pairs' + (': ' + str(pairs2) if pairs2 else ''))
    alld = [float(fn(i)) for name, fn in kinds for i in range(33) if fn(i) is not None]; tg = np.arange(20.0, 80.0001, 0.1); cnt_ = np.array([sum(abs(d - t_) < 1.0 for d in alld) for t_ in tg])
    out(f'    what chance gives: for every other figure from 20 to 80 (in steps of 0.1) the same {tried} slips give {cnt_.mean():.1f} within 1.0 on average; at least one for {100 * (cnt_ >= 1).mean():.0f} figures in a hundred, three or more for {100 * (cnt_ >= 3).mean():.0f}')
    J['how'] = dict(tried=tried, hits=hits, want=float(want), pairs=pairs2, chance_mean=float(cnt_.mean()), chance_any=float((cnt_ >= 1).mean()), chance_three=float((cnt_ >= 3).mean()))
    # ---------- (5) ----------
    out(); out(f'(5) The constant put right ({KR:.1f} for {S25[6]:.1f}), everything else as he had it: the lowest point of his surface, in degrees from Neptune')
    p1, q1, H1, L1, sol = parts(KR); Ha, La = HH + (H1 - H0), HL + (L1 - L0); pa = {k: ph[k] + (p1[k] - p0[k]) for k in SYS}; qa = {k: qh[k] + (q1[k] - q0[k]) for k in SYS}
    vh = low(sums(ph, qh), HH, HL); va = low(sums(pa, qa), Ha, La); vp = low(HS, HH, HL); vb = low(HS + (sums(p1, q1) - sums(p0, q0)), Ha, La); vr0 = low(sums(p0, q0), H0, L0, 1.08); vr1 = low(sums(p1, q1), H1, L1)
    out(f'    laid on his printed sum: {vp[0] - TRUE:+.2f} -> {vb[0] - TRUE:+.2f} (a move of {vb[0] - vp[0]:+.2f}); the mass {vb[1]:.3f} for {vp[1]:.3f}; gamma {vb[2]:+.3f} for {vp[2]:+.3f}; beta {vb[3]:+.3f} for {vp[3]:+.3f}')
    out(f'    laid on his own printed leftovers: {vh[0] - TRUE:+.2f} -> {va[0] - TRUE:+.2f} (a move of {va[0] - vh[0]:+.2f})'); out(f'    on the reworking\'s own sum, nothing laid on: {vr0[0] - TRUE:+.2f} -> {vr1[0] - TRUE:+.2f} (a move of {vr1[0] - vr0[0]:+.2f})')
    Sb = HS + (sums(p1, q1) - sums(p0, q0)); mw, gw, bw, _ = his_way(Sb); hwv = place(mw, gw, bw, Ha, La)['v'] - TRUE if mw == mw else float('nan'); out(f'    his own last step, slip and all, on the sum so changed: {hwv:+.2f} (he announced -1.03)')
    out('    the sums of squares at the six pairs (his own leftovers, the mass at 1.03): ' + ' '.join(f'{float((WHIS * (ph[k] + 1.03 * qh[k]) ** 2).sum()):.0f}' for k in SYS) + '; with the constant right: ' + ' '.join(f'{float((WHIS * (pa[k] + 1.03 * qa[k]) ** 2).sum()):.0f}' for k in SYS))
    def true_sum(pp, qq, m_, g_, b_):
        """The sum of the squares of the leftovers themselves (each a second-degree function of gamma and beta through its six values), not the second-degree surface through the six sums."""
        tot = 0.0
        for i in range(33):
            pi = quad6({k: float(pp[k][i]) for k in SYS}); qi = quad6({k: float(qq[k][i]) for k in SYS}); r = (pi + m_ * qi) @ np.array([1, g_, b_, g_ * g_, b_ * b_, g_ * b_]); tot += WHIS[i] * r * r
        return float(tot)
    surf = lambda S_, m_, g_, b_: float((S_[0] + m_ * S_[1] + m_ * m_ * S_[2]) @ np.array([1, g_, b_, g_ * g_, b_ * b_, g_ * b_]))
    Sa_ = sums(pa, qa); out(f'    his surface is a stand-in: at its lowest point with the constant right (on his own leftovers: mass {va[1]:.3f}, gamma {va[2]:+.3f}, beta {va[3]:+.3f}) it reads {surf(Sa_, va[1], va[2], va[3]):.0f}, where the squares of his own leftovers themselves, summed there, come to {true_sum(pa, qa, va[1], va[2], va[3]):.0f}; with the constant as he had it, at its lowest point: {surf(sums(ph, qh), vh[1], vh[2], vh[3]):.0f} and {true_sum(ph, qh, vh[1], vh[2], vh[3]):.0f}')
    J['standin'] = dict(right=[surf(Sa_, va[1], va[2], va[3]), true_sum(pa, qa, va[1], va[2], va[3])], printed=[surf(sums(ph, qh), vh[1], vh[2], vh[3]), true_sum(ph, qh, vh[1], vh[2], vh[3])])
    ANN = (1.072714, 1.02925, -0.65030)
    out(f'    the squares of his own leftovers themselves, summed (not the surface): at the solution he announced {true_sum(ph, qh, *ANN):.0f} with the constant as he had it and {true_sum(pa, qa, *ANN):.0f} with it right; at the lowest point of the surface with the constant right {true_sum(pa, qa, va[1], va[2], va[3]):.0f}; at his fifth pair (gamma +1, beta -1) at its best mass {min(true_sum(pa, qa, m_, 1.0, -1.0) for m_ in np.arange(0.8, 1.4, 0.002)):.0f}')
    def least_true(pp, qq, Hx, Lx, gmax):
        best = None
        for g_ in np.arange(-1.0, gmax + 1e-9, 0.01):
            for b_ in np.arange(-1.0, 1.0 + 1e-9, 0.01):
                f6 = np.array([1, g_, b_, g_ * g_, b_ * b_, g_ * b_]); pv = np.array([quad6({k: float(pp[k][i]) for k in SYS}) @ f6 for i in range(33)]) if False else None
        return best
    # (a grid over gamma and beta, the mass at its best for each; the leftover formulas as six-point surfaces)
    PQ = lambda pp, qq: (np.array([quad6({k: float(pp[k][i]) for k in SYS}) for i in range(33)]), np.array([quad6({k: float(qq[k][i]) for k in SYS}) for i in range(33)]))
    def least_true(pp, qq, Hx, Lx, gmax):
        Pc, Qc = PQ(pp, qq); best = None
        for g_ in np.arange(-1.0, gmax + 1e-9, 0.01):
            for b_ in np.arange(-1.0, 1.0 + 1e-9, 0.01):
                f6 = np.array([1, g_, b_, g_ * g_, b_ * b_, g_ * b_]); pv = Pc @ f6; qv = Qc @ f6; m_ = -float((WHIS * pv * qv).sum() / (WHIS * qv * qv).sum()); t_ = float((WHIS * (pv + m_ * qv) ** 2).sum())
                if best is None or t_ < best[0]: best = (t_, m_, float(g_), float(b_))
        return best[0], place(best[1], best[2], best[3], Hx, Lx)['v'] - TRUE, best[1], best[2], best[3]
    J['true'] = dict(announced=[true_sum(ph, qh, *ANN), true_sum(pa, qa, *ANN)], at_new=true_sum(pa, qa, va[1], va[2], va[3]), least={})
    for gmax in (1.0, 1.2, 1.5):
        a_ = least_true(ph, qh, HH, HL, gmax); b_ = least_true(pa, qa, Ha, La, gmax)
        out(f'    where those squares are least, the two auxiliary numbers held between -1 and +1 (gamma up to {gmax}): with the constant as he had it {a_[1]:+.2f} from Neptune (sum {a_[0]:.0f}; mass {a_[2]:.2f}, gamma {a_[3]:+.2f}, beta {a_[4]:+.2f}); with it right {b_[1]:+.2f} (sum {b_[0]:.0f}; mass {b_[2]:.2f}, gamma {b_[3]:+.2f}, beta {b_[4]:+.2f})'); J['true']['least'][str(gmax)] = dict(printed=[a_[1], a_[0], a_[3], a_[4]], right=[b_[1], b_[0], b_[3], b_[4]])
    N2_ = np.array(PRINTED[2], float)[:, :6]; cosn = lambda u, v: float(u @ v / np.sqrt((u @ u) * (v @ v))); cs = {k: cosn(np.array(PRINTED[k], float)[3, :6], np.array(PRINTED[k], float)[4, :6]) for k in SYS}
    out('    why one sum can do so much: the fourth and fifth equations of a set are nearly the same equation in the second pair: the cosine between their rows of six coefficients, pair by pair: ' + ' '.join(f'{k}: {cs[k]:+.3f}' for k in SYS)); J['cos45'] = {str(k): cs[k] for k in SYS}
    chg = {}
    for k in SYS:
        Nk = np.array(PRINTED[k], float); Nk[4, 6] += (KR - S25[6]) if k == 2 else (S25[6] - KR); pk, qk, _, _ = residuals(n, X, K, P[k], Nk); chg[k] = (rms(pk - p0[k]), float((WHIS * (pk + 1.03 * qk) ** 2).sum()), float((WHIS * (p0[k] + 1.03 * q0[k]) ** 2).sum()))
    out(f'    a total {abs(S25[6] - KR):.1f} out in the fifth equation of any of his six sets: put into each in turn (taken out of the second), what is left at the 33 dates changes by (root mean square, seconds; then that pair\'s sum of squares at a mass of 1.03, by the reworking, before and after): ' + '; '.join(f'pair {k}: {chg[k][0]:.1f} ({chg[k][2]:.0f} to {chg[k][1]:.0f})' for k in SYS)); J['each_pair'] = {str(k): [chg[k][0], chg[k][2], chg[k][1]] for k in SYS}
    dold = p1[2][:7] - p0[2][:7]; out('    what is left at the seven old sightings at the second pair (the part free of the mass) changes, with the constant right, by: ' + ' '.join(f'{z:+.1f}' for z in dold) + f'; his own formulas give there, as printed: ' + ' '.join(f'{z:+.1f}' for z in ph[2][:7])); J['old_at_2'] = dict(change=[float(z) for z in dold], printed=[float(z) for z in ph[2][:7]])
    for dK5 in (-2.0, 2.0):
        p2, q2, H2, L2, _ = parts(KR + dK5); v2 = low(HS + (sums(p2, q2) - sums(p0, q0)), HH + (H2 - H0), HL + (L2 - L0)); out(f'    and if the right constant were {KR + dK5:.1f}: {v2[0] - TRUE:+.2f}')
    J['effect'] = dict(printed_sum=[float(vp[0] - TRUE), float(vb[0] - TRUE)], own_leftovers=[float(vh[0] - TRUE), float(va[0] - TRUE)], reworking=[float(vr0[0] - TRUE), float(vr1[0] - TRUE)], his_way=float(hwv), mass=float(vb[1]), gamma=float(vb[2]), beta=float(vb[3]))
    # ---------- (6) ----------
    out(); out('(6) The four slips together, with his multipliers as recovered (the old sightings\' multipliers in the first four equations as found in (1), in the fifth and sixth as found in (2)); each change laid on his printed sum; degrees from Neptune. In brackets: the same with those of the fifth and sixth equations taken as their products instead (the scaled rule)')
    new4, new7 = J5['new4'], J5['new7']; d4, d7 = new4 - P[3][3, 0], new7 - P[3][6, 0]; dK = np.zeros(33); dK[6] = -12.6 - 11.9; P2 = {k: P[k].copy() for k in SYS}; P2[3][3, 0] = new4; P2[3][6, 0] = new7
    def mults_of(i, variant):
        Mx = {}
        for k in SYS:
            m6 = [M[e][i] for e in range(4)]
            for e in (4, 5):
                if variant == 'found': m6.append(PS[(k, e)][1][i] if (k, e) == (2, 4) else PS[(k, e)][0][i])
                else:
                    raw = P[k][:, 1 if e == 4 else 2] * n * EX ** 2; m6.append(float(convention(raw, J['pairs'][f'{k}-{e + 1}']['top'])[1][i]))
            Mx[k] = np.array(m6)
        return Mx
    J['four'] = {}; rows = []
    for k5 in (False, True):
        for tab in (False, True):
            for y71 in (False, True):
                res = []
                for variant in ('found', 'products'):
                    M4x, M7x = mults_of(3, variant), mults_of(6, variant)
                    args = dict(K5=KR if k5 else None, P_=P2 if tab else P, KK=K + dK if y71 else K, dconst={k: M7x[k] * dK[6] for k in SYS} if y71 else None, dm_={3: M4x[3] * d4 + M7x[3] * d7} if tab else None)
                    p2, q2, H2, L2, _ = parts(**args); Sx = HS + (sums(p2, q2) - sums(p0, q0)); Hx, Lx = HH + (H2 - H0), HL + (L2 - L0); v = low(Sx, Hx, Lx)[0] - TRUE; mw, gw, bw, _ = his_way(Sx); hv = place(mw, gw, bw, Hx, Lx)['v'] - TRUE if mw == mw else float('nan'); vo = low(sums({k: ph[k] + (p2[k] - p0[k]) for k in SYS}, {k: qh[k] + (q2[k] - q0[k]) for k in SYS}), Hx, Lx)[0] - TRUE; res.append((float(v), float(hv), float(vo)))
                lab = ', '.join(x for x, on in (('the constant of the fifth equation', k5), ('the entry of 1756', tab), ('the number for 1771', y71)) if on) or 'none of the three'
                out(f'    put right: {lab:75s} | the last step done rightly {res[0][0]:+.2f} ({res[1][0]:+.2f}) | his own last step, slip and all {res[0][1]:+.2f} ({res[1][1]:+.2f}) | the last step done rightly, laid on his own leftovers {res[0][2]:+.2f} ({res[1][2]:+.2f})'); J['four'][lab] = dict(rightly=res[0][0], his_way=res[0][1], rightly_products=res[1][0], his_way_products=res[1][1], own=res[0][2], own_products=res[1][2])
    M4x, M7x = mults_of(3, 'found'), mults_of(6, 'found'); p2, q2, H2, L2, _ = parts(K5=KR, P_=P2, KK=K + dK, dconst={k: M7x[k] * dK[6] for k in SYS}, dm_={3: M4x[3] * d4 + M7x[3] * d7}); pz = {k: ph[k] + (p2[k] - p0[k]) for k in SYS}; qz = {k: qh[k] + (q2[k] - q0[k]) for k in SYS}; Hz, Lz = HH + (H2 - H0), HL + (L2 - L0); vz = low(sums(pz, qz), Hz, Lz)
    out(f'    with all four put right (on his own leftovers): the surface reads {surf(sums(pz, qz), vz[1], vz[2], vz[3]):.0f} at its lowest point, where the squares of his leftovers themselves come to {true_sum(pz, qz, vz[1], vz[2], vz[3]):.0f}; at the solution he announced they come to {true_sum(pz, qz, *ANN):.0f}'); J['standin_all'] = [surf(sums(pz, qz), vz[1], vz[2], vz[3]), true_sum(pz, qz, vz[1], vz[2], vz[3]), true_sum(pz, qz, *ANN)]
    out('    his multipliers for the date of 1756 in the six equations of the third pair: ' + f(mults_of(3, 'found')[3]) + ' (products: ' + f(mults_of(3, 'products')[3]) + '); for 1771, pair by pair: ' + '; '.join(f(mults_of(6, 'found')[k]) for k in SYS))
    J['m4_pair3'] = [float(z) for z in mults_of(3, 'found')[3]]; J['m7'] = {str(k): [float(z) for z in mults_of(6, 'found')[k]] for k in SYS}; J['neptune'] = TRUE
    json.dump(J, open(H('~/lvmethod/out/numbers8.json'), 'w'), indent=1); open(H('~/lvmethod/out/chain8.out'), 'w').write('\n'.join(lines) + '\n')
