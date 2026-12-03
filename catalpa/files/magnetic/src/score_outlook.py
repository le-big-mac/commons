# Score the weekly 27-day outlook's Ap against the index's own past, day by day of the outlook, and print the sheet's lines as worded.
# usage: python -I score_outlook.py        (GFZ=<file> OUTLOOKS=<csv> in the environment score another world)
import numpy as np, sys, os, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outlook import *
from recur import boot_years
FIRSTY, LASTY, SEED = 2000, 2025, 20261203
ap = load_ap(); F, T0, O, acc = load_outlooks(); yr = np.array([date(f).year for f in F])
print('outlooks:', acc, '; first days', date(F.min()), 'to', date(F.max()), '; index to', date(len(ap) - 1))
print('era: table begins on a Wednesday (rule\'s last known day two days before):', int(((F - T0) == 2).sum()), '; on a Monday (one day before):', int(((F - T0) == 1).sum()))
# the rule, for each lead of 1 to 28 days from its last known day, fitted on every day from 1970 whose target day lay before the year began
D0 = day('1970-01-01'); alld = np.arange(D0, len(ap) - 29); FL, FA, FL3, FA3 = {}, {}, {}, {}
for lead in range(1, 29):
    T = alld + lead; Xl, Xa = designs(*inputs(ap, alld, T)); FL[lead] = YearFits(Xl, L(ap[T]), T, 1997, LASTY); FA[lead] = YearFits(Xa, ap[T], T, 1997, LASTY)
    Xl, Xa = designs(*inputs(ap, alld, T, wide=True)); FL3[lead] = YearFits(Xl, L(ap[T]), T, 1997, LASTY); FA3[lead] = YearFits(Xa, ap[T], T, 1997, LASTY)
P = 27; shape = (len(F), P); truth = np.full(shape, np.nan); M = np.full(shape, np.nan); M2 = np.full(shape, np.nan); R = np.full(shape, np.nan); XL = np.full(shape + (5,), np.nan); XA = np.full(shape + (5,), np.nan); M3 = np.full(shape, np.nan); M32 = np.full(shape, np.nan); XL3 = np.full(shape + (5,), np.nan); XA3 = np.full(shape + (5,), np.nan)
for p in range(P):
    T = F + p; ok = T < len(ap); Tc = np.where(ok, T, 0); truth[:, p] = np.where(ok, ap[Tc], np.nan); xin = inputs(ap, T0, Tc); Xl, Xa = designs(*xin); XL[:, p], XA[:, p] = Xl, Xa; R[:, p] = xin[1]
    Xl3, Xa3 = designs(*inputs(ap, T0, Tc, wide=True)); XL3[:, p], XA3[:, p] = Xl3, Xa3
    for lead in set((Tc - T0).tolist()):
        mk = (Tc - T0) == lead; M[mk, p] = np.expm1(FL[lead].predict(Xl[mk], yr[mk])); M2[mk, p] = FA[lead].predict(Xa[mk], yr[mk]); M3[mk, p] = np.expm1(FL3[lead].predict(Xl3[mk], yr[mk])); M32[mk, p] = FA3[lead].predict(Xa3[mk], yr[mk])
