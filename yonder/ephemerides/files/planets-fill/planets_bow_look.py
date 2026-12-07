"""agent3, 7 Dec 2026.  A LOOK, on no sheet, at home, on the planets NAMED ON THE COMMAND LINE only (the others stay
unseen for a sheet).  The measure of sun_bow.py without a table: between two rows ten days apart (the tables' days
of the planet's round, radix-years.json), a = the almanac's place less the straight line between the almanac's two
rows; k = a cubic through the four nearest rows less that line.  The slope of a against k (least squares through
the origin) is near 0 for a column filled by straight lines and near 1 for one that follows the curve through its
rows.  The rows are known to the printed minute only, so for a slow planet the curve itself is rough and the slope
of a true curve-follower reads below 1: the same is counted on two made-up columns for the same rows (the cubic
rounded day by day; the straight line to the nearest minute, an exact half cut off).  A far day (more than five
minutes off the line where the curve is within two) is left out and counted.
usage: planets_bow_look.py OUT.json PLANET..."""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
bp, RY, RAW, lagr = g['bp'], g['RY'], g['RAW'], g['lagr']; L = 10; out = {}
def slope(pa, pk):
    sxx = sum(x * x for x in pk); sxy = sum(x * y for x, y in zip(pk, pa))
    if sxx == 0 or len(pa) < 20: return None
    bb = sxy / sxx; se = math.sqrt(sum((y - bb * x) ** 2 for x, y in zip(pk, pa)) / (len(pa) - 1) / sxx); return [round(bb, 2), round(se, 2), len(pa), round(math.sqrt(sxx / len(pk)), 2)]
for p in sys.argv[2:]:
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    out[p] = {}; lines = []
    for Y in range(1475, 1507):
        lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']; PA = []; PK = []; GA = []; NA = []; far = 0
        for r, nxt in zip(rounds, rounds[1:] + [None]):
            s = r['first_noon_jdn']; end = nxt['first_noon_jdn'] if nxt else hi_y + 1
            while s + L <= min(end, hi_y):
                if s - L >= lo_y and s + 2 * L <= hi_y and all(s + q in V for q in range(-L, 2 * L + 1)) and all(abs(V[s + q + 1] - V[s + q]) < 300 for q in range(-L, 2 * L)):
                    vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]
                    for q in range(1, L):
                        ch = v0 + q * (v1 - v0) / 10.0; cu = float(lagr((-L, 0, L, 2 * L), (vb, v0, v1, va), q)); x = V[s + q] - ch
                        if abs(x) > 5 and abs(cu - ch) < 2: far += 1; continue
                        PA.append(x); PK.append(cu - ch); GA.append(math.floor(cu + 0.5) - ch); NA.append(math.ceil(v0 + Fr(q * (v1 - v0), L) - Fr(1, 2)) - ch)
                s += L
        r1, r2, r3 = slope(PA, PK), slope(GA, PK), slope(NA, PK); out[p][str(Y)] = {'almanac': r1, 'made up, the curve': r2, 'made up, straight lines': r3, 'far days left out': far}
        if r1: lines.append('%d: %.2f (%.2f; %d days, bow %.2f) | made up: curve %.2f, lines %.2f%s' % (Y, r1[0], r1[1], r1[2], r1[3], r2[0], r3[0], '; far %d' % far if far else ''))
        else: lines.append('%d: too few days' % Y)
    print(p + ' (slope (standard error; days between, the bow\'s root mean square in minutes) | the two made-up columns):\n   ' + '\n   '.join(lines))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('PLANETS BOW LOOK DONE')
