# The scoring of the sheet on Chaucer's "droghte of March".
#   score.py MONTHLY_EWP DAILY_EWP DAILY_SEEP DAILY_OXFORD_CSV [last=2025]
# Years after `last` are left out (the current year is not complete). Prints group figures and each line's verdict.
# A file that could not be fetched is given as '-': its lines are VOID, and C7 and S3 are scored on the series there are.
# Beside HELD or FAILED the program prints 'inside its scatter' when the resampling of the years puts the figure the line
# rests on on both sides of the line's mark (for a rank: on the other side between 5 and 95 times in 100).
# S1 and S2 are scored on the years from 1853 (before that some of Oxford's daily values are several days' rain together);
# the earlier years are printed beside.
import sys, os, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/drouth/src'); import rain as R
arg = lambda k, d=None: next((a[len(k) + 1:] for a in sys.argv[1:] if a.startswith(k + '=')), d)
paths = [a for a in sys.argv[1:] if '=' not in a]; LAST = int(arg('last', '2025')); have = lambda p: p != '-' and os.path.exists(p)
def V(ok, loose=False): return ('HELD' if ok else 'FAILED') + (', inside its scatter' if loose else '')
IN = lambda lo, hi, mark=0.0: lo < mark < hi; RK = lambda p: 0.05 < p < 0.95
sm = None
if have(paths[0]):
  M = {y: v for y, v in R.read_monthly(paths[0]).items() if y <= LAST}; Ym, Tm = R.monthly_table(M); sm = R.summary(Tm)
  tot = np.array([M[y] for y in Ym]); apr_mar, am_lo, am_hi = R.diff_range(tot, 4, 3)
  print(f'THE MONTHLY SERIES, {Ym[0]} to {Ym[-1]} ({len(Ym)} years), our months')
  print('   mean total, mm: ' + ', '.join(f'{R.MON[i][:3]} {tot[:, i].mean():.1f}' for i in range(12)))
  print('   mean rate, mm a day: ' + ', '.join(f'{R.MON[i][:3]} {sm["mean"][i]:.2f}' for i in range(12)))
  print(f'   March: rank {sm["rank"]} of 12 (1 = driest; by resampling the years: the driest {100 * sm["p1"]:.0f} times in 100, among the three driest {100 * sm["p3"]:.0f}); the driest month of its own year in {100 * sm["driest"]:.1f} years in 100 ({100 * sm["dlo"]:.1f} to {100 * sm["dhi"]:.1f}); the driest month by mean rate is {R.MON[int(sm["mean"].argmin())]}')
  print('   each month the driest of its own year, years in 100: ' + ', '.join(f'{R.MON[i][:3]} {100 * sm["driest_all"][i]:.1f}' for i in range(12)))
  print(f'   April\'s total less March\'s, mean {apr_mar:+.1f} mm ({am_lo:+.1f} to {am_hi:+.1f}); March the driest of its year by period: ' + '; '.join(f'{a} to {b}: {100 * (Tm[(Ym >= a) & (Ym <= b)].argmin(1) == 2).mean():.0f} in 100, rank {int((Tm[(Ym >= a) & (Ym <= b)].mean(0) < Tm[(Ym >= a) & (Ym <= b)].mean(0)[2]).sum()) + 1}' for a, b in ((1766, 1850), (1851, 1930), (1931, LAST))))
