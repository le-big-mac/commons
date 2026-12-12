# looks.py (AFTERWARDS; on no sheet): the looks the checker made in its scoring (check-self-30), made again here by my
# own programs before any of them is told. All through the locked estimator, main watch unless said.
#   looks.py A   the chi-square along the distance, the eccentricity held to 0.20 and allowed to 0.40
#   looks.py B   held to his printed shape: e and perihelion; the mass; all three
#   looks.py C   leftovers on his own 26 groups and seven early equations: the best exact orbit at his distance; his printed orbit
#   looks.py D   what is odd in Adams's figures, laid back on a faultless watch a part at a time; the same early sightings in the
#                two men's figures; the two men's modern figures over three years
#   looks.py F   tries made from his own figures' oddity in blocks of five years, each block given a sign by chance; and whether
#                his rows stand together over five years more than chance errors do
#   looks.py G   the circle's difference without the row of 1712; the four chi-squares at errors of the size the fits leave;
#                what his printed orbit's 573 is made of
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/leverrier/src')); sys.path.insert(0, os.path.expanduser('~/neptune/src'))
import run_lv, watch
from watch import *
from scipy.optimize import least_squares
from multiprocessing import Pool
S = None
def one(args):
    fam, v, K = args
    r = search(S, v, fam, K); return fam, angdiff(r['pred'], S.true_pred), r['chi2'], r['x']
def many(jobs, procs=16):
    with Pool(procs) as p: return p.map(one, jobs)
def out(s=''): print(s, flush=True)
def main_watch(extra_grid=None):
    global S
    S, y = his_watch('main', figures=True); G = std_grid() if extra_grid is None else extra_grid
    S.load(G); prepare(S); return S.proj(S.w * y)
def groups26(rows):
    """His 26 groups of page 143: the modern observations parted in order by his counts; one row falls across two groups."""
    N = [10, 9, 10, 11, 10, 9, 6, 12, 11, 10, 11, 11, 11, 11, 9, 12, 9, 11, 11, 9, 10, 11, 10, 9, 9, 8]
    mod = [i for i, r in enumerate(rows) if r['span'] > 0]; left = [[i, rows[i]['nobs']] for i in mod]; j = 0; G = []
    for n in N:
        got = []; need = n
        while need > 0:
            take = min(need, left[j][1]); got.append((left[j][0], take)); left[j][1] -= take; need -= take
            if left[j][1] == 0: j += 1
        G.append(got)
    assert j == len(mod); return G
EARLYEQ = [('1690', [1690]), ('1712 and 1715', [1712, 1715]), ('1750', [1750]), ('1753 and 1756', [1753, 1756]), ('1764', [1764]), ('1768 and 1769', [1768, 1769]), ('1771', [1771])]
def on_groups(lo, rows):
    """lo: observed less the whole theory, a row (seconds). Returns his sign (computed less observed): the 26 group means and the 7 early equations."""
    g = np.array([-sum(w * lo[i] for i, w in got) / sum(w for i, w in got) for got in groups26(rows)])
    e = np.array([-sum(rows[i]['nobs'] * lo[i] for i in range(len(rows)) if rows[i]['span'] == 0 and rows[i]['year'] in ys) / sum(rows[i]['nobs'] for i in range(len(rows)) if rows[i]['span'] == 0 and rows[i]['year'] in ys) for _, ys in EARLYEQ])
    return g, e
def printed_pull():
    ep, lam, a_, e_, vp_, mN = run_lv.lv_orbit()
    gm_e, Se = mach.truth_states(np.array([ep, T_PRED])); gm4, st4 = gm_e[:4], Se[0][:4]
    ps = kepler_state(gm4[0] + mN * GMN, np.array([a_]), np.array([e_]), np.array([np.radians(vp_)]), np.array([np.radians(lam)]), jd(ep), jd(ep))[0]
    w_ = run(gm4, st4, jd(ep), S.times, np.concatenate([[mN * GMN], ps]), 'lon', 8.0)[0]; wo = run(gm4, st4, jd(ep), S.times, DUMMY, 'lon', 8.0)[0]
    return S.proj(S.w * ((w_[:, 0] - wo[:, 0] + np.pi) % (2 * np.pi) - np.pi) * AS), mN

