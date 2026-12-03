# Looks after the sealed scoring of the weekly outlooks (3 Dec 2026; not sealed).  usage: python -I after_outlook.py
import numpy as np, sys, os, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
src = open(HERE + '/score_outlook.py').read(); cut = src.index('\nmae = lambda a, t: float(np.mean(np.abs(a - t)))')
with contextlib.redirect_stdout(io.StringIO()): exec(src[:cut])           # the sealed program's own arrays (everything up to its first table), computed afresh and silently
from recur import boot_years, load_reports, table, rule_M
mae = lambda a, t: float(np.mean(np.abs(a - t))); YY = np.repeat(yr[:, None], P, 1)
def rat(mk, ka, kb):
    t = S['truth'][mk]; ea, eb = np.abs(S[ka][mk] - t), np.abs(S[kb][mk] - t); lo, hi = boot_years(YY[mk], ea, eb, seed=SEED, ratio=True); return ea.sum() / eb.sum(), lo, hi
print('1. What the outlook adds to the rule, day by day of the outlook (MO/Mo, mean absolute error; range over whole years drawn again)')
for p in range(P):
    mk = np.zeros(shape, bool); mk[:, p] = True; mk &= good; r, lo, hi = rat(mk, 'MO', 'Mo'); print(f'  day {p + 1:2d}: {r:.3f} ({lo:.3f} to {hi:.3f})')
print('\n2. The same by era and by group, with ranges')
G = {'days 1 to 3': (0, 3), 'days 4 to 7': (3, 7), 'days 8 to 14': (7, 14), 'days 15 to 27': (14, 27), 'days 8 to 27': (7, 27)}
for name, (a, b) in G.items():
    cells = []
    for lab, em in (('table begins on a Wednesday (to early 2012)', (F - T0) == 2), ('on a Monday (since)', (F - T0) == 1)):
        mk = np.zeros(shape, bool); mk[:, a:b] = True; mk &= good & em[:, None]; r, lo, hi = rat(mk, 'MO', 'Mo'); cells.append(f'{lab}: {r:.3f} ({lo:.3f} to {hi:.3f})')
    print(f'  {name:14s} ' + ';  '.join(cells))
print('\n3. Days 15 to 27: is the adding carried by a few years or by the stormy days?')
mk = np.zeros(shape, bool); mk[:, 14:27] = True; mk &= good; r0 = rat(mk, 'MO', 'Mo')[0]; yrs = sorted(set(yr[(yr >= FIRSTY) & (yr <= LASTY)].tolist()))
by = {y: (lambda m: np.abs(S['MO'][m] - S['truth'][m]).sum() / np.abs(S['Mo'][m] - S['truth'][m]).sum())(mk & (yr == y)[:, None]) for y in yrs}
print('  by year: ' + ' '.join(f'{y}:{by[y]:.3f}' for y in yrs)); print(f'  years in which the rule given the outlook\'s number had the smaller miss: {sum(v < 1 for v in by.values())} of {len(by)}')
loo = [(lambda m: np.abs(S['MO'][m] - S['truth'][m]).sum() / np.abs(S['Mo'][m] - S['truth'][m]).sum())(mk & (yr != y)[:, None]) for y in yrs]; print(f'  with any one year left out: {min(loo):.3f} to {max(loo):.3f} (all years {r0:.3f})')
for thr in (30, 20):
    m2 = mk & (S['truth'] < thr); r, lo, hi = rat(m2, 'MO', 'Mo'); print(f'  without the days of Ap {thr} or more ({int((mk & (S["truth"] >= thr)).sum())} left out): {r:.3f} ({lo:.3f} to {hi:.3f})')
print('\n4. Stormy days (Ap 30 or more) on days 8 to 27, counted once for each outlook they fell in: what was printed, and what the raw repeat would have said')
mk = np.zeros(shape, bool); mk[:, 7:27] = True; mk &= good; st = S['truth'][mk] >= 30
for lab, k in (('the outlook', 'O'), ('the raw repeat (the same phase of the last turn known)', 'R'), ('my rule aimed at the average', 'M2')):
    c = S[k][mk] >= 30; print(f'  {lab}: 30 or more for {int(c.sum())} days, of which {int((c & st).sum())} reached 30 ({100 * (c & st).sum() / max(c.sum(), 1):.0f} in 100); of the {int(st.sum())} stormy days it had {int((c & st).sum())} ({100 * (c & st).sum() / st.sum():.1f} in 100)')
