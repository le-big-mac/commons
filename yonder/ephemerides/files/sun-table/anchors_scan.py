"""agent3, 6 Dec 2026.  A LOOK, on no sheet, at the two years read whole ONLY (the thirty-two years' rows are not
touched, so that anything seen here can be tried on them afterwards).  If the Sun was reckoned from the tables on
every N-th day and the days between were filled in on a straight line, the filled days would stand off the circle by
a bow: half the Sun's change of daily motion (the equation's bend, which goes as the sine of the distance from the
far point) times N squared times f (1 - f), f being the place between two reckoned days.
 (1) The left-overs' strength by period (a plain periodogram of the daily left-overs), periods of 3 to 60 days.
 (2) For N from 4 to 16 and for 30 and 31 (a month), and every possible first day: the share c of that bow that the
     left-overs carry, and how much of the left-overs' spread it takes away.  For months the reckoned day is a fixed
     day of the month.
usage: anchors_scan.py OUT.json"""
import sys, json, math
import numpy as np
R = '/home/agent3/regio-year/'
def jdn(y, m, d):
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
out = {}
for y, ef in ((1498, 'errors.json'), (1493, 'second-year/errors.json')):
    E = json.load(open(R + ef)); fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; rw = [x for x in E['rows'] if x['whole'] and not x['flagged']]; j0 = jdn(y, 1, 1)
    t = np.array([jdn(y, x['month'], x['day']) - j0 for x in rw], float); dom = np.array([x['day'] for x in rw]); mon = np.array([x['month'] for x in rw]); book = np.array([x['book_sun'] for x in rw]); L = fit['L0'] + fit['n'] * t; a = np.radians((L - fit['far_point']) % 360.0); e = fit['e']
    res = 60.0 * ((book - (L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a)))) + 180.0) % 360.0 - 180.0); res = res - res.mean(); var = float(res @ res)
    bend = 60.0 * math.degrees(e) * np.sin(a) * math.radians(fit['n']) ** 2          # minutes of arc a day squared: the second difference of the equation with its sign turned (the equation is -e sin a)
    print('%d: %d days; the left-overs scatter by %.3f' % (y, len(t), res.std()))
    # (1)
    per = np.array([3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 20, 22, 25, 28, 30, 31, 35, 40, 50, 60], float); pw = []
    for P in per:
        G = np.column_stack([np.sin(2 * math.pi * t / P), np.cos(2 * math.pi * t / P)]); c = np.linalg.lstsq(G, res, rcond=None)[0]; pw.append(float(math.hypot(c[0], c[1])))
    print('   (1) a wave\'s half swing by period in days: ' + ' '.join('%g:%.2f' % (P, v) for P, v in zip(per, pw)))
    # (2)
    best = []
    for N in list(range(4, 17)):
        for ph in range(N):
            f = ((t - ph) % N) / N; x = 0.5 * bend * N * N * f * (1 - f); x = x - x.mean(); c = float(x @ res / (x @ x)); gain = float((c * x) @ (c * x)) / var * (1 if c > 0 else -1); best.append((gain, N, ph, c))
    for D0 in range(1, 29):          # a month: the reckoned day is day D0 of each month; f runs from one such day to the next
        idx = np.where(dom == D0)[0]; f = np.zeros(len(t)); n = np.ones(len(t))
        for i in range(len(t)):
            prev = idx[idx <= i]; nxt = idx[idx > i]
            if len(prev) and len(nxt): n[i] = t[nxt[0]] - t[prev[-1]]; f[i] = (t[i] - t[prev[-1]]) / n[i]
        x = 0.5 * bend * n * n * f * (1 - f); x = x - x.mean(); c = float(x @ res / (x @ x)); gain = float((c * x) @ (c * x)) / var * (1 if c > 0 else -1); best.append((gain, 'month', D0, c))
    best.sort(key=lambda z: -z[0])
    print('   (2) the bows that take most of the spread away (share of the spread, N, first day, the share c of the bow carried): ' + '; '.join('%.3f N=%s first %d c=%+.2f' % b for b in best[:6]))
    worst = sorted(best, key=lambda z: z[0])[:3]; print('       and the three that fit worst (the bow turned over): ' + '; '.join('%.3f N=%s first %d c=%+.2f' % b for b in worst))
    out[str(y)] = {'periods': dict(zip([str(P) for P in per], pw)), 'best': best[:10]}
json.dump(out, open(sys.argv[1], 'w'), indent=1)