def part_A():
    DIST = [28.5, 30.07, 32.0, 34.0, 35.0, 35.32, 36.15, 37.25, 38.0, 40.0, 42.0, 45.0]
    for a in DIST: mach.FAMILIES[f'p{a}'] = (a, a, 0.20); mach.FAMILIES[f'q{a}'] = (a, a, 0.40)
    v = main_watch(grid(DIST, [0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40], 12, 120))
    R = {(r[0], k): r for k, vv in (('fig', v), ('fl', S.yt)) for r in many([(f'{c}{a}', vv, 12) for a in DIST for c in 'pq'])}
    out('(A) the best orbit at each distance (main watch): chi-square, off, e; his figures with e held to 0.20 | allowed to 0.40 || a faultless watch, e to 0.20 | to 0.40')
    for a in DIST:
        p, q, p0, q0 = R[f'p{a}', 'fig'], R[f'q{a}', 'fig'], R[f'p{a}', 'fl'], R[f'q{a}', 'fl']
        out(f'  {a:5.2f}   {p[2]:6.2f} {p[1]:+7.2f} {p[3][1]:.3f} | {q[2]:6.2f} {q[1]:+7.2f} {q[3][1]:.3f} || {p0[2]:6.2f} {p0[1]:+7.2f} | {q0[2]:6.2f} {q0[1]:+7.2f}')
    q = [R[f'q{a}', 'fig'] for a in DIST]
    out(f'  with e allowed to 0.40: chi-square from {min(x[2] for x in q):.2f} to {max(x[2] for x in q):.2f} over 28.5 to 45 au (a spread of {max(x[2] for x in q) - min(x[2] for x in q):.2f}); the lowest at {DIST[int(np.argmin([x[2] for x in q]))]} au; the place from {max(x[1] for x in q):+.1f} to {min(x[1] for x in q):+.1f}')

def held_fit(v, a, e, vp, m, free):
    """free: a set of names among 'e', 'vp', 'lam', 'm' left free; the rest held. Starts at twelve places round the sky."""
    best = None
    for lam0 in np.radians(np.arange(0, 360, 30)):
        x0 = np.array([a, e, vp, lam0, m if 'm' not in free else 1.5]); idx = [i for i, nme in ((1, 'e'), (2, 'vp'), (3, 'lam'), (4, 'm')) if nme in free]
        lb = np.array([a, 0.0, -np.inf, -np.inf, 0.0])[idx]; ub = np.array([a, 0.20, np.inf, np.inf, MMAX])[idx]
        def fun(p):
            x = x0.copy(); x[idx] = p; return v - model(S, *x)[0]
        r = least_squares(fun, np.clip(x0[idx], lb + 1e-9, ub - 1e-9), bounds=(lb, ub), x_scale=np.array([1, 0.05, 0.5, 0.05, 1.0])[idx], xtol=1e-10, ftol=1e-10, gtol=1e-10, max_nfev=300, diff_step=1e-5)
        x = x0.copy(); x[idx] = r.x; c = float(2 * r.cost)
        if best is None or c < best[0]: best = (c, x, model(S, *x)[1])
    return best