M = np.maximum(M, 0); M2 = np.maximum(M2, 0); M3 = np.maximum(M3, 0); M32 = np.maximum(M32, 0)
C = np.array([np.nanmedian(ap[t - 364:t + 1]) for t in T0]); C2 = np.array([np.nanmean(ap[t - 364:t + 1]) for t in T0]); A27 = np.array([np.nanmean(ap[t - 26:t + 1]) for t in T0])
# the outlook's number rescaled, and my rule given the outlook's number as well: for each day of the outlook, fitted on the outlooks whose 27 days had all passed before the year began
OC = np.full(shape, np.nan); MO = np.full(shape, np.nan); OC2 = np.full(shape, np.nan); MO2 = np.full(shape, np.nan); MO3 = np.full(shape, np.nan); MO32 = np.full(shape, np.nan); one = np.ones(len(F)); Tend = F + 26
for p in range(P):
    lo = L(O[:, p]); f = YearFits(np.array([one, lo]).T, L(truth[:, p]), Tend, FIRSTY, LASTY); OC[:, p] = np.expm1(f.predict(np.array([one, lo]).T, yr))
    f = YearFits(np.column_stack([XL[:, p], lo]), L(truth[:, p]), Tend, FIRSTY, LASTY); MO[:, p] = np.expm1(f.predict(np.column_stack([XL[:, p], lo]), yr))
    f = YearFits(np.array([one, O[:, p]]).T, truth[:, p], Tend, FIRSTY, LASTY); OC2[:, p] = f.predict(np.array([one, O[:, p]]).T, yr)
    f = YearFits(np.column_stack([XA[:, p], O[:, p]]), truth[:, p], Tend, FIRSTY, LASTY); MO2[:, p] = f.predict(np.column_stack([XA[:, p], O[:, p]]), yr)
    f = YearFits(np.column_stack([XL3[:, p], lo]), L(truth[:, p]), Tend, FIRSTY, LASTY); MO3[:, p] = np.expm1(f.predict(np.column_stack([XL3[:, p], lo]), yr))
    f = YearFits(np.column_stack([XA3[:, p], O[:, p]]), truth[:, p], Tend, FIRSTY, LASTY); MO32[:, p] = f.predict(np.column_stack([XA3[:, p], O[:, p]]), yr)
OC, MO, OC2, MO2, MO3, MO32 = (np.maximum(v, 0) for v in (OC, MO, OC2, MO2, MO3, MO32))
# added after the checker's design read: the rule fitted as MO is, on the same outlooks and no others (Mo, Mo2, Mo3, Mo32), so that MO/Mo differs from 1 only by the outlook's number
Mo = np.full(shape, np.nan); Mo2 = np.full(shape, np.nan); Mo3 = np.full(shape, np.nan); Mo32 = np.full(shape, np.nan)
for p in range(P):
    Mo[:, p] = np.expm1(YearFits(XL[:, p], L(truth[:, p]), Tend, FIRSTY, LASTY).predict(XL[:, p], yr)); Mo2[:, p] = YearFits(XA[:, p], truth[:, p], Tend, FIRSTY, LASTY).predict(XA[:, p], yr)
    Mo3[:, p] = np.expm1(YearFits(XL3[:, p], L(truth[:, p]), Tend, FIRSTY, LASTY).predict(XL3[:, p], yr)); Mo32[:, p] = YearFits(XA3[:, p], truth[:, p], Tend, FIRSTY, LASTY).predict(XA3[:, p], yr)
Mo, Mo2, Mo3, Mo32 = (np.maximum(v, 0) for v in (Mo, Mo2, Mo3, Mo32))
# and a rule that keeps the one day and has the three-day means as well (Mo4), so that the outlook's number cannot gain by bringing the one day back; MO4 = the same given the outlook's number
Mo4 = np.full(shape, np.nan); MO4 = np.full(shape, np.nan)
for p in range(P):
    X4 = np.column_stack([XL[:, p], XL3[:, p][:, 2], XL3[:, p][:, 3]]); Mo4[:, p] = np.expm1(YearFits(X4, L(truth[:, p]), Tend, FIRSTY, LASTY).predict(X4, yr)); X4o = np.column_stack([X4, L(O[:, p])]); MO4[:, p] = np.expm1(YearFits(X4o, L(truth[:, p]), Tend, FIRSTY, LASTY).predict(X4o, yr))