S = {}
for name, path, reader in (('HadEWP daily', paths[1], R.read_daily_areal), ('HadSEEP daily', paths[2], R.read_daily_areal), ('Oxford daily', paths[3], R.read_daily_station)):
    if not have(path): print(f'\n{name.upper()}: no file'); continue
    D = {d: v for d, v in reader(path).items() if d.year <= LAST + 1}; Yj, Tj = R.month_table(D, R.SHIFT); k = Yj <= LAST; Yj, Tj = Yj[k], Tj[k]; Yg, Tg = R.month_table(D, 0); k = Yg <= LAST; Yg, Tg = Yg[k], Tg[k]
    sj = R.summary(Tj); sg = R.summary(Tg); w = R.window({d: v for d, v in D.items() if d.year <= LAST}); am = R.diff_range(Tj, 4, 3)
    cy = np.intersect1d(Yj, Yg); mm = R.diff_range(np.column_stack([Tj[np.isin(Yj, cy)][:, 2], Tg[np.isin(Yg, cy)][:, 2]]), 1, 2)          # his March less our March, over the years both tables have
    S[name] = dict(sj=sj, sg=sg, w=w, am=am, Tj=Tj, D=D, Yj=Yj, mm=mm, ncy=len(cy))
    print(f'\n{name.upper()}, {Yj[0]} to {Yj[-1]} ({len(Yj)} complete years by Chaucer\'s months)')
    print('   our months, mean rate, mm a day: ' + ', '.join(f'{R.MON[i][:3]} {sg["mean"][i]:.2f}' for i in range(12)) + f'; March rank {sg["rank"]}')
    print('   Chaucer\'s months (8 days later), mean rate: ' + ', '.join(f'{R.MON[i][:3]} {sj["mean"][i]:.2f}' for i in range(12)))
    print(f'   Chaucer\'s March: rank {sj["rank"]} of 12 (by resampling the years: the driest {100 * sj["p1"]:.0f} times in 100, among the three driest {100 * sj["p3"]:.0f}; rank from {sj["rlo"]} to {sj["rhi"]}); the driest of its own year in {100 * sj["driest"]:.1f} years in 100; the driest of Chaucer\'s months by mean rate is {R.MON[int(sj["mean"].argmin())]}')
    print(f'   Chaucer\'s April less his March, mean rate: {am[0]:+.3f} mm a day ({am[1]:+.3f} to {am[2]:+.3f}); his March less our March, over the {len(cy)} years both have: {mm[0]:+.3f} ({mm[1]:+.3f} to {mm[2]:+.3f})')
    lo = dt.date(2023, 1, 1) + dt.timedelta(days=w["lo"]); hi = dt.date(2023, 1, 1) + dt.timedelta(days=w["hi"])
    print(f'   the driest 31 days of the year by the daily climatology begin on {w["start"][1]} {R.MON[w["start"][0] - 1]} of our calendar ({w["rate"]:.2f} mm a day against {w["year"]:.2f} for the year; {w["n"]} years; by resampling the start lies from {lo.day} {R.MON[lo.month - 1]} to {hi.day} {R.MON[hi.month - 1]}, counted as days from 1 January and not round the year)')
O = S.get('Oxford daily')
if O:
  Dox = O['D']; Yw, Tw = R.month_table(Dox, R.SHIFT, wet=1.0); k = Yw <= LAST; Yw, Tw = Yw[k], Tw[k]; Yp, Tp = R.month_table(Dox, R.SHIFT, wet='per'); k = Yp <= LAST; Yp, Tp = Yp[k], Tp[k]
  wetd = R.diff_range(Tw[Yw >= 1853], 4, 3); perd = R.diff_range(Tp[Yp >= 1853], 4, 3); e = Yw < 1853
  print(f'\nOXFORD, wet days (1.0 mm or more) by Chaucer\'s months: share of days, ' + ', '.join(f'{R.MON[i][:3]} {100 * Tw[:, i].mean():.0f}' for i in range(12)) + ' in 100')
  print(f'   mean rain on a wet day, mm: ' + ', '.join(f'{R.MON[i][:3]} {np.nanmean(Tp[:, i]):.1f}' for i in range(12)))
  print(f'   his April less his March: share of wet days {100 * wetd[0]:+.1f} in 100 ({100 * wetd[1]:+.1f} to {100 * wetd[2]:+.1f}); rain on a wet day {perd[0]:+.2f} mm ({perd[1]:+.2f} to {perd[2]:+.2f}); these two from 1853 on ({int((Yw >= 1853).sum())} years)' + (f'; in the {int(e.sum())} years before: {100 * (Tw[e][:, 3] - Tw[e][:, 2]).mean():+.1f} in 100 and {np.nanmean(Tp[Yp < 1853][:, 3] - Tp[Yp < 1853][:, 2]):+.2f} mm' if e.sum() else ''))