def part_B():
    v = main_watch(); ep, lam, a_, e_, vp_, mN = run_lv.lv_orbit(); vp = np.radians(vp_)
    out(f'(B) his distance (36.154), with parts of his printed orbit held (e {e_}, perihelion {vp_ % 360:.2f} deg of J2000, mass {mN:.2f} Neptunes); the trial orbit\'s elements are of 1800.0; main watch')
    for name, e0, m0, free in (('nothing held (the eccentricity up to 0.20)', 0.1, 1.0, {'e', 'vp', 'lam', 'm'}), ('e and perihelion held', e_, 1.0, {'lam', 'm'}), ('the mass held', 0.1, mN, {'e', 'vp', 'lam'}), ('e, perihelion and mass held', e_, mN, {'lam'})):
        best = None
        for vp0 in ([vp] if 'vp' not in free else np.radians([200.0, 290.0, 20.0, 110.0])):
            c, x, pred = held_fit(v, a_, e0, vp0, m0, free)
            if best is None or c < best[0]: best = (c, x, pred)
        c, x, pred = best; lo = (v - model(S, *x)[0]) / S.w; g, e = on_groups(lo, S.rows)
        out(f'  {name:44s} chi-square {c:6.1f}; the planet {angdiff(pred, S.true_pred):+7.2f}; e {x[1]:.3f}, perihelion {np.degrees(x[2]) % 360:5.1f}, mass {x[4]:.2f}; leftovers: his 26 groups rms {np.sqrt((g**2).mean()):.2f}, the twelve early rows rms {np.sqrt((lo[:S.nearly]**2).mean()):.1f} (1690: {-lo[0]:+.1f})')

def part_C():
    v = main_watch(); r = search(S, v, 'lv36', 12); lo = (v - model(S, *r['x'])[0]) / S.w; g, e = on_groups(lo, S.rows)
    H = [l.rstrip('\n').split('\t') for l in open(os.path.expanduser('~/leverrier/data/lv142.tsv')) if not l.startswith('#')][1:]; hg = np.array([float(x[2]) for x in H[:26]]); he = [float(x[2]) for x in H[26:]]
    out('(C) leftovers in his own sign (computed less observed), on his 26 groups of modern observations and his seven early equations')
    out(f'  his own final theory (page 238): groups rms {np.sqrt((hg**2).mean()):.2f}; early (six printed): ' + ' '.join(f'{x:+.1f}' for x in he))
    out(f'  the best exact orbit at his distance: groups rms {np.sqrt((g**2).mean()):.2f} (largest {np.abs(g).max():.1f}); early: ' + ' '.join(f'{x:+.1f}' for x in e))
    m, mN = printed_pull(); lo2 = (v - m) / S.w; g2, e2 = on_groups(lo2, S.rows); k = float(m @ v) / float(m @ m); lo3 = (v - k * m) / S.w; g3, e3 = on_groups(lo3, S.rows)
    out(f'  his printed orbit by exact gravity, its own mass ({mN:.2f}): groups rms {np.sqrt((g2**2).mean()):.2f}; the 26: ' + ' '.join(f'{x:+.1f}' for x in g2) + '; early: ' + ' '.join(f'{x:+.1f}' for x in e2))
    out(f'  his printed orbit, the mass that suits it best ({k * mN:.2f}): groups rms {np.sqrt((g3**2).mean()):.2f}; the twelve early rows rms {np.sqrt((lo3[:S.nearly]**2).mean()):.1f}; early: ' + ' '.join(f'{x:+.1f}' for x in e3))

