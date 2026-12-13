# chain6.py (13 December 2026): how firmly the SIZE of each slip's effect stands. In the made-up worlds of chain5.py
# the same slips move the lowest point much less than on his own printed equations; the effect is a sum of products of
# the change with the leftovers themselves, and the replay's leftovers differ from his printed ones by 0.14 second (root
# mean square; chain2.out). So: the leftovers of all six systems (the part free of the mass and the part that goes with
# it, at each of the 33 conditions) are disturbed at random, the same disturbance before and after the mend, and the
# move of the lowest point of his printed surface is found again each time.
import numpy as np, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chain3 import *
from chain5 import mults
if __name__ == '__main__':
    n, X, K, P = load(); lines = []; J5 = json.load(open(os.path.expanduser('~/lvmethod/out/numbers5.json'))); J = {}
    def out(s=''): print(s, flush=True); lines.append(s)
    WHIS = np.where(EX == 1, 1.0, n * EX ** 2 / 10.0); new4, new7 = J5['new4'], J5['new7']; d4, d7 = new4 - P[3][3, 0], new7 - P[3][6, 0]; dK = np.zeros(33); dK[6] = -12.6 - 11.9
    P2 = {k: P[k].copy() for k in SYS}; P2[3][3, 0] = new4; P2[3][6, 0] = new7
    def parts(P_, KK, dconst=None, dm_=None):
        pq = {}; hl = {j: {} for j in range(4)}
        for k in SYS:
            Nk = np.array(PRINTED[k], float)
            if dconst is not None: Nk[:, 6] += dconst[k]
            if dm_ is not None and k in dm_: Nk[:, 7] += dm_[k]
            p_, q_, a_, b_ = residuals(n, X, KK, P_[k], Nk); pq[k] = (p_, q_); hl[0][k], hl[1][k], hl[2][k], hl[3][k] = b_[4], a_[4], b_[5], a_[5]
        return pq, np.array([quad6(hl[0]), quad6(hl[1])]), np.array([quad6(hl[2]), quad6(hl[3])])
    def sums(pq, dp=None, dq=None):
        f = lambda k, j: pq[k][j] + (0 if dp is None else (dp[k] if j == 0 else dq[k]))
        return np.array([quad6({k: float((WHIS * f(k, 0) ** 2).sum()) for k in SYS}), quad6({k: float(2 * (WHIS * f(k, 0) * f(k, 1)).sum()) for k in SYS}), quad6({k: float((WHIS * f(k, 1) ** 2).sum()) for k in SYS})])
    def low(S_, H_, L_):
        m_, g_, b_ = solve(S_); return place(m_, g_, b_, H_, L_)['v']
    HS, HH, HL = np.array(HIS_S), np.array(HIS_H), np.array(HIS_L); v0 = low(HS, HH, HL); pq0, H0, L0 = parts(P, K); S0 = sums(pq0); rng = np.random.default_rng(20261213)
    out('The move of the lowest point of his printed surface by each mend (degrees; plus is forward), the last step done rightly, condition 7 at a 40th in the sum: as the replay stands, and with the leftovers of the six systems disturbed at random (1,000 draws each; the same disturbance before and after the mend): the middle, the range that holds nine draws in ten, and how many draws in a hundred keep the sign')
    for name, power, grid in (('a half, to tenths', 1, True), ('a half, not rounded', 1, False), ('a quarter, to tenths', 2, True), ('a quarter, not rounded', 2, False), ('none at all', None, None)):
        M4 = mults(n, X, P, power, grid, 3) if power else {k: np.zeros(6) for k in SYS}; M7 = mults(n, X, P, power, grid, 6) if power else {k: np.zeros(6) for k in SYS}; dm_ = {3: M4[3] * d4 + M7[3] * d7}; dc = {k: M7[k] * dK[6] for k in SYS}
        for lab, args in (('the entry of 1756 put right', (P2, K, None, dm_)), ('the number for 1771 put right', (P, K + dK, dc, None)), ('both put right', (P2, K + dK, dc, dm_))):
            pq1, H1, L1 = parts(*args); Ha, La = HH + (H1 - H0), HL + (L1 - L0); as_is = low(HS + (sums(pq1) - S0), Ha, La) - v0; row = [f'as the replay stands {as_is:+.2f}']; J.setdefault(name, {})[lab] = dict(as_is=float(as_is))
            for sd in (0.14, 0.3):
                mv = []
                for _ in range(1000):
                    dp = {k: rng.normal(0, sd, 33) for k in SYS}; dq = {k: rng.normal(0, sd, 33) for k in SYS}
                    try: mv.append(low(HS + (sums(pq1, dp, dq) - sums(pq0, dp, dq)), Ha, La) - v0)
                    except Exception: mv.append(np.nan)
                mv = np.array(mv); ok = mv[np.isfinite(mv)]; lo, mid, hi = np.percentile(ok, [5, 50, 95]); keep = 100.0 * np.mean(np.sign(ok) == np.sign(as_is))
                row.append(f'disturbed by {sd} second: middle {mid:+.2f}, nine in ten between {lo:+.2f} and {hi:+.2f}, the sign kept in {keep:.0f} in a hundred' + (f' ({len(mv) - len(ok)} draws without an answer)' if len(ok) < len(mv) else '')); J[name][lab][str(sd)] = dict(mid=float(mid), lo=float(lo), hi=float(hi), keep=float(keep))
            out(f'    multipliers {name:22s} | {lab:28s} | ' + '; '.join(row))
    json.dump(J, open(os.path.expanduser('~/lvmethod/out/numbers6.json'), 'w'), indent=1); open(os.path.expanduser('~/lvmethod/out/chain6.out'), 'w').write('\n'.join(lines) + '\n')