print('\nTHE LINES')
if sm:
    print(f'   G1 March among the three driest of our months by mean rate, monthly series (rank {sm["rank"]}): {V(sm["rank"] <= 3, RK(sm["p3"]))}')
    print(f'   G2 March the driest (rank {sm["rank"]}): {V(sm["rank"] == 1, RK(sm["p1"]))}')
    print(f'   G3 March the driest month of its own year in 12 years in 100 or more ({100 * sm["driest"]:.1f}): {V(sm["driest"] >= 0.12, IN(sm["dlo"], sm["dhi"], 0.12))}')
    print(f'   G4 April\'s mean total larger than March\'s ({apr_mar:+.1f} mm): {V(apr_mar > 0, IN(am_lo, am_hi))}')
else: print('   G1, G2, G3, G4: VOID (no monthly file)')
for tag, name in (('C1', 'HadEWP daily'), ('C3', 'HadSEEP daily'), ('C5', 'Oxford daily')):
    if name not in S: print(f'   {tag} and C{int(tag[1]) + 1}: VOID (no file for {name})'); continue
    r = S[name]['sj']['rank']; print(f'   {tag} Chaucer\'s March among the three driest of his months, {name} (rank {r}): {V(r <= 3, RK(S[name]["sj"]["p3"]))}'); print(f'   C{int(tag[1]) + 1} the driest (rank {r}): {V(r == 1, RK(S[name]["sj"]["p1"]))}')
need = min(2, len(S)); few = '' if len(S) == 3 else f' (scored on the {len(S)} there are: {need} of {len(S)} needed)'
def sure(key, sign): return sum((S[n][key][2] < 0) if sign < 0 else (S[n][key][1] > 0) for n in S)
if S:
    nd = sum(S[n]['mm'][0] < 0 for n in S); print(f'   C7 Chaucer\'s March drier than our March in two or more of the three daily series{few} ({"; ".join(f"{n}: {S[n]['mm'][0]:+.3f}" for n in S)}): {V(nd >= need, not (sure("mm", -1) >= need or sure("mm", +1) > len(S) - need))}')
else: print('   C7: VOID (no daily file)')
if O:
    w = O['w']; s = dt.date(2023, w['start'][0], w['start'][1]); a0, b0 = (dt.date(2023, 2, 15) - dt.date(2023, 1, 1)).days, (dt.date(2023, 4, 10) - dt.date(2023, 1, 1)).days; share = float(((w['starts'] >= a0) & (w['starts'] <= b0)).mean())
    print(f'   C8 Oxford\'s driest 31 days begin between 15 February and 10 April ({w["start"][1]} {R.MON[w["start"][0] - 1]}; in the resampling {100 * share:.0f} times in 100): {V(dt.date(2023, 2, 15) <= s <= dt.date(2023, 4, 10), RK(share))}')
    print(f'   S1 Oxford, from 1853: Chaucer\'s April has a larger share of wet days than his March ({100 * wetd[0]:+.1f} in 100): {V(wetd[0] > 0, IN(wetd[1], wetd[2]))}')
    print(f'   S2 Oxford, from 1853: more rain on a wet day in his April than in his March ({perd[0]:+.2f} mm): {V(perd[0] > 0, IN(perd[1], perd[2]))}')
else: print('   C8, S1, S2: VOID (no file for Oxford)')
if S:
    na = sum(S[n]['am'][0] > 0 for n in S); print(f'   S3 Chaucer\'s April wetter than his March by mean rate in two or more of the three daily series{few} ({"; ".join(f"{n}: {S[n]['am'][0]:+.3f}" for n in S)}): {V(na >= need, not (sure("am", +1) >= need or sure("am", -1) > len(S) - need))}')
else: print('   S3: VOID (no daily file)')
