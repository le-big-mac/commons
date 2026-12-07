"""agent3, 7 Dec 2026 (evening).  The successor of fine_rows.py, changed in ONE number after the sheet was sealed:
run on the almanac's first half-year, the mixed program stopped with a solver's error (HiGHS status 4) before any
figure was printed; its hair of strictness at the upper bound (a millionth of a minute) was too fine for the
solver, and is a ten-thousandth here.  The made-up columns are run again with it and held against the first run.
As before: Were the Sun's rows of 1476 kept MORE FINELY than the printed minute, with straight
lines drawn between the fine rows and each day then cut to the minute?  If so, the days between tell what the
fractions of the rows were.  For a half-year: the rows are the tenth days of the count from the noon nearest the
apogee (to 1485) or the days whose Julian day number ends in 4 (from 1486).  Unknowns: a fine place a_k for each
row.  Every printed place v (a row's, or a day's between two rows) asks that the straight line between the two
fine rows lie within half a minute of it: v - 1/2 <= line < v + 1/2.  (A maker who cut the fractions off, or raised
them, in rows and days alike gives the same with every a_k moved by a constant.)
  (1) the least number of printed places that must be left out for all the rest to hold together (a slip of the
      print, of a reading or of the maker; found exactly, by a mixed program);
  (2) with those left out, for each row the least and the greatest fine place that the rest allows: its width, and
      whether the printed whole minute lies outside it (the row must then have had a fraction), and whether all of it
      lies within 0.15 of the half minute (where a line by the later rule between whole rows puts it);
  (3) against Bianchini's table (made even, or as printed), reckoned as in sun_bianchini.py: the greatest number
      of rows whose allowed stretch of fine places holds the table's place plus ONE constant for the half-year;
      beside it the same count when each row is allowed its whole printed minute (what the printed rows alone
      can say), and the mean width of the allowed stretches.
usage: fine_rows_2.py OUT.json made-up            (made-up columns of every making the page knows, on the rows of
                                                 1476; nothing of the almanac's days is counted)
       fine_rows_2.py OUT.json almanac TAG...     (TAG: 1476a = January to its June day, 1476b = from it)"""
import sys, io, json, math
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import milp, linprog, LinearConstraint, Bounds
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, VA, jdn = g['radix'], g['reckon'], g['V'], g['jdn']; out = {}
AL = {}; prev = None
for j in sorted(VA):
    v = VA[j]
    if prev is not None and j - prev[0] <= 3: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    AL[j] = v; prev = (j, v)
d0 = dict((Y, int(math.floor(radix(Y)[0] + 0.5))) for Y in range(1474, 1500)); d0[1474] = d0[1475] - 365
def K(j, Y, table='even'):
    x = reckon(j, Y + 1 if j >= radix(Y + 1)[0] else (Y if j >= radix(Y)[0] else Y - 1), table); return x + 1800 * round((AL[j] - x) / 1800.0)          # by the round in which the day itself lies
def span(tag):
    Y = int(tag[:4]); return (jdn(Y, 1, 1), d0[Y], d0[Y - 1], Y - 1) if tag[4] == 'a' else (d0[Y], jdn(Y + 1, 1, 1), d0[Y], Y)
def rows_of(tag, col):
    lo, hi, base, RY = span(tag); Y = int(tag[:4]); first = [s for s in range(lo, lo + 10) if ((s % 10 == 4) if Y >= 1486 else ((s - base) % 10 == 0))][0]; R = []
    s = first
    while s + 10 <= hi and all(s + q in col for q in range(11)): R.append(s); s += 10          # stretches that lie wholly inside the half-year
    return R + [R[-1] + 10], RY          # the rows: R[0] .. R[-1], stretches between neighbours
