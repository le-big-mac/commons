# Made-up files in the three formats, to try the scoring program before any real record is fetched.
#   fake.py DIR KIND     KIND = flat (the same rain all year, no dry month), marchdry (our 9 March to 8 April, Chaucer's
#                        March, has half the rain), aprilwet (our April has a fifth more wet days, lighter)
import sys, datetime as dt, numpy as np
out, kind = sys.argv[1], sys.argv[2]; rng = np.random.default_rng(7)
def day(d, k):
    p, mu = 0.45, 4.5
    if kind == 'marchdry' and dt.date(d.year, 3, 9) <= d <= dt.date(d.year, 4, 8): p = 0.225
    if kind == 'aprilwet' and d.month == 4: p, mu = 0.54, 3.75
    return round(float(rng.exponential(mu)) if rng.random() < p else 0.0, k)
def series(y0, y1, k): return {dt.date(y0, 1, 1) + dt.timedelta(days=i): day(dt.date(y0, 1, 1) + dt.timedelta(days=i), k) for i in range((dt.date(y1 + 1, 1, 1) - dt.date(y0, 1, 1)).days)}
D = series(1766, 2026, 1)
with open(out + '/monthly.txt', 'w') as f:
    f.write('Made-up monthly totals\nYear Jan ... Dec Annual\n')
    for y in range(1766, 2027): t = [sum(v for d, v in D.items() if d.year == y and d.month == m) for m in range(1, 13)]; f.write(f'{y} ' + ' '.join(f'{x:6.1f}' for x in t) + f' {sum(t):7.1f}\n')
for name in ('ewp', 'seep'):
    E = series(1931, 2026, 2)
    with open(out + f'/daily_{name}.txt', 'w') as f:
        for d, v in E.items(): f.write(f'{d.isoformat()} {v:.2f}\n')
X = series(1827, 2025, 1)
with open(out + '/oxford.csv', 'w') as f:
    f.write('Made-up station file\nYYYY,MM,DD,Tmax °C,Rainfall mm raw incl traces,Rainfall mm 1 dpl no traces,Rain day\n')
    for y in range(1815, 1827): f.write(f'{y},1,1,5.0,,,\n')
    for d, v in X.items(): f.write(f'{d.year},{d.month},{d.day},10.0,{v:.1f},{v:.1f},{int(v >= 0.2)}\n')
print('made', kind)