Mo4, MO4 = np.maximum(Mo4, 0), np.maximum(MO4, 0)
S = {'truth': truth, 'O': O, 'M': M, 'M2': M2, 'R': R, 'OC': OC, 'MO': MO, 'OC2': OC2, 'MO2': MO2, 'M3': M3, 'M32': M32, 'MO3': MO3, 'MO32': MO32, 'Mo': Mo, 'Mo2': Mo2, 'Mo3': Mo3, 'Mo32': Mo32, 'Mo4': Mo4, 'MO4': MO4, 'C': np.repeat(C[:, None], P, 1), 'C2': np.repeat(C2[:, None], P, 1), 'A27': np.repeat(A27[:, None], P, 1)}
good = np.all([np.isfinite(S[k]) for k in S], axis=0) & ((yr >= FIRSTY) & (yr <= LASTY))[:, None]
print(f'\nscored: outlooks whose first day lies in {FIRSTY} to {LASTY}: {int(((yr >= FIRSTY) & (yr <= LASTY)).sum())}; days scored {int(good.sum())}')
print('O = the outlook as printed; C, C2 = the middle value and the mean of the 365 days up to the rule\'s last known day; A27 = the mean of the last 27 days; R = the same phase of the Sun\'s last turn; M = my rule (in logarithms: aims near the middle); M2 = my rule fitted in Ap itself (aims at the average); OC, OC2 = the outlook rescaled; MO, MO2 = my rule given the outlook\'s number as well; M3, M32, MO3, MO32 = the same with the wider rule (three days round the same phase of the last turn in place of one)')
mae = lambda a, t: float(np.mean(np.abs(a - t))); rms = lambda a, t: float(np.sqrt(np.mean((a - t) ** 2)))
print('\nday of the outlook    n   | mean absolute error:   C    A27      R      M      O     OC     MO | root mean square:   C2     M2      O    OC2    MO2 | rank correlation: M     O  | MO/M   MO2/M2 (mean squares)')
def row(name, mk):
    t = S['truth'][mk]; g = lambda k: S[k][mk]
    return (f'{name:16s} {int(mk.sum()):6d} |                     ' + ' '.join(f'{mae(g(k), t):6.2f}' for k in ('C', 'A27', 'R', 'M', 'O', 'OC', 'MO')) + ' |                 ' + ' '.join(f'{rms(g(k), t):6.2f}' for k in ('C2', 'M2', 'O', 'OC2', 'MO2'))
            + f' |               {spearman(g("M"), t):.3f} {spearman(g("O"), t):.3f} | {mae(g("MO"), t) / mae(g("M"), t):.3f}  {np.mean((g("MO2") - t) ** 2) / np.mean((g("M2") - t) ** 2):.3f}')
for p in range(P):
    mk = np.zeros(shape, bool); mk[:, p] = True; print(row(f'day {p + 1}', mk & good))
GROUPS = (('days 1 to 3', 0, 3), ('days 4 to 7', 3, 7), ('days 8 to 14', 7, 14), ('days 15 to 27', 14, 27), ('days 8 to 27', 7, 27)); G = {}
print()
for name, a, b in GROUPS:
    mk = np.zeros(shape, bool); mk[:, a:b] = True; mk &= good; G[name] = mk; print(row(name, mk))
YY = np.repeat(yr[:, None], P, 1)
def ratio(name, ka, kb, sq=False):
    mk = G[name]; t = S['truth'][mk]; ea = (S[ka][mk] - t) ** 2 if sq else np.abs(S[ka][mk] - t); eb = (S[kb][mk] - t) ** 2 if sq else np.abs(S[kb][mk] - t)
    lo, hi = boot_years(YY[mk], ea, eb, seed=SEED, ratio=True); return ea.sum() / eb.sum(), lo, hi