def part_D():
    global S
    from adams_dates import T0, UNIT, T_EARLY
    from adams_watch import EARLY_V, MODERN_V
    v = main_watch(); odd_lv = (v - S.yt) / S.w; rows = S.rows; yrs_lv = S.yrs.copy(); n_lv = np.array([q['nobs'] for q in rows])          # what is odd in Le Verrier's figures, a row (seconds)
    yrs = np.array([T0 + UNIT * T_EARLY[l][0] for l in EARLY_V] + [T0 + UNIT * k for k in range(-10, 11)]); S = setting_g(yrs, np.r_[np.full(8, 7.0), np.full(21, 1.5)]); assert not S.geo
    S.load(std_grid()); prepare(S); ya = np.array(list(EARLY_V.values()) + list(MODERN_V.values())); va = S.proj(S.w * ya); odd = va - S.yt; odd_a = odd / S.w
    labs = list(EARLY_V) + list(MODERN_V); FAMS = ['truec', 'lv36', 'ad37', 'truee']
    base = {r[0]: r[1] for r in many([(f, S.yt, 12) for f in FAMS])}
    out('(D1) what is odd in Adams\'s figures (his figures less a faultless watch at his dates, the best ellipse out), laid back on a faultless watch a part at a time: the answers less the faultless ones, for the circle, Le Verrier\'s distance, Adams\'s, the true distance shape free')
    def mask(sel): return np.array([1.0 if sel(l, i) else 0.0 for i, l in enumerate(labs)])
    for name, mk in (('the whole (his figures again)', mask(lambda l, i: True)), ('the eight early figures alone', mask(lambda l, i: i < 8)), ('Flamsteed\'s two (1712, 1715) alone', mask(lambda l, i: i < 2)), ('the six of 1750 to 1771 alone', mask(lambda l, i: 2 <= i < 8)), ('the 21 three-year figures alone', mask(lambda l, i: i >= 8))):
        R = {r[0]: r[1] for r in many([(f, S.yt + S.proj(odd * mk), 12) for f in FAMS])}
        out(f'  {name:38s}' + ' '.join(f'{R[f] - base[f]:+7.2f}' for f in FAMS))
    out(f'  the size of what is odd: the eight early figures rms {np.sqrt((odd_a[:8]**2).mean()):.1f} seconds, the 21 three-year figures rms {np.sqrt((odd_a[8:]**2).mean()):.2f}')
    out('(D2) the same early sightings in the two men\'s figures (each less a faultless watch at his dates, the best ellipse out; seconds)')
    for l in EARLY_V:
        lv = [f'{odd_lv[i]:+.1f}' for i, q in enumerate(rows) if q['span'] == 0 and (q['year'] == l or (l == 1769 and q['year'] == 1768))]
        out(f'  {l}: Adams {odd_a[labs.index(l)]:+6.1f}; Le Verrier ' + ', '.join(lv))
    out(f'  root mean square: Adams\'s eight {np.sqrt((odd_a[:8]**2).mean()):.1f}; Le Verrier\'s twelve rows {np.sqrt((odd_lv[:12]**2).mean()):.1f} (his 1690: {odd_lv[0]:+.1f})')
    A3 = odd_a[8:]; L3 = []
    for t in yrs[8:]:
        sel = (np.abs(yrs_lv - t) <= 1.5) & (np.arange(len(yrs_lv)) >= 12); L3.append(np.sum(odd_lv[sel] * n_lv[sel]) / np.sum(n_lv[sel]) if sel.any() else np.nan)
    L3 = np.array(L3); ok = ~np.isnan(L3)
    out(f'(D3) the modern figures over three years: what is odd in Adams\'s 21 three-year figures, rms {np.sqrt((A3**2).mean()):.2f} seconds; what is odd in Le Verrier\'s modern rows, averaged over the three years about each of Adams\'s dates ({int(ok.sum())} of 21 dates have rows), rms {np.sqrt((L3[ok]**2).mean()):.2f}; the likeness of the two series (correlation) {np.corrcoef(A3[ok], L3[ok])[0, 1]:+.2f}')

