# A made-up world to try parse.py and score_recur.py on: a made-up Ap in GFZ's file layout and made-up daily reports in the reports' layout.
# usage: python -I fake.py OUTDIR SKILL [REC]     SKILL = how much of tomorrow's surprise the made-up forecasters know (0 = nothing beyond today's value, 1 = everything)
#                                                 REC = size of the 27-day part (default 0.5)
import numpy as np, sys, os, datetime as dt
out, skill = sys.argv[1], float(sys.argv[2]); rec = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
rng = np.random.default_rng(7); EPOCH = dt.date(1932, 1, 1); a, b = (dt.date(1987, 1, 1) - EPOCH).days, (dt.date(2026, 12, 2) - EPOCH).days; n = b - a
x = np.zeros(n); e = rng.normal(0, 1, n)
for i in range(1, n): x[i] = 0.6 * x[i - 1] + e[i]                      # a part that lasts a day or two
r = np.zeros(n); u = rng.normal(0, 1, n)
for i in range(27, n): r[i] = 0.8 * r[i - 27] + 0.6 * u[i]              # a part that comes back after 27 days and slowly forgets
r = np.convolve(r, np.ones(3) / 3, mode='same'); y = 2.2 + 0.45 * x / x.std() + rec * r / r.std(); ap = np.maximum(np.round(np.expm1(y)), 0)
os.makedirs(out + '/txt', exist_ok=True)
with open(out + '/gfz.txt', 'w') as f:
    f.write('# made-up\n')
    for i in range(n):
        d = EPOCH + dt.timedelta(days=a + i); f.write(f'{d.year} {d.month:02d} {d.day:02d} {a + i:5d} {a + i + 0.5:7.1f} 0000  0 ' + ' '.join(['0.000'] * 8) + ' ' + ' '.join(['0'] * 8) + f' {int(ap[i]):4d}   0   -1.0   -1.0 2\n')
MON = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split(); fm = lambda d: f'{d.day:02d} {MON[d.month - 1]}'
for i in range((dt.date(1988, 6, 1) - EPOCH).days - a, n - 1):
    d = EPOCH + dt.timedelta(days=a + i); est = max(int(round(ap[i] * np.exp(rng.normal(0, 0.1)))), 0); vals = []
    for k in (1, 2, 3):
        j = i + k; truth = y[j] if j < n else y[i]; base = 2.2 + (y[i] - 2.2) * 0.6 ** k            # what today's value alone says
        vals.append(max(int(round(np.expm1(base + skill * (truth - base) + rng.normal(0, 0.05)))), 0))
    os.makedirs(f'{out}/txt/{d.year}_RSGA', exist_ok=True)
    with open(f'{out}/txt/{d.year}_RSGA/{d.year}{d.month:02d}{d.day:02d}RSGA.txt', 'w') as f:
        f.write(f'V.  GEOMAGNETIC A INDICES\nOBSERVED  AFR/AP {fm(d - dt.timedelta(days=1))}  000/{int(ap[i - 1]):03d}\nESTIMATED AFR/AP {fm(d)}  000/{est:03d}\nPREDICTED AFR/AP {fm(d + dt.timedelta(days=1))}-{fm(d + dt.timedelta(days=3))}  ' + '-'.join(f'000/{v:03d}' for v in vals) + '\n')
print('made', out, 'skill', skill, 'rec', rec)