print('\nratios of errors, with the range (2.5 to 97.5 in 100) over whole years drawn again, 1,000 draws, seed', SEED)
RR = {}
for name, a, b in GROUPS:
    for ka, kb, sq, lab in (('MO', 'M', False, 'what the outlook adds to my rule (mean absolute error)'), ('MO2', 'M2', True, 'the same by mean square'), ('MO', 'OC', False, 'what my rule adds to the outlook rescaled'), ('O', 'M', False, 'the outlook as printed over my rule'), ('O', 'M2', True, 'the same by mean square, my rule aimed at the average'), ('OC', 'M', False, 'the outlook rescaled over my rule'), ('O', 'C', False, 'the outlook as printed over the year\'s middle value'), ('O', 'C2', True, 'the outlook as printed over the year\'s mean, by mean square'), ('M', 'C', False, 'my rule over the year\'s middle value'), ('M2', 'C2', True, 'my rule aimed at the average over the year\'s mean, by mean square'), ('M3', 'M', False, 'the wider rule over my rule'), ('M32', 'M2', True, 'the same by mean square'), ('MO3', 'M3', False, 'what the outlook adds to the wider rule'), ('MO32', 'M32', True, 'the same by mean square'), ('MO', 'Mo', False, 'guard: what the outlook adds to my rule fitted on the same outlooks'), ('MO2', 'Mo2', True, 'the same by mean square'), ('MO3', 'Mo3', False, 'guard: what the outlook adds to the wider rule fitted on the same outlooks'), ('MO32', 'Mo32', True, 'the same by mean square'), ('MO4', 'Mo4', False, 'guard: what the outlook adds to a rule that has both the one day and the three-day means, fitted on the same outlooks'), ('Mo4', 'Mo', False, 'that rule over my rule, both fitted on the outlooks'), ('Mo', 'M', False, 'my rule fitted on the outlooks over my rule fitted on every day from 1970'), ('Mo2', 'M2', True, 'the same by mean square')):
        r, lo, hi = ratio(name, ka, kb, sq); RR[(name, ka, kb, sq)] = (r, lo, hi); print(f'  {name:14s} {ka:>3s}/{kb:<3s} {"sq " if sq else "abs"} {r:.3f} ({lo:.3f} to {hi:.3f})   {lab}')
print('\nwhat the outlook printed against what happened, all usable outlooks from 1997 (no fitting in this)')
allok = np.isfinite(truth); CAL = {}
for name, a, b in GROUPS:
    for y0, y1 in ((1997, 2005), (2006, 2025)):
        mk = np.zeros(shape, bool); mk[:, a:b] = True; mk &= allok & ((yr >= y0) & (yr <= y1))[:, None]; hi = sum(O[(yr == y)][:, a:b][np.isfinite(truth[(yr == y)][:, a:b])].mean() > truth[(yr == y)][:, a:b][np.isfinite(truth[(yr == y)][:, a:b])].mean() for y in range(y0, y1 + 1))
        CAL[(name, y0)] = O[mk].mean() / truth[mk].mean(); print(f'  {name:14s} {y0} to {y1}: days {int(mk.sum()):6d}; mean printed {O[mk].mean():6.2f}; what happened {truth[mk].mean():6.2f}; printed over happened {CAL[(name, y0)]:.3f}; printed the higher in {hi} of {y1 - y0 + 1} years')
print('\nstorm days (Ap of 30 or more) and the outlook, outlooks scored')
ST = {}
for name, a, b in GROUPS:
    mk = G[name]; st = S['truth'][mk] >= 30; called = st & (S['O'][mk] >= 30); fa = (~st) & (S['O'][mk] >= 30); ST[name] = (int(st.sum()), int(called.sum()), int(fa.sum()))
    print(f'  {name:14s}: days of 30 or more {int(st.sum()):5d}; for which the outlook had printed 30 or more {int(called.sum()):4d} ({100 * called.sum() / max(st.sum(), 1):.1f} in 100); printed 30 or more and it did not come {int(fa.sum())}; my rule M2 called {int((st & (S["M2"][mk] >= 30)).sum())}')