def blocks_of(rows):
    b = []
    for q in rows:
        if q['span'] == 0: b.append({1690: 0, 1712: 1, 1715: 2, 1750: 3, 1753: 4, 1756: 5, 1764: 6, 1768: 7, 1769: 7, 1771: 8}[q['year']])
        else: b.append(9 + int((q['year'] - 1781) // 5))
    return np.array(b)
ODD = None; BL = None
def btry(args):
    k, fam = args; sg = np.random.default_rng([20261215, k]).choice([-1.0, 1.0], size=BL.max() + 1)
    r = search(S, S.yt + S.proj(ODD * sg[BL]), fam, None); return angdiff(r['pred'], S.true_pred), r['x'][0]
def part_F():
    global ODD, BL
    v = main_watch(); ODD = v - S.yt; BL = blocks_of(S.rows); ne = S.nearly
    def stat(r):          # the mean square of the five-year stretches' sums (each over the root of its number of rows) over the mean square of the rows; modern rows
        m = r[ne:]; b = BL[ne:]; return np.mean([(m[b == k].sum() ** 2) / (b == k).sum() for k in np.unique(b)]) / np.mean(m ** 2)
    st = stat(ODD); zs = np.array([stat(S.proj(noise(k)[S.slots])) for k in range(400)])
    out(f'(F1) do his modern rows stand together over five years? {len(np.unique(BL[ne:]))} stretches (1781-85, 1786-90, ...). What is odd in his figures: {st:.2f}; 400 vectors of independent errors treated alike: middle {np.median(zs):.2f}, the 95th in a hundred {np.percentile(zs, 95):.2f}, the largest {zs.max():.2f}; vectors as large as his: {int((zs >= st).sum())}')
    r = search(S, v, 'lv36', 12); lo = v - model(S, *r['x'])[0]; st2 = stat(lo)
    out(f'     after the best orbit at his distance is taken out as well: {st2:.2f}; vectors as large: {int((zs >= st2).sum())}')
    out(f'(F2) 400 tries made from what is odd in his own figures: {BL.max() + 1} blocks (nine of early sightings, {len(np.unique(BL[ne:]))} five-year stretches of modern rows), each block given a sign by chance (seed 20261215), laid on a faultless watch; main weights')
    with Pool(16) as pool:
        for fam, mark in (('truec', 0.28), ('lv36', -10.94), ('free', -9.55)):
            res = pool.map(btry, [(k, fam) for k in range(400)]); o = np.array([x[0] for x in res]); a = np.array([x[1] for x in res])
            out(f'  {fam:6s} middle {np.median(o):+6.2f}, spread {(np.percentile(o, 84) - np.percentile(o, 16)) / 2:.2f}; tries at {mark:+.2f} (his figures\' answer) or further behind: {int((o <= mark).sum())}' + (f'; distance 33 au or more in {int((a >= 33).sum())}; resting on an end of the range in {int(((a <= 28.55) | (a >= 59.95)).sum())}' if fam == 'free' else ''))

def part_G():
    global S
    v = main_watch(); m, mN = printed_pull(); odd = v - S.yt
    out(f'(G1) what his printed orbit\'s chi-square on his figures is made of: on a faultless watch {float((S.yt - m) @ (S.yt - m)):.1f}; what is odd in his figures by itself {float(odd @ odd):.1f}; the two together (twice their product) {float(2 * odd @ (S.yt - m)):+.1f}; sum {float((v - m) @ (v - m)):.1f}')
    FAMS = ['truec']
    for name, drop in (('the main watch', []), ('without the row of 1712', [1712]), ('without the rows of 1712 and 1715', [1712, 1715])):
        S0, y0 = his_watch('main', figures=True); keep = np.array([q['year'] not in drop for q in S0.rows]); S = setting_g(S0.yrs[keep], S0.sig[keep]); S.load(std_grid()); prepare(S); vv = S.proj(S.w * y0[keep])
        R = many([('truec', vv, 12), ('truec', S.yt, 12)], 2); out(f'(G2) the circle on his figures less the circle on a faultless watch, {name}: {R[0][1] - R[1][1]:+.2f} ({R[0][1]:+.2f} less {R[1][1]:+.2f})')
    S, y = his_watch('main', figures=True, early=5.2, single=3.3); S.load(std_grid()); prepare(S); v = S.proj(S.w * y)
    R = {r[0]: r for r in many([(f, v, 12) for f in ('free', 'lv36', 'truee', 'truec')])}
    out('(G3) with errors of the size the fits leave (an early row 5.2 seconds, a modern row 3.3/sqrt n): chi-square and off: ' + '; '.join(f'{f} {R[f][2]:.1f} {R[f][1]:+.2f}' + (f' ({R[f][3][0]:.2f} au)' if f == 'free' else '') for f in ('free', 'lv36', 'truee', 'truec')))

if __name__ == '__main__':
    set_truth_real()
    {'A': part_A, 'B': part_B, 'C': part_C, 'D': part_D, 'F': part_F, 'G': part_G}[sys.argv[1]]()
