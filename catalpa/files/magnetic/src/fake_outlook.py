# A made-up world for score_outlook.py: a made-up index in GFZ's layout and made-up weekly outlooks in outlooks.csv's layout.
# usage: python -I fake_outlook.py OUTDIR HORIZON SKILL [HIGH]
#   the made-up forecasters know SKILL of each day's surprise for the first HORIZON days of an outlook and nothing beyond;
#   HIGH (default 1.0) multiplies everything they print from 2006 on
import numpy as np, sys, os, datetime as dt, csv
out, horizon, skill = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); high = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
rng = np.random.default_rng(11); EPOCH = dt.date(1932, 1, 1); a, b = (dt.date(1968, 1, 1) - EPOCH).days, (dt.date(2026, 3, 1) - EPOCH).days; n = b - a
x = np.zeros(n); e = rng.normal(0, 1, n)
for i in range(1, n): x[i] = 0.6 * x[i - 1] + e[i]
r = np.zeros(n); u = rng.normal(0, 1, n)
for i in range(27, n): r[i] = 0.8 * r[i - 27] + 0.6 * u[i]
r = np.convolve(r, np.ones(3) / 3, mode='same'); y = 2.2 + 0.45 * x / x.std() + 0.5 * r / r.std(); ap = np.maximum(np.round(np.expm1(y)), 0)
os.makedirs(out, exist_ok=True)
with open(out + '/gfz.txt', 'w') as f:
    f.write('# made-up\n')
    for i in range(n):
        d = EPOCH + dt.timedelta(days=a + i); f.write(f'{d.year} {d.month:02d} {d.day:02d} {a + i:5d} {a + i + 0.5:7.1f} 0000  0 ' + ' '.join(['0.000'] * 8) + ' ' + ' '.join(['0'] * 8) + f' {int(ap[i]):4d}   0   -1.0   -1.0 2\n')
rows = []; num = 1000; d = dt.date(1997, 6, 10)
while d < dt.date(2025, 12, 31):
    wed = d < dt.date(2012, 3, 1); cover = d if wed else d - dt.timedelta(days=1); first = cover + dt.timedelta(days=1) if wed else cover; i0 = (first - EPOCH).days - a
    for p in range(27):
        j = i0 + p; base = 2.2 + 0.35 * (y[j - 27 if p < 25 else j - 54] - 2.2)                  # what last turn alone says, believed in part
        val = base + (skill * (y[j] - base) if p < horizon else 0.0) + rng.normal(0, 0.05); v = np.expm1(val) * (high if first.year >= 2006 else 1.0)
        rows.append([num, cover.isoformat(), (first + dt.timedelta(days=p)).isoformat(), (first - cover).days + p, 100, max(int(round(v)), 0), 3])
    num += 1; d += dt.timedelta(days=7)
with open(out + '/outlooks.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['bulletin', 'cover_date', 'target_day', 'days_after_cover', 'flux', 'ap', 'largest_kp']); w.writerows(rows)
print('made', out, 'horizon', horizon, 'skill', skill, 'high', high, '; outlooks', num - 1000)
