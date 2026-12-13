# chain5.py (13 December 2026, after the checker's report check-self-41, to make its finding again by my own program).
# (1) His formulas for the planet's pull (his pages 200 to 202, typed below as I read them: three sets, for gamma = -1, 0,
#     +1; arguments in grades, t in years from 1800; the planet's longitude in 1800 is 280 grades + 20 beta) worked at his
#     115 dates, turned to the geocentric longitude with Uranus's and the Earth's places, averaged into his 33 groups, and
#     set beside his printed table (pages 223 to 225) for all six systems.
# (2) The two entries of the middle system that do not agree (conditions 4 and 7), beside his own date-by-date rows of
#     page 209 as I read them.
# (3) Those two entries put right, through the chain of chain3.py: how far the lowest point of his surface moves, alone
#     and with the constant of 1771 mended too; and by his own last step, slip and all. (2b) Whether the wrong entry
#     went on into his printed formulas. (2c) Plain readings of how it may have arisen. (4) A check of (3) on made-up
#     tables with the answer planted.
import numpy as np, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pull import *
from chain3 import *
from chain4 import his_way as _his_way
def his_way(S):
    """His last step, slip and all; where the curve through his three trial values never passes nought there is no answer."""
    try: return _his_way(S)
    except ValueError: return float('nan'), float('nan'), float('nan'), None
GR = np.pi / 200.0
F = {-1: dict(rate=(3.128, 1.633, 1.495, 4.623), m=(16.9, 25.0, 2.5, 1.7, 14.2, 43.8, 0.0210), e=(40, 101, 1706, 0.270), r=(2.6, 3.0, 112)),
      0: dict(rate=(3.027, 1.734, 1.293, 4.320), m=(20.2, 35.0, 3.4, 2.1, 20.5, 18.6, 0.0257), e=(46, 148, 696, 0.334), r=(4.3, 1.9, 76)),
      1: dict(rate=(2.924, 1.837, 1.087, 4.011), m=(24.2, 50.5, 4.5, 2.5, 31.1, 14.9, 0.0304), e=(52, 230, 539, 0.408), r=(6.1, 1.4, 59))}
T2 = {1: (-0.00526, 0.00751), 2: (-0.01056, 0.00018), 3: (-0.00606, 0.00865), 4: (0.00344, 0.00999), 5: (-0.01214, 0.00020), 6: (-0.00696, 0.00993)}          # his page 202: the terms in t squared for m'h' and m'l'
def formula(k, t, lU, zeta):
    g, b = GB[k]; f = F[g]; s = 20.0 * b; nu, n1, n2, n3 = f['rate']          # nu: the planet's yearly motion less Uranus's, sign turned; n1 the planet's; n2, n3 as printed
    p = [(87.22 + s - nu * t) * GR, (374.44 + 2 * s - 2 * nu * t) * GR, (61.66 + 3 * s - 3 * nu * t) * GR, (93.88 + s + n1 * t) * GR, (381.10 + 2 * s - n2 * t) * GR, (68.32 + 3 * s - n3 * t) * GR]
    q = [(280.00 + s + n1 * t) * GR, (367.22 + 2 * s - n2 * t) * GR, (54.44 + 3 * s - n3 * t) * GR]; m = f['m']; e = f['e']; r = f['r']
    dv_m = sum(m[i] * np.sin(p[i]) for i in range(6)) - m[6] * t * np.cos(zeta)
    dv_h = e[0] * np.cos(q[0]) - e[1] * np.cos(q[1]) - e[2] * np.cos(q[2]) + e[3] * t * np.sin(lU) + T2[k][0] * t * t; dv_l = -e[0] * np.sin(q[0]) + e[1] * np.sin(q[1]) + e[2] * np.sin(q[2]) + e[3] * t * np.cos(lU) + T2[k][1] * t * t
    return (dv_m, dv_h, dv_l), (100 * (-r[0] * np.cos(p[1]) - r[1] * np.cos(p[5])), 100 * r[2] * np.sin(q[2]), 100 * r[2] * np.cos(q[2]))