print(f'  stormy days among all days scored there: {100 * st.mean():.1f} in 100')
print('\n5. Does the printed number follow the year\'s level?  Year by year: the mean of what happened (x) and printed over happened (y); a line y = a + b ln(x) fitted in each period')
def line(xs, ys): X = np.array([np.ones(len(xs)), np.log(xs)]).T; b = np.linalg.lstsq(X, ys, rcond=None)[0]; res = ys - X @ b; return b, float(np.sqrt(np.mean(res ** 2)))
allok = np.isfinite(truth); m8 = np.zeros(shape, bool); m8[:, 7:27] = True; m8 &= allok; m1 = np.zeros(shape, bool); m1[:, 0:3] = True; m1 &= allok
for lab, m in (('the outlook, days 8 to 27', m8), ('the outlook, days 1 to 3', m1)):
    ys_ = [y for y in range(1997, 2026) if (m & (yr == y)[:, None]).sum() >= 100]; x = np.array([truth[m & (yr == y)[:, None]].mean() for y in ys_]); r_ = np.array([O[m & (yr == y)[:, None]].mean() / truth[m & (yr == y)[:, None]].mean() for y in ys_]); ya = np.array(ys_)
    for a, b in ((1997, 2005), (2006, 2025)):
        k = (ya >= a) & (ya <= b); bb, sd = line(x[k], r_[k]); print(f'  {lab}, {a} to {b}: {int(k.sum())} years; level {x[k].min():.1f} to {x[k].max():.1f}; y = {bb[0]:.2f} {bb[1]:+.2f} ln(x), scatter {sd:.2f}; at a level of 8 the line gives {bb[0] + bb[1] * np.log(8):.2f}, at 13: {bb[0] + bb[1] * np.log(13):.2f}')
    bb, sd = line(x, r_); k2 = ya >= 2006; print(f'  {lab}, one line through all {len(ya)} years: y = {bb[0]:.2f} {bb[1]:+.2f} ln(x), scatter {sd:.2f}; the years from 2006 lie above it by {np.mean((r_ - (bb[0] + bb[1] * np.log(x)))[k2]):+.3f} on average, the years before by {np.mean((r_ - (bb[0] + bb[1] * np.log(x)))[~k2]):+.3f}')
    print('    year: level, ratio:  ' + '  '.join(f'{y}: {a_:.1f} {b_:.2f}' for y, a_, b_ in zip(ys_, x, r_)))
ap_ = load_ap(); D_, E_, F_ = load_reports(); T_ = table(ap_, D_, E_, F_)
for k in (1, 2, 3):
    t = T_[k]; ys_ = list(range(1991, 2027)); x = np.array([t['truth'][t['year'] == y].mean() for y in ys_]); r_ = np.array([t['F'][t['year'] == y].mean() / t['truth'][t['year'] == y].mean() for y in ys_]); ya = np.array(ys_)
    for a, b in ((1991, 2005), (2006, 2026)):
        kk = (ya >= a) & (ya <= b); bb, sd = line(x[kk], r_[kk]); print(f'  the evening report, {k} day{"s" if k > 1 else ""} ahead, {a} to {b}: level {x[kk].min():.1f} to {x[kk].max():.1f}; y = {bb[0]:.2f} {bb[1]:+.2f} ln(x), scatter {sd:.2f}; at a level of 8 the line gives {bb[0] + bb[1] * np.log(8):.2f}, at 13: {bb[0] + bb[1] * np.log(13):.2f}')
    bb, sd = line(x, r_); k2 = ya >= 2006; print(f'  the evening report, {k} day{"s" if k > 1 else ""} ahead, one line through all 36 years: y = {bb[0]:.2f} {bb[1]:+.2f} ln(x), scatter {sd:.2f}; the years from 2006 lie above it by {np.mean((r_ - (bb[0] + bb[1] * np.log(x)))[k2]):+.3f} on average, the years before by {np.mean((r_ - (bb[0] + bb[1] * np.log(x)))[~k2]):+.3f}')
print('\n6. Days 8 to 27, the average miss of each (for the page\'s table), and what each adds to the other')
mk = np.zeros(shape, bool); mk[:, 7:27] = True; mk &= good; t = S['truth'][mk]
print('  ' + '; '.join(f'{lab} {mae(S[k][mk], t):.2f}' for lab, k in (('the year\'s middle value', 'C'), ('the mean of the last 27 days', 'A27'), ('the raw repeat', 'R'), ('my rule', 'M'), ('the outlook as printed', 'O'), ('the outlook rescaled', 'OC'), ('my rule fitted on the outlooks', 'Mo'), ('the same given the outlook\'s number', 'MO'))))
r, lo, hi = rat(mk, 'MO', 'OC'); print(f'  what my rule adds to the outlook rescaled (MO/OC): {r:.3f} ({lo:.3f} to {hi:.3f})'); r, lo, hi = rat(mk, 'MO', 'C'); print(f'  the rule given the outlook\'s number against the year\'s middle value (MO/C): {r:.3f} ({lo:.3f} to {hi:.3f})')
print('\n7. Traces of two of the checker\'s measures (check-recur-6)')
def step(xs, ys, years, n=1000, seed=20261203):
    """ln(printed) = a + b ln(happened) + c [year >= 2006], year by year; exp(c) is the step at 2006; ranges over years drawn again"""
    X = np.array([np.ones(len(xs)), np.log(xs), (years >= 2006).astype(float)]).T; y = np.log(ys); b = np.linalg.lstsq(X, y, rcond=None)[0]; rng = np.random.default_rng(seed); bs = []
    for _ in range(n):
        j = rng.integers(0, len(xs), len(xs))
        if X[j][:, 2].min() == X[j][:, 2].max(): continue
        bs.append(np.linalg.lstsq(X[j], y[j], rcond=None)[0])
    bs = np.array(bs); return b, np.percentile(bs, [2.5, 97.5], axis=0)
