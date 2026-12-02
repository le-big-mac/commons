# Score the forecasters' three-day Ap forecasts against simple rules, 1991 to 2026, and print the sheet's lines as worded.
# usage: python -I score_recur.py            (GFZ=<file> REPORTS=<csv> in the environment score another world)
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recur import *
FIRST, LAST = 1991, 2026
ap = load_ap(); D, E, F = load_reports(); T = table(ap, D, E, F)
print(f'reports usable: {len(D)}, issued {date(D.min())} to {date(D.max())}; truth to {date(len(ap) - 1)}')
RULES = ('C', 'R', 'P', 'M', 'F', 'FC', 'MF'); S = {}; OBS = load_observed()
for k in (1, 2, 3):
    t = T[k]; t['M'] = rule_M(t, FIRST); t['MF'] = rule_M(t, FIRST, withF=True); t['FC'] = rule_M(t, FIRST, withF='only'); t['own'] = np.array([OBS.get(int(d) + k, np.nan) for d in t['D']]); mk = (t['year'] >= FIRST) & (t['year'] <= LAST) & np.isfinite(t['M']); S[k] = {q: v[mk] for q, v in t.items()}
print(f'\nscored: reports issued {FIRST} to {LAST}.  C = middle value of the last 365 days; R = the same day one turn (27 days) before; P = the issue day\'s estimate carried forward;')
print('M = my rule (fitted each year on earlier years only); F = the forecasters, as issued; FC = the forecasters\' number rescaled (a straight line in ln(1+Ap), fitted on earlier years only); MF = my rule given the forecasters\' number as well.')
print('\nlead   n      mean absolute error in Ap:   C      R      P      M      F      FC     MF    | rms error in ln(1+Ap):  C     R     P     M     F     FC    MF   | rank correlation with what happened:  R     P     M     F     FC    MF   | mean Ap: happened  F   M')
for k in (1, 2, 3):
    s = S[k]; tr = s['truth']
    print(f'{k}    {len(tr):5d}                           ' + ' '.join(f'{mae(s[q], tr):6.2f}' for q in RULES) + '   |                      ' + ' '.join(f'{rmsl(s[q], tr):5.3f}' for q in RULES) + '   |                                    ' + ' '.join(f'{spearman(s[q], tr):5.3f}' for q in RULES[1:]) + f'   |   {tr.mean():6.2f} {s["F"].mean():6.2f} {s["M"].mean():6.2f}')
print('\ndifferences of mean absolute error, with two ranges (each 1,000 draws, seed 20261202): over 54-day blocks drawn again, and over whole years of issue drawn again; "inside" = either range holds nought')
R_ = {}
for k in (1, 2, 3):
    s = S[k]; tr = s['truth']
    for a, b in (('F', 'P'), ('F', 'M'), ('FC', 'M'), ('MF', 'M'), ('M', 'P'), ('F', 'R')):
        ea, eb = np.abs(s[a] - tr), np.abs(s[b] - tr); lo, hi = boot_diff(s['D'], ea, eb); ylo, yhi = boot_years(s['year'], ea, eb); d = ea.mean() - eb.mean(); ins = (lo <= 0 <= hi) or (ylo <= 0 <= yhi); R_[(k, a, b)] = (d, lo, hi, ea.mean() / eb.mean(), ylo, yhi, ins)
        print(f'  lead {k}: {a:2s} less {b:2s}: {d:+6.3f} (blocks {lo:+6.3f} to {hi:+6.3f}; years {ylo:+6.3f} to {yhi:+6.3f}); ratio {ea.mean() / eb.mean():5.3f}' + ('   inside' if ins else ''))
print('\nthe same, scored against the forecasters\' own Ap for the day as printed in the next day\'s report (a second yardstick; my rule is still the one fitted to GFZ\'s Ap)')
for k in (1, 2, 3):
    s = S[k]; mk = np.isfinite(s['own']); tr = s['own'][mk]
    print(f'  lead {k}: n {mk.sum()}; mean absolute error  P {mae(s["P"][mk], tr):.2f}  M {mae(s["M"][mk], tr):.2f}  F {mae(s["F"][mk], tr):.2f}  FC {mae(s["FC"][mk], tr):.2f};  F less M {mae(s["F"][mk], tr) - mae(s["M"][mk], tr):+.3f};  mean of their Ap {tr.mean():.2f}, of GFZ\'s on the same days {s["truth"][mk].mean():.2f}')
