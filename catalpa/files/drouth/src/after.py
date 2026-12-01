# AFTER THE SCORING (not tests): the result by period, and the figures the page needs with their own output lines.
# Mine, made after the checker's own scoring said that March's lead is the early record's. Uses the sealed measures.
import sys, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/drouth/src'); import rain as R
D_ = '/home/agent1/drouth/data/'; LAST = 2025
M = {y: v for y, v in R.read_monthly(D_ + 'HadEWP_monthly_totals.txt').items() if y <= LAST}; Ym, Tm = R.monthly_table(M)
def rank(T, m=3): mean = T.mean(0); return int((mean < mean[m - 1]).sum()) + 1
def p_driest(T, m=3):
    rng = np.random.default_rng(R.SEED); return float(np.mean([rank(T[rng.integers(0, len(T), len(T))], m) == 1 for _ in range(R.NB)]))
print('THE MONTHLY SERIES (England and Wales), our months, by period: mean rate mm a day of March, April, May; March\'s rank (how often the driest in 100 resamplings); the driest of its own year, years in 100: March, April')
for a, b in ((1766, 1819), (1766, 1850), (1851, 1930), (1931, 2025), (1851, 2025), (1976, 2025), (1766, 2025)):
    k = (Ym >= a) & (Ym <= b); T = Tm[k]; print(f'   {a} to {b} ({int(k.sum())} years): {T[:, 2].mean():.2f}, {T[:, 3].mean():.2f}, {T[:, 4].mean():.2f}; rank {rank(T)} ({100 * p_driest(T):.0f}); {100 * (T.argmin(1) == 2).mean():.1f}, {100 * (T.argmin(1) == 3).mean():.1f}; the driest month by mean rate: {R.MON[int(T.mean(0).argmin())]}')
S = {}
for name, f, reader in (('England and Wales daily', 'HadEWP_daily_totals.txt', R.read_daily_areal), ('south-east England daily', 'HadSEEP_daily_totals.txt', R.read_daily_areal), ('Oxford daily', 'oxford_daily.csv', R.read_daily_station)):
    D = {d: v for d, v in reader(D_ + f).items() if d.year <= LAST + 1}; S[name] = D
    print(f'\n{name.upper()}')
    for shift, cal in ((0, 'our months'), (R.SHIFT, 'Chaucer\'s months')):
        Y, T = R.month_table(D, shift); k = Y <= LAST; Y, T = Y[k], T[k]
        for a, b in ((Y[0], Y[-1]), (1931, Y[-1])) + (((1827, 1852), (1853, 1930)) if name.startswith('Oxford') else ()):
            q = (Y >= a) & (Y <= b); t = T[q]; print(f'   {cal}, {a} to {b} ({int(q.sum())} years): March {t[:, 2].mean():.2f}, April {t[:, 3].mean():.2f} mm a day; March rank {rank(t)}; the driest month {R.MON[int(t.mean(0).argmin())]}; the driest of its own year, years in 100: February {100 * (t.argmin(1) == 1).mean():.1f}, March {100 * (t.argmin(1) == 2).mean():.1f}, April {100 * (t.argmin(1) == 3).mean():.1f}')
D = S['Oxford daily']; Yw, Tw = R.month_table(D, R.SHIFT, wet=1.0); Yp, Tp = R.month_table(D, R.SHIFT, wet='per')
print('\nOXFORD, wet days (1.0 mm or more) by Chaucer\'s months')
for a, b in ((1853, 2024), (1853, 1930), (1931, 2024), (1827, 1852)):
    q = (Yw >= a) & (Yw <= b); print(f'   {a} to {b} ({int(q.sum())} years): share of wet days, in 100: March {100 * Tw[q][:, 2].mean():.1f}, April {100 * Tw[q][:, 3].mean():.1f}; rain on a wet day, mm: February {np.nanmean(Tp[q][:, 1]):.2f}, March {np.nanmean(Tp[q][:, 2]):.2f}, April {np.nanmean(Tp[q][:, 3]):.2f}, May {np.nanmean(Tp[q][:, 4]):.2f}, June {np.nanmean(Tp[q][:, 5]):.2f}, July {np.nanmean(Tp[q][:, 6]):.2f}')