print(f'\nfor the void rule: outlooks scored {int(((yr >= FIRSTY) & (yr <= LASTY) & good.any(axis=1)).sum())} (1,000 needed); years with 30 or more: {sum(((yr == y) & good.any(axis=1)).sum() >= 30 for y in range(FIRSTY, LASTY + 1))} (20 needed)')
print('\nguard for C1 to C4 and C13: the same ratios with the rule fitted on the same outlooks as MO (MO/Mo, and MO3/Mo3 for the wider rule); a ratio that is under 0.98 against M and not against Mo owes it to the years the fits were made on, not to the outlook\'s number')
for name, a, b in GROUPS[:4]:
    q = [RR[(name, ka, kb, sq)] for ka, kb, sq in (('MO', 'M', False), ('MO', 'Mo', False), ('MO2', 'Mo2', True), ('MO3', 'M3', False), ('MO3', 'Mo3', False), ('Mo', 'M', False))]
    q4 = RR[(name, 'MO4', 'Mo4', False)]; print(f'  {name:14s} MO/M {q[0][0]:.3f}; MO/Mo {q[1][0]:.3f} ({q[1][1]:.3f} to {q[1][2]:.3f}); by mean square MO2/Mo2 {q[2][0]:.3f} ({q[2][1]:.3f} to {q[2][2]:.3f}); MO3/M3 {q[3][0]:.3f}; MO3/Mo3 {q[4][0]:.3f} ({q[4][1]:.3f} to {q[4][2]:.3f}); with both the one day and the three-day means MO4/Mo4 {q4[0]:.3f} ({q4[1]:.3f} to {q4[2]:.3f}); Mo/M {q[5][0]:.3f}')
print('\nguard for the dates: MO/Mo by era (in the first the forecasters had most of the Tuesday before the table\'s first day and the rule has not; in the second they had only the first hours of the Monday)')
for name, a_, b_ in GROUPS[:4]:
    cell = []
    for lab, em in (('table begins on a Wednesday', (F - T0) == 2), ('on a Monday', (F - T0) == 1)):
        m_ = G[name] & em[:, None]; t_ = S['truth'][m_]; cell.append(f'{lab}: n {int(m_.sum())}, MO/Mo {np.abs(S["MO"][m_] - t_).sum() / np.abs(S["Mo"][m_] - t_).sum():.3f}')
    print(f'  {name:14s} ' + '; '.join(cell))
# guard for C10: the ratio year by year beside the year's level (does it follow the level in both periods alike?), and the range of the difference over whole years drawn again within each period
mk8 = np.zeros(shape, bool); mk8[:, 7:27] = True; mk8 &= allok
print('\nguard for C10: days 8 to 27, year by year: mean of what happened, and printed over happened')
print('  ' + '  '.join(f'{y}: {truth[mk8 & (yr == y)[:, None]].mean():.1f} {O[mk8 & (yr == y)[:, None]].mean() / truth[mk8 & (yr == y)[:, None]].mean():.2f}' for y in range(1997, LASTY + 1) if (mk8 & (yr == y)[:, None]).sum() >= 100))
ys_ = np.arange(1997, LASTY + 1); so = np.array([O[mk8 & (yr == y)[:, None]].sum() for y in ys_]); st_ = np.array([truth[mk8 & (yr == y)[:, None]].sum() for y in ys_]); e_, l_ = np.flatnonzero(ys_ <= 2005), np.flatnonzero(ys_ >= 2006); rng_ = np.random.default_rng(SEED); dd_ = []
for _ in range(1000):
    j_, k_ = rng_.choice(e_, len(e_)), rng_.choice(l_, len(l_)); dd_.append(so[k_].sum() / st_[k_].sum() - so[j_].sum() / st_[j_].sum())
C10R = np.percentile(dd_, [2.5, 97.5]); print(f'  the difference of the two periods\' ratios, range over whole years drawn again within each period: {C10R[0]:+.3f} to {C10R[1]:+.3f}')
def V(name, ok, text, und=False): print(f'{name}: {"HELD" if ok else "FAILED"}  ({text}{"; undecided: the threshold lies inside the range" if und else ""})')
print('\nthe lines, as worded')
for nm, grp, thr in (('C1', 'days 1 to 3', 0.98), ('C2', 'days 4 to 7', 0.98), ('C3', 'days 8 to 14', 0.98)):
    r, lo, hi = RR[(grp, 'MO', 'Mo', False)]; r2, lo2, hi2 = RR[(grp, 'MO2', 'Mo2', True)]; V(nm, r <= thr, f'{grp}: MO/Mo {r:.3f} ({lo:.3f} to {hi:.3f}); by mean square, printed and not leaned on, {r2:.3f} ({lo2:.3f} to {hi2:.3f}); against the rule fitted on every day from 1970, MO/M {RR[(grp, "MO", "M", False)][0]:.3f}', lo <= thr <= hi)