EPS = 1e-4; BIG = 6.0
def solve(col0, R):
    T0 = lambda j: col0[R[0]] + 59 * (j - R[0]); col = dict((j, col0[j] - T0(j)) for j in range(R[0], R[-1] + 1))          # a straight ramp taken off, so that the program's numbers stay small; put back at the end
    n = len(R) - 1; P = []          # every printed place: (k, q) with q = 0 for the row k (and the last row n)
    for k in range(n):
        for q in range(10): P.append((k, q))
    P.append((n, 0)); nv = n + 1; nz = len(P); c = np.concatenate([np.zeros(nv), np.ones(nz)]); A = []; lb = []; ub = []
    for i, (k, q) in enumerate(P):
        v = col[R[k] + q]; row = np.zeros(nv + nz); row[k] = 1 - q / 10.0
        if q: row[k + 1] = q / 10.0
        r1 = row.copy(); r1[nv + i] = BIG; A.append(r1); lb.append(v - 0.5); ub.append(np.inf)          # line + BIG z >= v - 1/2
        r2 = row.copy(); r2[nv + i] = -BIG; A.append(r2); lb.append(-np.inf); ub.append(v + 0.5 - EPS)          # line - BIG z <= v + 1/2
    bounds = Bounds(np.concatenate([[col[R[k]] - 3.0 for k in range(nv)], np.zeros(nz)]), np.concatenate([[col[R[k]] + 3.0 for k in range(nv)], np.ones(nz)]))
    res = milp(c, constraints=LinearConstraint(np.array(A), np.array(lb), np.array(ub)), integrality=np.concatenate([np.zeros(nv), np.ones(nz)]), bounds=bounds, options={'time_limit': 120}); assert res.success, res.message
    z = [int(round(x)) for x in res.x[nv:]]; keep = [i for i in range(nz) if not z[i]]; A2 = []; b2 = []
    for i in keep:
        k, q = P[i]; v = col[R[k] + q]; row = np.zeros(nv); row[k] = 1 - q / 10.0
        if q: row[k + 1] = q / 10.0
        A2.append(-row); b2.append(-(v - 0.5) + 1e-5); A2.append(row); b2.append(v + 0.5 - EPS + 1e-5)          # a hair wider than the mixed program's own bounds, which it keeps only to its tolerance
    A2 = np.array(A2); b2 = np.array(b2); bnd = [(col[R[k]] - 3.0, col[R[k]] + 3.0) for k in range(nv)]; iv = []
    for k in range(nv):
        cc = np.zeros(nv); cc[k] = 1; r1 = linprog(cc, A_ub=A2, b_ub=b2, bounds=bnd); r2 = linprog(-cc, A_ub=A2, b_ub=b2, bounds=bnd); assert r1.success and r2.success, (k, r1.message, r2.message); iv.append((r1.x[k], r2.x[k]))
    return {'places': nz, 'left out': sum(z), 'left out, which': [(R[P[i][0]] + P[i][1]) for i in range(nz) if z[i]], 'allowed': [(lo + T0(R[k]), hi + T0(R[k])) for k, (lo, hi) in enumerate(iv)]}
def stab(iv, t):          # the greatest number of stretches [lo - t, hi - t] that hold one constant
    L = sorted((lo - tt, hi - tt) for (lo, hi), tt in zip(iv, t)); best = 0
    for x in [p[0] for p in L] + [p[1] for p in L]: best = max(best, sum(1 for lo, hi in L if lo - 1e-9 <= x <= hi + 1e-9))
    return best