print('\nmy rule fitted on every report 1988 to 2026 (for the coefficients only; never used to score): ln(1+Ap) = b0 + b1 ln(1+today\'s estimate) + b2 ln(1+Ap one turn before) + b3 ln(1+Ap two turns before) + b4 mean ln(1+Ap) of the last 27 days')
B = {}
for k in (1, 2, 3):
    B[k] = fit(T[k], np.ones(len(T[k]['P']), bool)); print(f'  lead {k}: ' + '  '.join(f'b{i} {v:+.3f}' for i, v in enumerate(B[k])))
years = list(range(1988, LAST + 1)); rec = yearly_recurrence(ap, years)
print('\nby year: rank correlation of the day\'s Ap with the Ap 27 days before (all days of the year); and at lead 2 the mean absolute errors')
print('year  falling  recurrence     n     C      R      P      M      F     F/M')
s = S[2]; rc = {}
for yv in years:
    mk = s['year'] == yv; line = f'{yv}    {"yes" if yv in FALLING else " no"}     {rec[yv]:+.3f}  '
    if mk.sum() >= 100:
        tr = s['truth'][mk]; e = {q: mae(s[q][mk], tr) for q in RULES}; rc[yv] = e; line += f'{mk.sum():5d} ' + ' '.join(f'{e[q]:6.2f}' for q in ('C', 'R', 'P', 'M', 'F')) + f'  {e["F"] / e["M"]:5.3f}'
    print(line)
fall = np.mean([rec[y] for y in years if y in FALLING]); rest = np.mean([rec[y] for y in years if y not in FALLING]); top3 = sorted(years, key=lambda y: -rec[y])[:3]
print(f'\nmean recurrence in the {sum(y in FALLING for y in years)} falling years {fall:+.3f}; in the other {sum(y not in FALLING for y in years)} years {rest:+.3f}; the three highest years: {top3}')
half = lambda a, b: (lambda mk: mae(s['F'][mk], s['truth'][mk]) / mae(s['M'][mk], s['truth'][mk]))((s['year'] >= a) & (s['year'] <= b))
r_early, r_late = half(1991, 2008), half(2009, 2026); nRC = sum(rc[y]['R'] < rc[y]['C'] for y in rc)
print(f'F/M at lead 2: 1991 to 2008 {r_early:.3f}; 2009 to 2026 {r_late:.3f}.   Years in which R beat C at lead 2: {nRC} of {len(rc)}')
# --- added after the checker's design read: counts for the void rule, and guards printed beside the lines (none of them changes a verdict)
n_use = int(((S[2]['year'] >= FIRST) & (S[2]['year'] <= LAST)).sum()); print(f'\nfor the void rule: reports scored at lead 2, issued {FIRST} to {LAST}: {n_use} (10,000 needed); years with 100 or more: {len(rc)} (30 needed)' + ('' if n_use >= 10000 and len(rc) >= 30 else '   EVERY LINE IS VOID'))
print('\nstorms called and missed (a day of Ap 30 or more; "called" = a forecast of 30 or more for that day)')
for k in (1, 2, 3):
    s_ = S[k]; st = s_['truth'] >= 30; print(f'  lead {k}: days of 30 or more {int(st.sum())};  ' + ';  '.join(f'{q}: called {int((st & (s_[q] >= 30)).sum())}, missed {int((st & (s_[q] < 30)).sum())}, called and not come {int((~st & (s_[q] >= 30)).sum())}, mean absolute error on those days {np.abs(s_[q] - s_["truth"])[st].mean():.1f} and on the others {np.abs(s_[q] - s_["truth"])[~st].mean():.2f}' for q in ('F', 'M')))
