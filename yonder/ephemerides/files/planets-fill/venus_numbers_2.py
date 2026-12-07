"""agent3, 7 Dec 2026.  Numbers against numbers for one round of Venus, with a SHIFT.  The almanac's Venus in round N
(beginning as whole_book.py's rule has it) against the column Locus of two neighbouring sub-tables of Venus in
Bianchini's Tabulae (Venice 1495), each page read by two fresh readers (FOLDER/report-NAME-first.md and -second.md,
NAME = SUB-1, SUB-2, SUB-3; a row counts only where the two give the same three numbers).  Locus is signs of sixty
degrees, degrees and minutes, made one run through the full circle and a smooth function of the day (a cubic through
the four nearest rows).  The almanac's advance from one day of the table to the next is held against
M(b + d) - M(a + d), where M is a mix of the two sub-tables, (1 - f) of the first and f of the second, and d is a
shift in days: the table entered d days later than its rows.  One f (0 to 1 by twentieths) and one d (-3 to +3 by
twentieths) for the whole round: the pair with the least sum of differences over the ten-day advances of days 0 to
190 and 390 to 560 and the five-day advances of days 190 to 390.
usage: venus_numbers_2.py N FOLDER SUBA SUBB OUT.json"""
import sys, io, re, json, math, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; N, FOLDER, SA, SB, OUT = int(sys.argv[1]), sys.argv[2].rstrip('/') + '/', sys.argv[3], sys.argv[4], sys.argv[5]


def reading(sub, which):
    rows = {}
    for page in (1, 2, 3):
        t = io.open(D + FOLDER + 'report-%s-%d-%s.md' % (sub, page, which), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?row \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            rows[int(l[0])] = tuple(x.strip() for x in l[1:])
    return rows


TAB = {}; cells = same = 0; differ = []
for sub in (SA, SB):
    a, b = reading(sub, 'first'), reading(sub, 'second'); L = {}
    for g in sorted(set(a) | set(b)):
        for i in range(3):
            cells += 1
            if g in a and g in b and a[g][i] == b[g][i] and a[g][i].isdigit(): same += 1
            else: differ.append('%s day %d, %s: %s / %s' % (sub, g, 'SGM'[i], a.get(g, ('-',) * 5)[i], b.get(g, ('-',) * 5)[i]))
        if g in a and g in b and a[g][:3] == b[g][:3] and all(x.isdigit() for x in a[g][:3]): L[g] = int(a[g][0]) * 3600 + int(a[g][1]) * 60 + int(a[g][2])
    days = sorted(L); off = 0
    for x, y in zip(days, days[1:]):
        if L[y] + off < L[x] - 10000: off += 21600
        L[y] += off
    TAB[sub] = L; print('%s: %d rows read by both readers; %d of them with the three numbers of Locus the same in both' % (sub, len(set(a) & set(b)), len(L)))
print('cells of Locus in all: %d; the same in both readings: %d; not the same: %s' % (cells, same, '; '.join(differ[:12]) or 'none'))
V = {}; prev = None; pj = None
for Y in range(1475, 1507):
    for m in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, m), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) != m or not (l[4].strip().isdigit() and l[5].strip().isdigit()): continue
            j = bp.jdn(Y, m, int(l[1])); v = int(l[4]) * 60 + int(l[5])
            if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
            V[j] = v; prev = v; pj = j
s = bp.jdn(1484, 1, 10) + math.floor(N * 583.92 + 0.2)
def Lc(sub, t):
    T = TAB[sub]; near = sorted(sorted(T, key=lambda g: abs(g - t))[:4]); v = 0.0
    for i, gi in enumerate(near):
        w = 1.0
        for j2, gj in enumerate(near):
            if i != j2: w *= (t - gj) / float(gi - gj)
        v += w * T[gi]
    return v
ok = lambda g: g in TAB[SA] and g in TAB[SB] and s + g in V
pairs = lambda days: [(a, b) for a, b in zip(days, days[1:]) if ok(a) and ok(b)]
tens = pairs(list(range(0, 191, 10))) + pairs(list(range(390, 561, 10))); fives = pairs(list(range(190, 391, 5)))
alm = lambda a, b: V[s + b] - V[s + a]
def res(f, d, P):
    return [alm(a, b) - ((1 - f) * (Lc(SA, b + d) - Lc(SA, a + d)) + f * (Lc(SB, b + d) - Lc(SB, a + d))) for a, b in P]
allp = tens + fives; best = min((sum(abs(x) for x in res(fi / 20.0, di / 20.0, allp)), fi / 20.0, di / 20.0) for fi in range(0, 21) for di in range(-60, 61)); f, d = best[1], best[2]
rt, rf = res(f, d, tens), res(f, d, fives); r0 = min((sum(abs(x) for x in res(fi / 20.0, 0.0, allp)), fi / 20.0) for fi in range(0, 21))
print('round %d, from JDN %d: ten-day advances compared: %d of 36; five-day advances compared: %d of 40' % (N, s, len(tens), len(fives)))
print('the fraction and the shift that fit best: f = %.2f, d = %+.2f days (sum of differences %.1f minutes over %d advances; with no shift, at its best fraction %.2f: %.1f)' % (f, d, best[0], len(allp), r0[1], r0[0]))
print('tens, almanac less table: %s' % ' '.join('%+.1f' % x for x in rt)); print('tens within one minute: %d of %d; within two: %d' % (sum(abs(x) <= 1.0 for x in rt), len(rt), sum(abs(x) <= 2.0 for x in rt)))
print('fives, almanac less table: %s' % ' '.join('%+.1f' % x for x in rf)); print('fives within one minute: %d of %d; within two: %d' % (sum(abs(x) <= 1.0 for x in rf), len(rf), sum(abs(x) <= 2.0 for x in rf)))
json.dump({'round': N, 'begins_jdn': s, 'cells': cells, 'same': same, 'differ': differ, 'f': f, 'd': d, 'sum_best': best[0], 'sum_no_shift': r0[0], 'tens': [[a, b, round(x, 2)] for (a, b), x in zip(tens, rt)], 'fives': [[a, b, round(x, 2)] for (a, b), x in zip(fives, rf)]}, open(OUT, 'w'), indent=1); print('VENUS NUMBERS 2 DONE')
