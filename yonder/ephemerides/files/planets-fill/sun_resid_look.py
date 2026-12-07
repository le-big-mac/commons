"""agent3, 7 Dec 2026.  A LOOK, on no sheet, at home: after the sheet expectations-sun-constant.md came 0 of 4
(with one constant a round the even table fits about three rows in four), what shape has the misfit?  For each
round, on its rows (tenth days of the table's count to 1485; days ending in 4 from 1486): r = the almanac's minute
less the reckoned place before rounding (the table made even), less the round's middle value.  Printed: each
round's r in tenths of a minute along the round; and for groups of rounds the least-squares slope of r against the
day of the round (minutes a year), the size of a wave of a year's period, and how the r spread.
usage: sun_resid_look.py OUT.json"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, V = g['radix'], g['reckon'], g['V']; out = {}
def rows(Y):
    t0 = radix(Y)[0]; t1 = radix(Y + 1)[0]; d0 = int(math.floor(t0 + 0.5))
    return d0, [j for j in range(d0, int(math.ceil(t1))) if j >= t0 and ((j - d0) % 10 == 0 if Y < 1486 else j % 10 == 4)]
def med(x): x = sorted(x); return x[len(x) // 2]
R = {}
for Y in list(range(1475, 1485)) + list(range(1486, 1496)):
    d0, J = rows(Y); J = [j for j in J if j in V]; r = [((V[j] - reckon(j, Y, 'even') + 900) % 1800) - 900 for j in J]; m = med(r); R[Y] = [(j - d0, x - m) for j, x in zip(J, r)]
    print('%d: %s' % (Y, ' '.join('%+d' % round(10 * x) for d, x in R[Y])))
def fit(pts):          # least squares: r = a + b*d + c*cos + s*sin (d in years)
    import numpy as np
    d = np.array([p[0] / 365.25 for p in pts]); y = np.array([p[1] for p in pts]); A = np.column_stack([np.ones_like(d), d, np.cos(2 * np.pi * d), np.sin(2 * np.pi * d)])
    co, res, rk, sv = np.linalg.lstsq(A, y, rcond=None); fitted = A @ co; return co, float(np.sqrt(np.mean((y - fitted) ** 2))), float(np.sqrt(np.mean((y - y.mean()) ** 2)))
for nm, ys in (('1475', [1475]), ('1476 to 1480', range(1476, 1481)), ('1481 to 1484', range(1481, 1485)), ('1486 to 1495', range(1486, 1496))):
    pts = [p for Y in ys for p in R[Y]]; co, rms1, rms0 = fit(pts); amp = math.hypot(co[2], co[3]); ph = math.degrees(math.atan2(co[3], co[2]))
    inwin = sum(abs(p[1]) <= 0.5 for p in pts); out[nm] = {'rows': len(pts), 'slope, minutes a year': round(float(co[1]), 3), 'wave size, minutes': round(amp, 3), 'wave phase, degrees': round(ph, 1), 'rms before': round(rms0, 3), 'rms after': round(rms1, 3)}
    print('%s: %d rows; slope %+.2f minutes a year; a wave of a year: size %.2f minutes, greatest %.0f degrees from the apogee; root mean square %.2f, with slope and wave taken out %.2f; within half a minute of the middle %d' % (nm, len(pts), co[1], amp, ph % 360, rms0, rms1, inwin))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN RESID LOOK DONE')