rec20, rec34 = yearly_recurrence(ap, years, 20), yearly_recurrence(ap, years, 34); fl = np.array([y in FALLING for y in years]); rv = np.array([rec[y] for y in years]); nb = np.array([rec[y] - (rec20[y] + rec34[y]) / 2 for y in years])
print(f'\nguard for the recurrence of a year (a slow change within the year shows at every lag, the Sun\'s turn only near 27 days): mean rank correlation at lags 20, 27, 34 days: falling years {np.mean([rec20[y] for y in years if y in FALLING]):+.3f} {fall:+.3f} {np.mean([rec34[y] for y in years if y in FALLING]):+.3f}; other years {np.mean([rec20[y] for y in years if y not in FALLING]):+.3f} {rest:+.3f} {np.mean([rec34[y] for y in years if y not in FALLING]):+.3f}')
print(f'   lag 27 less the mean of lags 20 and 34: falling {nb[fl].mean():+.3f}, other {nb[~fl].mean():+.3f}, falling less other {nb[fl].mean() - nb[~fl].mean():+.3f}; 2026: {nb[-1]:+.3f}; one year\'s recurrence scatters from year to year by {rv.std():.3f}')
sh = np.array([rv[np.roll(fl, j)].mean() - rv[~np.roll(fl, j)].mean() for j in range(1, len(years))]); print(f'   falling less other with the list of falling years moved on by 1 to {len(years) - 1} years (wrapped): as far from nought as the real {fall - rest:+.3f} in {int((np.abs(sh) >= abs(fall - rest)).sum())} of {len(sh)}; they run from {sh.min():+.3f} to {sh.max():+.3f}')
e2 = {q: np.abs(S[2][q] - S[2]['truth']) for q in ('F', 'M', 'FC')}; a8 = boot_halves(S[2]['year'], e2['F'], e2['M'], 2009); a8c = boot_halves(S[2]['year'], e2['FC'], e2['M'], 2009)
fc_half = lambda a, b: (lambda mk: e2['FC'][mk].mean() / e2['M'][mk].mean())((S[2]['year'] >= a) & (S[2]['year'] <= b))
print(f'\nguard for A8: F/M of 2009 to 2026 less that of 1991 to 2008: {r_late - r_early:+.3f}, range over whole years drawn again within each half {a8[0]:+.3f} to {a8[1]:+.3f}' + ('   inside' if a8[0] <= 0 <= a8[1] else '') + f'; the same for FC/M: {fc_half(2009, 2026) - fc_half(1991, 2008):+.3f} ({a8c[0]:+.3f} to {a8c[1]:+.3f})')
s1 = S[1]; a3 = boot_years(s1['year'], np.abs(s1['MF'] - s1['truth']), np.abs(s1['M'] - s1['truth']), ratio=True); print(f'guard for A3: MF/M at lead 1, range over whole years drawn again: {a3[0]:.3f} to {a3[1]:.3f}' + ('   0.98 inside' if a3[0] <= 0.98 <= a3[1] else ''))
c4 = boot_coef(T[1], T[3]); print(f'guard for A4: lead 3 less lead 1, range over whole years drawn again: b2 (last turn) {B[3][2] - B[1][2]:+.3f} ({c4[0][2]:+.3f} to {c4[1][2]:+.3f}); b1 (today) {B[3][1] - B[1][1]:+.3f} ({c4[0][1]:+.3f} to {c4[1][1]:+.3f})' + ('   inside' if c4[0][2] <= 0 <= c4[1][2] or c4[0][1] <= 0 <= c4[1][1] else ''))
s2 = S[2]; a9 = boot_years(s2['year'], s2['F'], s2['truth']); own2 = np.isfinite(s2['own']); print(f'guard for A9: mean F less mean of what happened at lead 2: {s2["F"].mean() - s2["truth"].mean():+.2f} (whole years: {a9[0]:+.2f} to {a9[1]:+.2f})' + ('   inside' if a9[0] <= 0 <= a9[1] else '') + f'; against their own Ap on the {int(own2.sum())} days that have it: mean F {s2["F"][own2].mean():.2f}, their Ap {s2["own"][own2].mean():.2f}, GFZ\'s {s2["truth"][own2].mean():.2f}')
own_ = np.full(len(ap), np.nan)
for d_, v_ in OBS.items():
    if 0 <= d_ < len(ap): own_[d_] = v_
