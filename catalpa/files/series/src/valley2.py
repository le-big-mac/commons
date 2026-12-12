# valley2.py (AFTERWARDS, with Uranus's two tied terms in: see fit2.py): the misfit along the planet's place, one degree
# apart from 24 behind Neptune to 24 ahead: by his formulas and by exact gravity at the same distance, each with the
# eccentricity up to 0.20 and up to 0.40, on his own figures and on figures with no errors.  -> out/valley2.tsv, valley2.out
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('HYP', '1')
import fit2, valley
from fit2 import *
TG = list(range(-24, 25)); WK = None
def ser(args):
    kind, tg, ecap = args; b = WK.fit(WK.y9 if kind == 'his' else WK.y0, target=float(tg), ecap=ecap); return (kind, tg, ecap), ((b[0], WK.place(b[1])[1], WK.place(b[1])[2]) if b else (np.nan, np.nan, np.nan))
if __name__ == '__main__':
    rows = []; lines = []; COLS = ('formulas20_his', 'formulas40_his', 'formulas20_made', 'formulas40_made', 'exact20_his', 'exact40_his', 'exact20_made', 'exact40_made')
    for hyp in (1, 2):
        WK = W2(list(EARLY_V), 7.0, hyp); S = WK.S; valley.WK = WK
        S.load(grid([WK.ap], [0, 0.025, 0.05, 0.075, 0.10, 0.125, 0.15, 0.175, 0.20, 0.25, 0.30, 0.35, 0.40], 24, 360)); prepare(S); valley.SV = {'his': S.proj(S.w * WK.y8), 'made': S.yt}
        with Pool(15) as pool:
            R = dict(pool.map(ser, [(k, tg, ec) for k in ('his', 'made') for tg in TG for ec in (4.0, 8.0)], chunksize=2)); X = dict(pool.map(valley.exa, [(k, tg, em) for k in ('his', 'made') for tg in TG for em in (0.20, 0.40)], chunksize=2))
        for tg in TG: rows.append((hyp, tg, R['his', tg, 4.0][0], R['his', tg, 8.0][0], R['made', tg, 4.0][0], R['made', tg, 8.0][0], X['his', tg, 0.20], X['his', tg, 0.40], X['made', tg, 0.20], X['made', tg, 0.40], R['his', tg, 4.0][1], R['his', tg, 4.0][2], R['his', tg, 8.0][1]))
        for k, name in enumerate(COLS):
            c = np.array([r[2 + k] for r in rows if r[0] == hyp]); i = int(np.nanargmin(c)); w1 = [TG[j] for j in range(len(TG)) if c[j] <= c[i] + 1.0]; w4 = [TG[j] for j in range(len(TG)) if c[j] <= c[i] + 4.0]
            run = lambda w: all(b - a == 1 for a, b in zip(w, w[1:]))
            lines.append(f"hypothesis {hyp} (a' = {WK.ap:.2f}): {name}: lowest {c[i]:.2f} at {TG[i]:+d}; within 1 of it from {min(w1):+d} to {max(w1):+d} ({len(w1)} places{'' if run(w1) else ', NOT in one run'}); within 4 from {min(w4):+d} to {max(w4):+d} ({len(w4)}{'' if run(w4) else ', NOT in one run'}); none found at {int(np.isnan(c).sum())} places")
            print(lines[-1], flush=True)
    with open(os.path.expanduser('~/series/out/valley2.tsv'), 'w') as f:
        f.write('hypothesis\tplace\t' + '\t'.join(COLS) + '\tformulas20_his_e\tformulas20_his_mass\tformulas40_his_e\n')
        for r in rows: f.write(f'{r[0]}\t{r[1]}\t' + '\t'.join(f'{x:.2f}' for x in r[2:10]) + f'\t{r[10]:.3f}\t{r[11]:.2f}\t{r[12]:.3f}\n')
    open(os.path.expanduser('~/series/out/valley2.out'), 'w').write('\n'.join(lines) + '\n')
