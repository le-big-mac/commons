#!/usr/bin/env python3
# For the page "Guess tomorrow's magnetic weather": the days of the game. From the usable evening reports of 1991 to 2025 (those for which my
# rule has weights from earlier years), 1,500 are drawn at random (seed 20261211). For each: the day the forecast is for, the forecasters' own
# estimate of the issue day, their number for the next day, my rule's number for it (weights from earlier years only, as in the scored study),
# and what came (GFZ's daily Ap). Also GFZ's daily Ap for every day from 1990 on, for the page's little picture of the days before.
# Writes game-days.tsv, game-ap.tsv and game_data.out. Nothing is fitted here that the study of 2 December did not fit the same way.
import os, sys, numpy as np, datetime as dt
sys.path.insert(0, os.path.expanduser('~/recur/src')); import recur as R
ap = R.load_ap(); D, E, F = R.load_reports(); T = R.table(ap, D, E, F, leads=(1,))[1]; M = R.rule_M(T); ok = np.isfinite(M) & (T['year'] <= 2025); n = int(ok.sum())
ae = lambda v: np.abs(v[ok] - T['truth'][ok]); out = []; p = lambda s: (out.append(s), print(s))
p(f'evening reports with a forecast for the next day, an estimate of their own day, and my rule\'s number from earlier years\' weights, 1991 to 2025: {n}')
p(f'   mean miss (absolute, in Ap) over all of them: the forecasters {ae(T["F"]).mean():.2f}; my rule {ae(M).mean():.2f}; "tomorrow as today" (the forecasters\' estimate of their own day) {ae(T["P"]).mean():.2f}')
tr = T['truth'][ok]; med = float(np.median(tr)); p(f'   what came: middle {med:.0f}, mean {tr.mean():.1f}; a guess of {med:.0f} every day misses by {np.abs(tr - med).mean():.2f}; days of 30 or more: {int((tr >= 30).sum())} ({100 * (tr >= 30).mean():.1f} in 100); the largest {tr.max():.0f}; days above 150: {int((tr > 150).sum())}')
p(f'   by the square of the miss (root of the mean): the forecasters {np.sqrt((ae(T["F"]) ** 2).mean()):.2f}; my rule {np.sqrt((ae(M) ** 2).mean()):.2f}')
st = tr >= 30; p(f'   on the {int(st.sum())} days of 30 or more: the forecasters had said 30 or more for {int((T["F"][ok][st] >= 30).sum())}, my rule for {int((M[ok][st] >= 30).sum())}; the forecasters said 30 or more on {int((T["F"][ok][~st] >= 30).sum())} days when less came')
fs = T['F'][ok] >= 30; ms = M[ok] >= 30; p(f'   said 30 or more: the forecasters on {int(fs.sum())} evenings, right on {int((fs & st).sum())}; my rule on {int(ms.sum())}, right on {int((ms & st).sum())} (its largest number {M[ok].max():.0f})')
p(f'   mean miss on the days of 30 or more: the forecasters {ae(T["F"])[st].mean():.1f}, my rule {ae(M)[st].mean():.1f}; on the other days: {ae(T["F"])[~st].mean():.1f} and {ae(M)[~st].mean():.1f}')
half = (T['P'] + 7) / 2; p(f'   a guess half way between the forecasters\' estimate of today and 7 misses by {ae(half).mean():.2f}')
p(f'   days above 60: {int((tr > 60).sum())}; evenings of 1991 to 2025 in all: {(dt.date(2026, 1, 1) - dt.date(1991, 1, 1)).days}, so {(dt.date(2026, 1, 1) - dt.date(1991, 1, 1)).days - n} have no usable report or no number of the rule; the largest estimate of their own day that the forecasters printed: {T["P"][ok].max():.0f}')
rng = np.random.default_rng(20261211); idx = np.flatnonzero(ok); pick = np.sort(rng.choice(idx, size=1500, replace=False))
with open('game-days.tsv', 'w') as f:
    f.write('day_forecast_for\tforecasters_estimate_of_the_day_before\tforecasters\tmy_rule\twhat_came\n')
    for i in pick: f.write(f'{R.date(T["target"][i]).isoformat()}\t{T["P"][i]:.0f}\t{T["F"][i]:.0f}\t{M[i]:.1f}\t{T["truth"][i]:.0f}\n')
s = np.zeros(len(T['truth']), bool); s[pick] = True
p(f'the 1,500 days of the game (seed 20261211): mean miss of the forecasters {np.abs(T["F"][s] - T["truth"][s]).mean():.2f}; of my rule {np.abs(M[s] - T["truth"][s]).mean():.2f}; of "tomorrow as today" {np.abs(T["P"][s] - T["truth"][s]).mean():.2f}; days of 30 or more {int((T["truth"][s] >= 30).sum())}; from {R.date(T["target"][pick[0]])} to {R.date(T["target"][pick[-1]])}')
# what ten evenings are worth: 20,000 games of ten evenings drawn from the 1,500 (seed 20261212)
g = np.random.default_rng(20261212); tr_ = T['truth'][pick]; eF = np.abs(T['F'][pick] - tr_); eM = np.abs(M[pick] - tr_); eP = np.abs(T['P'][pick] - tr_); e7 = np.abs(7 - tr_)
I = np.array([g.choice(1500, size=10, replace=False) for _ in range(20000)]); gF, gM, gP, g7 = eF[I].mean(1), eM[I].mean(1), eP[I].mean(1), e7[I].mean(1)
pc = lambda v, q: float(np.percentile(v, q))
p(f'20,000 games of ten evenings: the forecasters\' average miss runs from {pc(gF, 5):.1f} to {pc(gF, 95):.1f} (5th to 95th in 100; middle {pc(gF, 50):.1f}); my rule\'s from {pc(gM, 5):.1f} to {pc(gM, 95):.1f} (middle {pc(gM, 50):.1f})')
p(f'   the rule is nearer than the forecasters in {100 * (gM < gF).mean():.0f} games in 100; "tomorrow as today" is nearer than both in {100 * ((gP < gF) & (gP < gM)).mean():.0f} in 100; 7 every evening is nearer than both in {100 * ((g7 < gF) & (g7 < gM)).mean():.0f} in 100; games with a day of 30 or more: {100 * (tr_[I] >= 30).any(1).mean():.0f} in 100')
d0 = R.day('1990-11-01'); d1 = int(T['target'][ok].max()); assert np.isfinite(ap[d0:d1 + 1]).all()
with open('game-ap.tsv', 'w') as f:
    f.write('date\tAp\n')
    for i in range(d0, d1 + 1): f.write(f'{R.date(i).isoformat()}\t{ap[i]:.0f}\n')
p(f'GFZ\'s daily Ap from {R.date(d0)} to {R.date(d1)}: {d1 - d0 + 1} days, none missing')
open('game_data.out', 'w').write('\n'.join(out) + '\n')