T0 = table(own_, D, E, F); print('\nguard for "only what was known": my rule made from the reports\' own printed numbers alone (M0: their Ap for the earlier days in place of GFZ\'s), and, for the second yardstick, the same rule fitted to their own Ap (Mown)')
for k in (1, 2, 3):
    t0 = T0[k]; tg = dict(t0); tg['truth'] = ap[t0['target']]; M0 = rule_M(tg, FIRST); Mown = rule_M(t0, FIRST); look = dict(zip(S[k]['D'].tolist(), S[k]['M'].tolist())); Mg = np.array([look.get(int(d_), np.nan) for d_ in t0['D']])
    mk = (t0['year'] >= FIRST) & (t0['year'] <= LAST) & np.isfinite(M0) & np.isfinite(Mown) & np.isfinite(Mg) & np.isfinite(tg['truth']); g, o, f_ = tg['truth'][mk], t0['truth'][mk], t0['F'][mk]
    print(f'  lead {k}: n {int(mk.sum())}; against GFZ\'s Ap: M0 {mae(M0[mk], g):.2f}, M {mae(Mg[mk], g):.2f}, F {mae(f_, g):.2f}, F less M0 {mae(f_, g) - mae(M0[mk], g):+.3f};  against their own Ap: Mown {mae(Mown[mk], o):.2f}, M {mae(Mg[mk], o):.2f}, F {mae(f_, o):.2f}, F less Mown {mae(f_, o) - mae(Mown[mk], o):+.3f}')
V = lambda name, ok, text: print(f'{name}: {"HELD" if ok else "FAILED"}  ({text})')
print('\nthe lines, as worded')
V('A1', all(R_[(k, 'F', 'P')][0] < 0 for k in (1, 2, 3)), 'F less P at leads 1, 2, 3: ' + ', '.join(f'{R_[(k, "F", "P")][0]:+.3f}' for k in (1, 2, 3)))
for k, nm in ((1, 'A2a'), (2, 'A2b'), (3, 'A2c')):
    d, lo, hi, ra, ylo, yhi, ins = R_[(k, 'F', 'M')]; V(nm, d < 0, f'lead {k}: F less M {d:+.3f} (blocks {lo:+.3f} to {hi:+.3f}; years {ylo:+.3f} to {yhi:+.3f})' + (', inside its scatter' if ins else ''))
d, lo, hi, ra, ylo, yhi, ins = R_[(2, 'FC', 'M')]; V('A2d', d < 0, f'lead 2: FC less M {d:+.3f} (blocks {lo:+.3f} to {hi:+.3f}; years {ylo:+.3f} to {yhi:+.3f})' + (', inside its scatter' if ins else ''))
V('A3', R_[(1, 'MF', 'M')][3] <= 0.98, f'lead 1: MF/M {R_[(1, "MF", "M")][3]:.3f}; at leads 2 and 3: {R_[(2, "MF", "M")][3]:.3f}, {R_[(3, "MF", "M")][3]:.3f}')
V('A4', B[3][2] - B[1][2] >= 0.03 and B[3][1] < B[1][1], f'b2 (last turn) {B[1][2]:+.3f} at lead 1, {B[3][2]:+.3f} at lead 3 (0.03 or more asked); b1 (today) {B[1][1]:+.3f}, {B[3][1]:+.3f}')
V('A5', nRC <= len(rc) / 3, f'R beat C in {nRC} of {len(rc)} years')
V('A6a', all(y in FALLING for y in top3), f'the three highest years {top3}')
V('A6b', fall - rest >= 0.08, f'falling less other {fall - rest:+.3f}')
V('A7', rec[2026] > 0.30, f'2026: {rec[2026]:+.3f}' + (', within 0.16 of 0.30: undecided' if abs(rec[2026] - 0.30) <= 0.16 else ''))
V('A8', r_late < r_early, f'F/M at lead 2: {r_early:.3f} then {r_late:.3f}' + (', undecided: nought inside the range of the difference' if a8[0] <= 0 <= a8[1] else ''))
V('A9', S[2]['F'].mean() > S[2]['truth'].mean(), f'lead 2: mean F {S[2]["F"].mean():.2f}, mean of what happened {S[2]["truth"].mean():.2f}')