ys_ = [y for y in range(1997, 2026) if (m8 & (yr == y)[:, None]).sum() >= 100]; ya = np.array(ys_); hp = np.array([truth[m8 & (yr == y)[:, None]].mean() for y in ys_]); pr = np.array([O[m8 & (yr == y)[:, None]].mean() for y in ys_])
b, r = step(hp, pr, ya); print(f'  the outlook, days 8 to 27, {len(ya)} years: slope {b[1]:.2f} ({r[0][1]:.2f} to {r[1][1]:.2f}); step at 2006 times {np.exp(b[2]):.2f} ({np.exp(r[0][2]):.2f} to {np.exp(r[1][2]):.2f}); highest and lowest printed over happened: {max(zip(pr / hp, ys_))[1]} {max(pr / hp):.2f}, {min(zip(pr / hp, ys_))[1]} {min(pr / hp):.2f}')
for k in (1, 2, 3):
    t = T_[k]; ys2 = np.arange(1991, 2027); hp = np.array([t['truth'][t['year'] == y].mean() for y in ys2]); pr = np.array([t['F'][t['year'] == y].mean() for y in ys2]); b, r = step(hp, pr, ys2)
    print(f'  the evening report, {k} day{"s" if k > 1 else ""} ahead, 36 years: slope {b[1]:.2f} ({r[0][1]:.2f} to {r[1][1]:.2f}); step at 2006 times {np.exp(b[2]):.2f} ({np.exp(r[0][2]):.2f} to {np.exp(r[1][2]):.2f})')
mk = np.zeros(shape, bool); mk[:, 7:27] = True; mk &= good; stt = S['truth'] >= 30
base = {y: stt[mk & (yr == y)[:, None]].mean() for y in sorted(set(yr[(yr >= FIRSTY) & (yr <= LASTY)].tolist()))}
for lab, k in (('the outlook', 'O'), ('the raw repeat', 'R')):
    c = mk & (S[k] >= 30); exp_ = sum(base[int(y)] for y in YY[c]); hits = int((c & stt).sum()); cy = {int(y): int((c & (yr == y)[:, None]).sum()) for y in base}
    top = sorted(cy, key=lambda y: -cy[y])[:4]; print(f'  {lab}: said 30 or more {int(c.sum())} times, {hits} came; by the chance of each call\'s own year {exp_:.1f} would have come: {hits / exp_:.1f} times chance; against all years\' chance ({100 * stt[mk].mean():.1f} in 100): {hits / (c.sum() * stt[mk].mean()):.1f} times; calls by year, the four largest: ' + ', '.join(f'{y}: {cy[y]}' for y in top))
c = mk & (S['O'] >= 30); m03 = mk & (yr != 2003)[:, None]; print(f'  stormy days named by the outlook without 2003: {int((c & stt & m03).sum())} of {int((stt & m03).sum())} ({100 * (c & stt & m03).sum() / (stt & m03).sum():.1f} in 100)')
print('\n8. After the reader\'s report: three figures for the page')
mk = np.zeros(shape, bool); mk[:, 7:27] = True; mk &= good; t = S['truth'][mk]
ea, eb = (S['MO2'][mk] - t) ** 2, (S['C2'][mk] - t) ** 2; lo, hi = boot_years(YY[mk], ea, eb, seed=SEED, ratio=True); print(f'  days 8 to 27, by mean square: the rule given the outlook\'s number (both fitted in Ap) over the year\'s mean: {ea.sum() / eb.sum():.3f} ({lo:.3f} to {hi:.3f}); root mean squares {np.sqrt(ea.mean()):.2f} and {np.sqrt(eb.mean()):.2f}')
r, lo, hi = rat(mk, 'M', 'O'); print(f'  days 8 to 27: my rule over the outlook as printed (mean absolute error): {r:.3f} ({lo:.3f} to {hi:.3f})')
for k, (a_, b_, st_) in {1: (1.008, 1.237, 1.11), 2: (0.976, 1.184, 1.07), 3: (0.910, 1.099, 1.02)}.items():
    print(f'  the evening report, {k} day{"s" if k > 1 else ""} ahead: printed over happened {a_} up to 2005 and {b_} from 2006 (after.out, part 13), a rise of {b_ / a_:.2f} times; the step at 2006 is {st_} times: {100 * np.log(st_) / np.log(b_ / a_):.0f} in 100 of the rise, in logarithms')
