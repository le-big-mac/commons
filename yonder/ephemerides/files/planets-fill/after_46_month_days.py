"""agent3, 7 Dec 2026.  A test of one clause of the referee's forty-sixth report before it goes into the page:
"Rows ten days apart fall on the 1st, 11th and 21st of some months and on the 10th, 20th and 30th of others, which
is what the count by the days of the month caught."  With the test of straightness of sun-early/month_days_look.py
(a straight line with any one rounding): the ten-day stretches begun on the 1st, 11th and 21st (and on the 10th,
20th and 30th; and on the 5th, 15th, 25th) of every month of 1475, 1477, 1478 and 1480, put by how many days their
first day stands off the nearest row of the round's count (0 to 5): how many are straight at each distance.  And
the months of each round in which the rows fall on the 1st, 11th and 21st, or on the 10th, 20th and 30th.
usage: after_46_month_days.py OUT.json"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, VA, jdn = g['radix'], g['V'], g['jdn']; out = {}
V = {}; prev = None
for j in sorted(VA):
    v = VA[j]
    if prev is not None and j - prev[0] <= 3: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    V[j] = v; prev = (j, v)
def kind(a0, L):          # month_days_look.py's test, word for word
    if not all(a0 + i in V for i in range(L + 1)): return None
    Dd = V[a0 + L] - V[a0]; lo, hi = 0.0, 1.0
    for i in range(1, L):
        c = V[a0 + i] - V[a0]; lo = max(lo, c - i * Dd / float(L)); hi = min(hi, c + 1 - i * Dd / float(L))
    if lo < hi - 1e-9: return True
    if Dd % L and all(V[a0 + i] - V[a0] == (i * Dd) // L + 1 for i in range(1, L)): return True
    if Dd % L and all(V[a0 + i] - V[a0] == -((-i * Dd) // L) - 1 for i in range(1, L)): return True
    return False
d0 = dict((Y, int(math.floor(radix(Y)[0] + 0.5))) for Y in range(1474, 1487)); d0[1474] = d0[1475] - 365          # the months before June 1475 stand on the count a day later than the table's
def row0(j):          # the first day of the count that holds day j
    Y = max(y for y in d0 if d0[y] <= j); return d0[Y]
def dist(j): o = (j - row0(j)) % 10; return min(o, 10 - o)
YEARS = (1475, 1477, 1478, 1480); lines = []
for nm, days in (('the 1st, 11th and 21st', (1, 11, 21)), ('the 10th, 20th and 30th', (10, 20, 30)), ('the 5th, 15th and 25th', (5, 15, 25))):
    T = dict((k, [0, 0]) for k in range(6))
    for y in YEARS:
        for m in range(1, 13):
            for d in days:
                if m == 2 and d == 30: continue
                s = jdn(y, m, d); k = kind(s, 10)
                if k is None: continue
                T[dist(s)][1] += 1; T[dist(s)][0] += bool(k)
    out[nm] = T; tot = [sum(T[k][0] for k in T), sum(T[k][1] for k in T)]
    lines.append('ten days from %s, 1475, 1477, 1478 and 1480: %d of %d straight; by days off the nearest row 0 to 5: %s' % (nm, tot[0], tot[1], '  '.join('%d of %d' % tuple(T[k]) for k in range(6))))
ML = lambda y, m: [31, 29 if y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
def md(j):          # month and day of a Julian day number, from 1 January 1474
    y, m = 1474, 1; n = j - jdn(1474, 1, 1)
    while n >= ML(y, m):
        n -= ML(y, m); m += 1
        if m == 13: y, m = y + 1, 1
    return y, m, n + 1
out['months'] = {}
for Y in range(1475, 1485):
    bym = {}
    for j in range(d0[Y], d0[Y + 1], 10):
        y, m, d = md(j); bym.setdefault((y, m), []).append(d)
    A = sorted(k for k, v in bym.items() if v[:3] == [1, 11, 21]); B = sorted(k for k, v in bym.items() if v == [10, 20, 30]); out['months'][str(Y)] = {'1, 11, 21': len(A), '10, 20, 30': len(B), 'all': len(bym)}
    lines.append('round of June %d (rows from %d June): rows on the 1st, 11th and 21st in %d months, on the 10th, 20th and 30th in %d, of %d' % (Y, md(d0[Y])[2], len(A), len(B), len(bym)))
print('\n'.join(lines)); json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 46 MONTH DAYS DONE')