def fmt(x, then=None):
    if x != x: return 'no answer'
    return f'{x:+.2f}' + (f' (then {then:+.2f})' if then is not None else '')
def mults(n, X, P, power, grid, idx):
    w = n * EX ** power; out = {}
    for k in SYS:
        U = np.column_stack([X, P[k][:, 1], P[k][:, 2]]); raw = U * w[:, None]; s = raw[idx] * 10.0 / np.abs(raw).max(0); out[k] = np.round(s, 1) if grid else s
    return out
if __name__ == '__main__':
    set_truth_real(); S = his_watch('main'); prepare(S); n, X, K, P = load(); G, nobs, yrs = groups(n); lines = []; J = {}
    def out(s=''): print(s, flush=True); lines.append(s)
    mean = lambda v: np.array([float((v[g] * nobs[g]).sum() / nobs[g].sum()) for g in G]); rms = lambda v: float(np.sqrt((v ** 2).mean()))
    gm, St = mach.truth_states(yrs); U = St[:, 3, :3] - St[:, 0, :3]; r = np.hypot(U[:, 0], U[:, 1]); v = np.arctan2(U[:, 1], U[:, 0]); E = machg.earth_of(jd(yrs)); x = U[:, 0] - E[:, 0]; y = U[:, 1] - E[:, 1]; D2 = x * x + y * y
    fv = r * (x * np.cos(v) + y * np.sin(v)) / D2; fr = (x * np.sin(v) - y * np.cos(v)) / D2; t = yrs - 1800.0; lU = (192.78 + (400.0 / 84.0139) * t) * GR; zeta = lU - 186.12 * GR          # Uranus's mean longitude and perihelion from his own arguments (280 - 87.22 and 280 - 93.88 grades)
    out('(1) His formulas of pages 200 to 202 worked at his dates and averaged into his 33 groups, beside his printed table: for each system, printed less the formula, root mean square and largest, for cm, ch and cl; and the entries of cm that differ by more than half a second')
    FM = {}
    for k in SYS:
        (dm, dh, dl), (rm, rh, rl) = formula(k, t, lU, zeta); FM[k] = (fv * dm + fr * rm, fv * dh + fr * rh, fv * dl + fr * rl); d = [P[k][:, c] - mean(FM[k][c]) for c in range(3)]; odd = [(i + 1, d[0][i]) for i in range(33) if abs(d[0][i]) > 0.5]
        out(f'  system {k} (gamma {GB[k][0]:+d}, beta {GB[k][1]:+d}): cm {rms(d[0]):.2f} (largest {np.abs(d[0]).max():.1f}); ch {rms(d[1]):.1f} ({np.abs(d[1]).max():.1f}); cl {rms(d[2]):.1f} ({np.abs(d[2]).max():.1f})' + (('; cm beyond half a second: ' + ', '.join(f'condition {i}: {x:+.1f}' for i, x in odd)) if odd else ''))
    d3 = P[3][:, 0] - mean(FM[3][0]); clean = np.delete(d3, [3, 6]); J['cm3'] = dict(cond4=float(d3[3]), cond7=float(d3[6]), others_rms=rms(clean), others_max=float(np.abs(clean).max()))
    out(f'  the middle system without its conditions 4 and 7: cm {rms(clean):.2f} (largest {np.abs(clean).max():.1f})')
    out(); out('(2) The middle system, the old sightings: his own rows of page 209 (heliocentric longitude, hundredth of the radius, geocentric longitude, for m\') beside the formula and the geometry')
    R = dates78.rows(); YR = np.array([q_['yr'] for q_ in R])
    ROWS = {1690.98: (16.8, 4.8, 18.3), 1712.25: (57.6, -1.0, 59.9), 1715.27: (50.8, -2.4, 53.7), 1715.33: (50.6, -2.4, 51.8), 1750.79: (-44.7, 2.4, -45.4), 1750.92: (-44.4, 2.5, -43.1), 1753.92: (-35.8, 3.8, -34.6), 1756.74: (-25.5, 4.8, -13.9),
            1764.04: (6.9, 6.1, 8.3), 1769.00: (29.6, 5.5, 31.5), 1769.05: (29.8, 5.5, 31.3), 1771.96: (41.8, 4.7, 43.3)}          # the twelve old sightings, the top of his page 209, as I read them from the scan (twice)
    (dm, dh, dl), (rm, rh, rl) = formula(3, t, lU, zeta); J['rows'] = {}; okrows = 0; OLD = [j for j, q_ in enumerate(R) if q_['span'] == 0]; assert len(OLD) == len(ROWS) == 12          # the rows taken in his order; his printed epoch beside my date
    for ep, (ph, prr, pg) in ROWS.items():
        i = OLD[list(ROWS).index(ep)]; assert abs(YR[i] - ep) < 0.1, (ep, YR[i]); own = fv[i] * ph + fr[i] * 100 * prr; okrows += abs(pg - own) < 0.15
        out(f"    {ep:.2f} ({R[i]['year']} {R[i]['month']:2d} {R[i]['day']:2d}): he prints {ph:+6.1f} {prr:+5.1f} {pg:+6.1f}; the formula gives {dm[i]:+6.1f} {rm[i] / 100:+5.1f} {fv[i] * dm[i] + fr[i] * rm[i]:+6.1f}; his own first two turned to the Earth by the geometry: {own:+6.1f} (printed less that: {pg - own:+5.1f})")
        J['rows'][f'{ep:.2f}'] = dict(printed=[ph, prr, pg], own=float(own), formula=float(fv[i] * dm[i] + fr[i] * rm[i]))
    out(f'    of the {len(ROWS)} rows, his third figure follows from his first two within 0.15 in {okrows}'); J['rows_ok'] = int(okrows); J['rows_n'] = len(ROWS)
    ix = lambda ep: OLD[list(ROWS).index(ep)]
    i53 = ix(1753.92); i56 = ix(1756.74); own56 = fv[i56] * (-25.5) + fr[i56] * 480.0; own53 = fv[i53] * (-35.8) + fr[i53] * 380.0
    i71 = ix(1771.96); own71 = fv[i71] * 41.8 + fr[i71] * 470.0
    out(f'    his condition 4 for that system is printed {P[3][3, 0]:+.1f}: the mean of his -34.6 and -13.9 is {(-34.6 - 13.9) / 2:+.2f}; with {own56:+.1f} for the second it would be {(-34.6 + own56) / 2:+.1f}. His condition 7 is printed {P[3][6, 0]:+.1f}; his own two figures give {own71:+.1f}')
    new4 = (-34.6 + own56) / 2; new7 = own71; J.update(new4=float(new4), new7=float(new7), own56=float(own56))
    out(); out('(2b) Did the wrong figure go on into his reckoning? His printed formula for what is left at condition 4 (page 231) has, for the middle system, the part that goes with the mass at +1.8, and at condition 7 +3.5. The replay of that part from his printed six equations:')
    from chain2 import FINAL
    for lab, Pk in (('with the table as printed', P[3]), ('with the two entries put right (his six equations as printed)', None)):
        Pk_ = Pk if Pk is not None else np.column_stack([np.where(np.arange(33) == 3, new4, np.where(np.arange(33) == 6, new7, P[3][:, 0])), P[3][:, 1], P[3][:, 2]])
        _, q_, _, _ = residuals(n, X, K, Pk_, PRINTED[3]); out(f'    {lab}: condition 4 {q_[3]:+.2f} (he prints {FINAL[4][1][0]:+.1f}); condition 7 {q_[6]:+.2f} (he prints {FINAL[7][1][0]:+.1f})'); J.setdefault('went', {})[lab] = [float(q_[3]), float(q_[6])]
    out(); out('(2c) How -13.9 may have arisen at 25 September 1756: plain readings tried, each by the geometry of that date unless said (his own two figures give %+.1f)' % own56)
    tries = []; f56, g56 = fv[i56], fr[i56]
    for d in (-13.5, -15.5, -23.5, -25.5, -35.5, -25.0, -20.5, -12.5): tries.append((f'the heliocentric figure read as {d:+.1f}', f56 * d + g56 * 480.0))
    for d in (-4.8, 48.0, 0.48, 3.8, 6.1): tries.append((f'the radius figure taken as {d:+.2f}', f56 * (-25.5) + g56 * 100 * d))
    tries.append(('the two factors of the neighbouring row (3 December 1753)', fv[i53] * (-25.5) + fr[i53] * 480.0)); i64 = ix(1764.04); tries.append(('the two factors of the row after (15 January 1764)', fv[i64] * (-25.5) + fr[i64] * 480.0))
    tries.append(('the radius factor left out', f56 * (-25.5))); tries.append(('the longitude factor taken as one', -25.5 + g56 * 480.0)); tries.append(('the longitude factor inverted', -25.5 / f56 + g56 * 480.0)); tries.append(('half the right figure', own56 / 2))
    for k in SYS:
        (a_, _, _), (b_, _, _) = formula(k, t, lU, zeta); tries.append((f'the right figure of system {k} at that date', f56 * a_[i56] + g56 * b_[i56]))
    for j_ in range(max(0, i56 - 3), min(len(R), i56 + 4)):
        if j_ != i56: tries.append((f"the right figure of the middle system at {R[j_]['year']} {R[j_]['month']} {R[j_]['day']}", fv[j_] * dm[j_] + fr[j_] * rm[j_]))
    hits = [(lab, v_) for lab, v_ in tries if abs(v_ + 13.9) < 0.15]
    for lab, v_ in tries: out(f'    {lab}: {v_:+.2f}' + ('   <-- within 0.15 of -13.9' if abs(v_ + 13.9) < 0.15 else ''))
    out(f'    {len(tries)} readings tried; within 0.15 of his -13.9: {len(hits)}'); J['how'] = dict(tried=len(tries), hits=[[a, float(b)] for a, b in hits]); J['factors56'] = [float(f56), float(g56 * 100)]
    out(); out('(3) Those two entries put right (the middle system, cm of conditions 4 and 7), through the chain: the lowest point of his surface, and his own last step')
    WHIS = np.where(EX == 1, 1.0, n * EX ** 2 / 10.0); TRUE = float(open(os.path.expanduser('~/lvmethod/out/truth.out')).read().split('from the mean equinox of that day ')[1].split(' ')[0])
    def run(P_, W, dK=None, dconst=None, dm_=None, NE=None):
        """The sums through the six systems with a table P_ and weights W; dconst[k], dm_[k]: changes of the constants and of the m' column of system k's six normal equations; NE: other normal equations than his printed ones."""
        Sx = {j: {} for j in range(3)}; hl = {j: {} for j in range(4)}
        for k in SYS:
            Nk = np.array((NE or PRINTED)[k], float)
            if dconst is not None: Nk[:, 6] += dconst[k]
            if dm_ is not None and k in dm_: Nk[:, 7] += dm_[k]
            p_, q_, a_, b_ = residuals(n, X, K, P_[k], Nk, dK); Sx[0][k] = float((W * p_ * p_).sum()); Sx[1][k] = float(2 * (W * p_ * q_).sum()); Sx[2][k] = float((W * q_ * q_).sum()); hl[0][k], hl[1][k], hl[2][k], hl[3][k] = b_[4], a_[4], b_[5], a_[5]
        return np.array([quad6(Sx[j]) for j in range(3)]), np.array([quad6(hl[0]), quad6(hl[1])]), np.array([quad6(hl[2]), quad6(hl[3])])
    m0, g0, b0 = solve(HIS_S); v0 = place(m0, g0, b0, HIS_H, HIS_L)['v']; mh, gh, bh, _ = his_way(HIS_S); vh0 = place(mh, gh, bh, HIS_H, HIS_L)['v']
    P2 = {k: P[k].copy() for k in SYS}; P2[3][3, 0] = new4; P2[3][6, 0] = new7; d4, d7 = new4 - P[3][3, 0], new7 - P[3][6, 0]; dK = np.zeros(33); dK[6] = -12.6 - 11.9; J['table'] = {}
    out(f'    as he printed everything: the lowest point of his surface {v0 - TRUE:+.2f} from Neptune; his own last step {vh0 - TRUE:+.2f}. The entries change by {d4:+.2f} (condition 4) and {d7:+.2f} (condition 7)')
    out('    weight of condition 7 in the sum | reading of the multipliers | the table put right: the lowest point moves, and stands from Neptune | his own last step moves | the table and the constant of 1771 both put right: the lowest point stands from Neptune | his own last step stands | condition 4 alone put right: the lowest point moves')
    READ = (('a half, to tenths', 1, True), ('a half, not rounded', 1, False), ('a quarter, to tenths', 2, True), ('a quarter, not rounded', 2, False), ('none at all', None, None))
    for wname, w7 in (('a 40th', 0.025), ('nought', 0.0), ('a 20th', 0.05)):
        W = WHIS.copy(); W[6] = w7; S0, H0, L0 = run(P, W)
        for name, power, grid in READ:
            M4 = mults(n, X, P, power, grid, 3) if power else {k: np.zeros(6) for k in SYS}; M7 = mults(n, X, P, power, grid, 6) if power else {k: np.zeros(6) for k in SYS}
            dm_ = {3: M4[3] * d4 + M7[3] * d7}; S1, H1, L1 = run(P2, W, None, None, dm_); Sa, Ha, La = HIS_S + (S1 - S0), HIS_H + (H1 - H0), HIS_L + (L1 - L0); m1, g1, b1 = solve(Sa); v1 = place(m1, g1, b1, Ha, La)['v']; mw, gw, bw, _ = his_way(Sa); vw = place(mw, gw, bw, Ha, La)['v'] if mw == mw else float('nan')
            S2, H2, L2 = run(P2, W, dK, {k: M7[k] * dK[6] for k in SYS}, dm_); Sb, Hb, Lb = HIS_S + (S2 - S0), HIS_H + (H2 - H0), HIS_L + (L2 - L0); m2, g2, b2 = solve(Sb); v2 = place(m2, g2, b2, Hb, Lb)['v']; mw2, gw2, bw2, _ = his_way(Sb); vw2 = place(mw2, gw2, bw2, Hb, Lb)['v'] if mw2 == mw2 else float('nan')
            P4 = {k: P[k].copy() for k in SYS}; P4[3][3, 0] = new4; S4, H4, L4 = run(P4, W, None, None, {3: M4[3] * d4}); m4, g4, b4 = solve(HIS_S + (S4 - S0)); v4 = place(m4, g4, b4, HIS_H + (H4 - H0), HIS_L + (L4 - L0))['v']
            out(f'    {wname:7s} | {name:22s} | {v1 - v0:+.2f}, {v1 - TRUE:+.2f} | {fmt(vw - vh0, vw - TRUE)} | {v2 - TRUE:+.2f} | {fmt(vw2 - TRUE)} | {v4 - v0:+.2f}')
            J['table'][f'{wname} | {name}'] = dict(move=float(v1 - v0), off=float(v1 - TRUE), his_way_move=(float(vw - vh0) if vw == vw else None), his_way_off=(float(vw - TRUE) if vw == vw else None), all_off=float(v2 - TRUE), all_his_way_off=(float(vw2 - TRUE) if vw2 == vw2 else None), mass=float(m1), mass_all=float(m2), only4=float(v4 - v0))
    out(); out('(4) A check of (3) on made-up tables with the answer planted. A world is made in which his six equations follow exactly from one reading of the multipliers, the RIGHT table and the right constant of 1771; then the slip of the table is planted (the two entries as he prints them, carried into the six equations by the same multipliers); then the planted slip is mended as in (3), with the same reading and with each other reading. Where the lowest point stands from that of the right world:')
    def full(power, grid):
        w = n * EX ** power; Mx = {}
        for k in SYS:
            U = np.column_stack([X, P[k][:, 1], P[k][:, 2]]); raw = U * w[:, None]; s_ = raw * 10.0 / np.abs(raw).max(0); Mx[k] = np.round(s_, 1) if grid else s_
        return Mx
    J['planted'] = {}; J['planted71'] = {}
    for name, power, grid in READ[:4]:
        Mx = full(power, grid); ne = lambda P_, KK: {k: Mx[k].T @ np.column_stack([X, P_[k][:, 1], P_[k][:, 2], KK, P_[k][:, 0]]) for k in SYS}
        def low(S_, H_, L_):
            m_, g_, b_ = solve(S_, near=1.0); return place(m_, g_, b_, H_, L_)['v'], m_, g_
        def runK(P_, KK, NE, dm_=None):
            Sx = {j: {} for j in range(3)}; hl = {j: {} for j in range(4)}
            for k in SYS:
                Nk = np.array(NE[k], float)
                if dm_ is not None and k in dm_: Nk[:, 7] += dm_[k]
                p_, q_, a_, b_ = residuals(n, X, KK, P_[k], Nk); Sx[0][k] = float((WHIS * p_ * p_).sum()); Sx[1][k] = float(2 * (WHIS * p_ * q_).sum()); Sx[2][k] = float((WHIS * q_ * q_).sum()); hl[0][k], hl[1][k], hl[2][k], hl[3][k] = b_[4], a_[4], b_[5], a_[5]
            return np.array([quad6(Sx[j]) for j in range(3)]), np.array([quad6(hl[0]), quad6(hl[1])]), np.array([quad6(hl[2]), quad6(hl[3])])
        KR = K + dK; NE_right = ne(P2, KR); NE_slip = ne(P, KR); (vr, mr_, gr_) = low(*runK(P2, KR, NE_right)); vs = low(*runK(P, KR, NE_slip))[0]; row = [f'the right world\'s lowest point {vr - TRUE:+.2f} from Neptune (mass {mr_:.2f}, gamma {gr_:+.2f}); the slip of the table planted {vs - vr:+.2f}']
        for name2, power2, grid2 in READ:
            A4 = mults(n, X, P, power2, grid2, 3) if power2 else {k: np.zeros(6) for k in SYS}; A7 = mults(n, X, P, power2, grid2, 6) if power2 else {k: np.zeros(6) for k in SYS}
            vm = low(*runK(P2, KR, NE_slip, {3: A4[3] * d4 + A7[3] * d7}))[0]; row.append(f'mended by "{name2}" {vm - vr:+.2f}'); J['planted'].setdefault(name, {})[name2] = float(vm - vr)
        v71 = low(*runK(P2, K, ne(P2, K)))[0]; vboth = low(*runK(P, K, ne(P, K)))[0]; row.append(f'the slip of 1771 planted instead {v71 - vr:+.2f}; both planted {vboth - vr:+.2f}')
        J['planted'][name]['slip'] = float(vs - vr); J['planted'][name]['right_off'] = float(vr - TRUE); J['planted71'][name] = dict(slip71=float(v71 - vr), both=float(vboth - vr)); out(f'    world made with "{name}": ' + '; '.join(row))
    J.update(v0_off=float(v0 - TRUE), vh0_off=float(vh0 - TRUE), d4=float(d4), d7=float(d7)); json.dump(J, open(os.path.expanduser('~/lvmethod/out/numbers5.json'), 'w'), indent=1)
    open(H('~/lvmethod/out/chain5.out'), 'w').write('\n'.join(lines) + '\n')
