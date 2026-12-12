# valley.py (AFTERWARDS): for the picture and the page. For each of Adams's two hypotheses, the misfit along the planet's
# place (the best solution that puts the planet exactly at each place on 1 January 1847), by his series and by exact
# gravity at the same distance (eccentricity up to 0.20 and up to 0.40), on his own figures and on a faultless watch.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('HYP', '1')
from firm import *
from multiprocessing import Pool
TG = list(range(-24, 25, 2)); WK = None; SV = None
def ser(args):
    kind, tg = args; b = WK.fit(WK.y9 if kind == 'his' else WK.y0, target=tg); return (kind, tg), (b[0] if b else np.nan)
def exa(args):
    kind, tg, emax = args; S = WK.S; vv = SV[kind]; L = S.true_pred + np.radians(tg); best = None
    d = np.abs(angdiff(S.pred, L)); py = S.p @ vv; m = py / S.pp; gain = py * py / S.pp; ok = (d <= 1.5) & (m > 0) & (m < MMAX) & (S.G[:, 1] <= emax + 1e-9); idx = np.where(ok)[0]
    for x0 in [np.concatenate([S.G[i], [m[i]]]) for i in idx[np.argsort(-gain[idx])][:6]]:
        x = np.array(x0, float); x[1] = min(max(x[1], 0.02), emax); x[4] = max(x[4], 1e-4)
        def fun(p):
            yv = x.copy(); yv[1:] = p; mod, pred = model(S, *yv); return np.concatenate([vv - mod, [angdiff(pred, L) / 0.005]])
        r = least_squares(fun, x[1:], bounds=([0.0, -np.inf, -np.inf, 0.0], [emax, np.inf, np.inf, MMAX]), x_scale=[0.05, 0.5, 0.05, 1.0], xtol=1e-10, ftol=1e-10, gtol=1e-10, max_nfev=400, diff_step=1e-5)
        yv = x.copy(); yv[1:] = r.x; mod, pred = model(S, *yv); chi = float((vv - mod) @ (vv - mod))
        if abs(angdiff(pred, L)) < 0.03 and (best is None or chi < best): best = chi
    return (kind, tg, emax), (best if best is not None else np.nan)
if __name__ == '__main__':
    rows = []
    for hyp in (1, 2):
        WK = W(list(EARLY_V), 7.0, hyp); S = WK.S
        S.load(grid([WK.ap], [0, 0.025, 0.05, 0.075, 0.10, 0.125, 0.15, 0.175, 0.20, 0.25, 0.30, 0.35, 0.40], 24, 360)); prepare(S); SV = {'his': S.proj(S.w * WK.y8), 'made': S.yt}
        with Pool(16) as pool:
            R = dict(pool.map(ser, [(k, tg) for k in ('his', 'made') for tg in TG])); X = dict(pool.map(exa, [(k, tg, em) for k in ('his', 'made') for tg in TG for em in (0.20, 0.40)]))
        for tg in TG: rows.append((hyp, tg, R['his', tg], R['made', tg], X['his', tg, 0.20], X['his', tg, 0.40], X['made', tg, 0.20], X['made', tg, 0.40]))
        def low(col): c = np.array([r[col] for r in rows if r[0] == hyp]); k = int(np.nanargmin(c)); return TG[k], c[k], [TG[i] for i in range(len(TG)) if c[i] <= c[k] + 1.0], [TG[i] for i in range(len(TG)) if c[i] <= c[k] + 4.0]
        for name, col in (('his series, his figures', 2), ('his series, a faultless watch', 3), ('exact gravity (e to 0.20), his figures', 4), ('exact gravity (e to 0.40), his figures', 5), ('exact gravity (e to 0.20), a faultless watch', 6)):
            p, c, w1, w4 = low(col); print(f'hypothesis {hyp} (a\' = {WK.ap:.2f}): {name}: lowest {c:.2f} at {p:+d}; within 1 of it from {min(w1):+d} to {max(w1):+d} ({len(w1)} places of {len(TG)}, two degrees apart); within 4 from {min(w4):+d} to {max(w4):+d} ({len(w4)})', flush=True)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'valley.tsv'), 'w') as f:
        f.write('hypothesis\tplace\tseries_his\tseries_made\texact20_his\texact40_his\texact20_made\texact40_made\n')
        for r in rows: f.write(f'{r[0]}\t{r[1]}\t' + '\t'.join(f'{x:.2f}' for x in r[2:]) + '\n')