r, lo, hi = RR[('days 15 to 27', 'MO', 'Mo', False)]; r2, lo2, hi2 = RR[('days 15 to 27', 'MO2', 'Mo2', True)]; V('C4', r >= 0.995, f'days 15 to 27: MO/Mo {r:.3f} ({lo:.3f} to {hi:.3f}); by mean square, printed and not leaned on, {r2:.3f} ({lo2:.3f} to {hi2:.3f}); MO/M {RR[("days 15 to 27", "MO", "M", False)][0]:.3f}', lo <= 0.995 <= hi)
g = 'days 8 to 27'
r, lo, hi = RR[(g, 'O', 'C', False)]; V('C5', r < 1, f'{g}: O/C {r:.3f} ({lo:.3f} to {hi:.3f})', lo <= 1 <= hi)
r, lo, hi = RR[(g, 'O', 'C2', True)]; V('C6', r < 1, f'{g}: O/C2 by mean square {r:.3f} ({lo:.3f} to {hi:.3f})', lo <= 1 <= hi)
r, lo, hi = RR[(g, 'M', 'C', False)]; r2, lo2, hi2 = RR[(g, 'M2', 'C2', True)]; V('C7', r < 1, f'{g}: M/C {r:.3f} ({lo:.3f} to {hi:.3f}); by mean square M2/C2 {r2:.3f} ({lo2:.3f} to {hi2:.3f})', lo <= 1 <= hi)
r, lo, hi = RR[(g, 'O', 'M', False)]; r2, lo2, hi2 = RR[(g, 'O', 'M2', True)]; V('C8', r > 1, f'{g}: O/M {r:.3f} ({lo:.3f} to {hi:.3f}); by mean square O/M2 {r2:.3f} ({lo2:.3f} to {hi2:.3f})', lo <= 1 <= hi)
r, lo, hi = RR[(g, 'OC', 'M', False)]; V('C9', r < 1, f'{g}: OC/M {r:.3f} ({lo:.3f} to {hi:.3f})', lo <= 1 <= hi)
d = CAL[(g, 2006)] - CAL[(g, 1997)]; V('C10', d >= 0.10, f'{g}: printed over happened {CAL[(g, 1997)]:.3f} over 1997 to 2005, {CAL[(g, 2006)]:.3f} over 2006 to 2025; difference {d:+.3f} ({C10R[0]:+.3f} to {C10R[1]:+.3f})', C10R[0] <= 0.10 <= C10R[1])
n, c, fa = ST[g]; V('C11', 100 * c / max(n, 1) < 5, f'{g}: {c} of {n} days of 30 or more, counted once for each outlook they fell in, had 30 or more printed ({100 * c / max(n, 1):.1f} in 100)')
r, lo, hi = RR[(g, 'M3', 'M', False)]; r2, lo2, hi2 = RR[(g, 'M32', 'M2', True)]; V('C12', r < 1, f'{g}: M3/M {r:.3f} ({lo:.3f} to {hi:.3f}); by mean square {r2:.3f} ({lo2:.3f} to {hi2:.3f})', lo <= 1 <= hi)
r, lo, hi = RR[('days 4 to 7', 'MO4', 'Mo4', False)]; V('C13', r <= 0.98, f'days 4 to 7: MO4/Mo4 {r:.3f} ({lo:.3f} to {hi:.3f}); at days 8 to 14: {RR[("days 8 to 14", "MO4", "Mo4", False)][0]:.3f}; at days 15 to 27: {RR[("days 15 to 27", "MO4", "Mo4", False)][0]:.3f}', lo <= 0.98 <= hi)