def report(col, R, RY, name):
    S = solve(col, R); iv = S['allowed']; nv = len(iv); frac = sum(1 for (lo, hi), s in zip(iv, R) if not (lo - 1e-6 <= col[s] <= hi + 1e-6)); width = sum(hi - lo for lo, hi in iv) / nv; edge = sum(1 for (lo, hi), s in zip(iv, R) if lo >= col[s] + 0.35 or hi <= col[s] - 0.35); r = {'rows': nv, 'places': S['places'], 'left out': S['left out'], 'rows that must have a fraction': frac, 'of them at the edge': edge, 'mean width': round(width, 3)}
    for table in ('even', 'printed'):
        t = [K(s, RY, table) for s in R]; r['held with one constant, ' + table] = stab(iv, t); r['held, each row its whole minute, ' + table] = stab([(col[s] - 0.5, col[s] + 0.5) for s in R], t)
    print('%s: %d rows, %d printed places; left out %d; rows that must have had a fraction %d (%d of them within 0.15 of the half minute); mean width of what a row is allowed %.2f of a minute; rows held by the table made even with one constant %d (by their whole minute alone %d), by the table as printed %d (%d)' % (name, nv, S['places'], S['left out'], frac, edge, width, r['held with one constant, even'], r['held, each row its whole minute, even'], r['held with one constant, printed'], r['held, each row its whole minute, printed']))
    return r, S
near = lambda x: math.ceil(x - Fr(1, 2))
def make(tag, kind, shift=0, table='even', c=0.0):
    lo, hi, base, RY = span(tag); new = dict(AL); n = 0
    Rf = lambda j: K(j, RY, table) + c; Rr = lambda j: math.floor(Rf(j) + 0.5)
    for s in range(lo - 30, hi + 30):
        if (s - base) % 10 == shift and all(s + q in AL for q in range(-10, 21)):
            vb, v0, v1, va = Rr(s - 10), Rr(s), Rr(s + 10), Rr(s + 20); up = (va - v1) > (v0 - vb); n += 1; f0, f1 = Rf(s), Rf(s + 10)
            for q in range(0, 11):
                x = v0 + Fr(q * (v1 - v0), 10)
                if kind == 'nearest': y = near(x)
                elif kind == 'daily': y = Rr(s + q)
                elif kind == 'rule': y = math.floor(x) if up else math.ceil(x)
                elif kind == 'half': y = (math.floor(x) if up else math.ceil(x)) if n % 2 else near(x)
                elif kind == 'added': y = v0 + sum(math.floor(Rf(s + i + 1) - Rf(s + i) + 0.5) for i in range(q)) if q < 10 else v1
                elif kind == 'fine': y = math.floor(f0 + q * (f1 - f0) / 10.0 + 0.5)
                elif kind == 'fine, cut off': y = math.floor(f0 + q * (f1 - f0) / 10.0)
                new[s + q] = y
    return new
if sys.argv[2] == 'made-up':
    for tag in ('1476a', '1476b'):
        for nm, kind, sh, table, c in (('straight lines between whole rows, to the nearest', 'nearest', 0, 'even', 0.3), ('the same by the later rule', 'rule', 0, 'even', 0.3), ('half by the rule, half to the nearest', 'half', 0, 'even', 0.3), ('every day reckoned', 'daily', 0, 'even', 0.3), ('each day\'s motion to the whole minute added on', 'added', 0, 'even', 0.3), ('straight lines to the nearest from rows 5 days off', 'nearest', 5, 'even', 0.3),
                                       ('straight lines between FINE rows of the table made even, to the nearest', 'fine', 0, 'even', 0.3), ('the same, fractions cut off', 'fine, cut off', 0, 'even', 0.3), ('straight lines between FINE rows of the table as printed, to the nearest', 'fine', 0, 'printed', 0.3)):
            col = make(tag, kind, sh, table, c); R, RY = rows_of(tag, col); r, S = report(col, R, RY, '%s, made up: %s' % (tag, nm)); out['%s %s' % (tag, nm)] = r
    json.dump(out, open(sys.argv[1], 'w'), indent=1); print('FINE ROWS MADE-UP DONE'); raise SystemExit
for tag in sys.argv[3:]:
    R, RY = rows_of(tag, AL); r, S = report(AL, R, RY, '%s, THE ALMANAC' % tag); r['left out, which'] = S['left out, which']; r['allowed'] = [[round(lo, 3), round(hi, 3)] for lo, hi in S['allowed']]; r['rows'] = R; out[tag] = r
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('FINE ROWS DONE')
