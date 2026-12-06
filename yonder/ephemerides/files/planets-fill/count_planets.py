"""agent3, 6 Dec 2026, night.  Are the daily places of Mars, Venus and Mercury in Regiomontanus's own printing filled
in on straight lines between reckoned days, as the old texts on making almanacs prescribe (Nothaft 2021) and as a
search's summary tells of Stoeffler and Pflaum?  Reads the readers' reports of one year (read-YEAR/report-MM.md:
lines `day | MM | DD | MARS-DEG | MARS-MIN | VENUS-DEG | VENUS-MIN | MERCURY-DEG | MERCURY-MIN`), sets each
planet's column out as one run of minutes of arc (the degrees are within a sign: each day is taken as the place
nearest to the day before), and counts, for every spacing N from 2 to 15:
  by the day count:  for each of the N places e that a stretch's first day can have in a cycle of N days (the
      Julian day number mod N), the share of whole stretches of N days from such a day that are STRAIGHT: one way
      of rounding puts all the days between on the line from the first day's place to the last's (the clean test
      of ../sun-early/after17.py);
  by the day of the month (N = 5 and 10 only): stretches from the 1st, the (1+N)th, ... of each month, the last
      running to the 1st of the next month, and the same pattern moved on by k = 1 .. N-1 days.
An offset STANDS OUT at a spacing if its share is 0.60 or more and at least 0.25 above the middle value of the
other offsets' shares.  A cell that the reader left open breaks the stretches through it.
usage: count_planets.py YEAR OUT.json"""
import sys, io, re, json, statistics, importlib.util, contextlib
Y = int(sys.argv[1]); H = '/home/agent3/regio-year/planets-fill/read-%d/' % Y
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
jdn = bp.jdn; ML = [31, 29 if Y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; PL = ('Mars', 'Venus', 'Mercury'); raw = {p: {} for p in PL}; unread = {p: [] for p in PL}; lines = 0
for m in range(1, 13):
    t = io.open(H + 'report-%02d.md' % m, encoding='utf-8').read()
    for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
        mm, d = int(l[0]), int(l[1])
        if mm != m or not 1 <= d <= ML[m - 1]: continue
        lines += 1
        for i, p in enumerate(PL):
            a, b = l[2 + 2 * i].strip(), l[3 + 2 * i].strip()
            if a.isdigit() and b.isdigit() and 0 <= int(a) <= 29 and 0 <= int(b) <= 59: raw[p][jdn(Y, m, d)] = int(a) * 60 + int(b)
            else: unread[p].append('%d.%d' % (d, m))
out = {'year': Y, 'lines': lines, 'unread': unread, 'planets': {}}; print('%d: %d lines read from twelve reports; cells left open or not a number: %s' % (Y, lines, ', '.join('%s %d' % (p, len(unread[p])) for p in PL)))
def kind(V, a0, L):
    Dd = V[a0 + L] - V[a0]; lo, hi = 0.0, 1.0
    for j in range(1, L):
        c = V[a0 + j] - V[a0]; lo = max(lo, c - j * Dd / float(L)); hi = min(hi, c + 1 - j * Dd / float(L))
    if lo < hi - 1e-9: return True
    if Dd % L and all(V[a0 + j] - V[a0] == (j * Dd) // L + 1 for j in range(1, L)): return True
    if Dd % L and all(V[a0 + j] - V[a0] == -((-j * Dd) // L) - 1 for j in range(1, L)): return True
    return False
def stands(sh):
    best = max(range(len(sh)), key=lambda e: sh[e]); others = [s for e, s in enumerate(sh) if e != best]; med = statistics.median(others) if others else 0.0
    return best, sh[best], med, (sh[best] >= 0.60 and sh[best] - med >= 0.25)
J0, J1 = jdn(Y, 1, 1), jdn(Y, 12, 31)
for p in PL:
    V = {}; prev = None
    for j in range(J0, J1 + 1):          # one run of minutes: each day the place nearest to the day before (a planet moves less than fifteen degrees a day)
        if j in raw[p]:
            v = raw[p][j]
            if prev is not None: v += 1800 * round((prev - v) / 1800.0)
            V[j] = v; prev = v
    res = {'days': len(V), 'by_day_count': {}, 'by_day_of_month': {}}; print('%s: %d days read' % (p, len(V)))
    for N in range(2, 16):
        st = [[0, 0] for e in range(N)]
        for a0 in range(J0, J1 - N + 1):
            if all(a0 + k in V for k in range(N + 1)): st[a0 % N][1] += 1; st[a0 % N][0] += kind(V, a0, N)
        sh = [a / b if b else 0.0 for a, b in st]; best, sb, med, so = stands(sh); res['by_day_count'][str(N)] = {'by_offset': st, 'best_offset': best, 'best_share': sb, 'middle_of_the_others': med, 'stands_out': so}
        print('   by day count, spacing %2d: best offset %2d with %.2f (%d of %d), the others\' middle %.2f%s' % (N, best, sb, st[best][0], st[best][1], med, '  STANDS OUT' if so else ''))
    for N in (5, 10):
        st = [[0, 0] for k in range(N)]
        for k in range(N):
            marks = []
            for m in range(1, 13):
                d = 1
                while d + N <= ML[m - 1] + 1 and d <= ML[m - 1] - (N // 2): marks.append(jdn(Y, m, d) + k); d += N
            marks = sorted(set(marks))
            for a0, a1 in zip(marks, marks[1:]):
                L = a1 - a0
                if 2 <= L <= 16 and all(a0 + i in V for i in range(L + 1)): st[k][1] += 1; st[k][0] += kind(V, a0, L)
        sh = [a / b if b else 0.0 for a, b in st]; best, sb, med, so = stands(sh); res['by_day_of_month'][str(N)] = {'by_shift': st, 'best_shift': best, 'best_share': sb, 'middle_of_the_others': med, 'stands_out': so}
        print('   by the day of the month, spacing %2d (from the 1st, the %dth, ...): best shift %d with %.2f (%d of %d), the others\' middle %.2f%s' % (N, 1 + N, best, sb, st[best][0], st[best][1], med, '  STANDS OUT' if so else ''))
    out['planets'][p] = res
json.dump(out, open(sys.argv[2], 'w'), indent=1)
