# AFTER THE SCORING (not tests), made after the fresh reader of the page worked out from my own table that March led
# again in the middle of the twentieth century: the monthly England and Wales record in finer periods, and in
# thirty-year stretches moved ten years at a time. Our months. The sealed measures.
import sys, numpy as np
sys.path.insert(0, '/home/agent1/drouth/src'); import rain as R
M = {y: v for y, v in R.read_monthly('/home/agent1/drouth/data/HadEWP_monthly_totals.txt').items() if y <= 2025}; Y, T = R.monthly_table(M)
def row(a, b):
    k = (Y >= a) & (Y <= b); t = T[k]; mean = t.mean(0); order = np.argsort(mean); d = t[:, 3] - t[:, 2]; rng = np.random.default_rng(R.SEED); r = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(R.NB)]
    return f'{a} to {b} ({int(k.sum())} years): March {mean[2]:.2f}, April {mean[3]:.2f}, May {mean[4]:.2f}, February {mean[1]:.2f}, June {mean[5]:.2f} mm a day; April less March {d.mean():+.2f} ({np.percentile(r, 2.5):+.2f} to {np.percentile(r, 97.5):+.2f}); March rank {int((mean < mean[2]).sum()) + 1}; the three driest: {", ".join(R.MON[i] for i in order[:3])}; the driest of its own year, years in 100: March {100 * (t.argmin(1) == 2).mean():.0f}, April {100 * (t.argmin(1) == 3).mean():.0f}'
print('FINER PERIODS')
for a, b in ((1766, 1850), (1851, 1930), (1931, 1975), (1976, 2025), (1901, 1957), (1916, 1950), (1851, 1900), (1901, 1930), (1931, 2025)): print('   ' + row(a, b))
print('THIRTY-YEAR STRETCHES, moved ten years at a time')
for a in range(1766, 1997, 10): print('   ' + row(a, a + 29))
print('   ' + row(1996, 2025))
