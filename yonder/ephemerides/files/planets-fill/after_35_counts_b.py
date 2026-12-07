"""agent3, 7 Dec 2026.  My own count behind the referee's reading of Mars in 1506 (reader-32/report-reader-35.md,
finding 8; "a reading, not a count"), and of two small sums in its findings 6 and 8.
 (a) By chapter 14's round of Mars (779 days 22 hours 23 minutes) each round's table begins 1 hour 37 minutes
     earlier against the tens of a count of days that runs on (chapter 25's figure for Mars).  The rounds that begin
     in the book's years by modern mean elements (argument-zero.json): how much the hours before noon grow from the
     first of them to the last, and so how small they must have been at the first for the place to stay.
 (b) Where the evenly filled ten-day stretches of Mars stand in 1505 and 1506 at the old place (Julian day number
     ending in 3) and at the new (ending in 2): the last at the old place before the loop, the first at the new
     after it, and whether 1 January 1506 lies between.
usage: after_35_counts_b.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; out = {}
src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))
# (a)
AZ = json.load(open(D + 'argument-zero.json'))['Mars']; inbook = [r for r in AZ if bp.jdn(1475, 1, 1) <= r[0] <= bp.jdn(1506, 12, 31)]
back_h, back_m = 24 * 60 - (22 * 60 + 23), None; assert back_h == 97          # 1 hour 37 minutes
step = back_h / 1440.0; grow = (len(inbook) - 1) * step
out['mars'] = {'rounds_beginning_in_the_book': len(inbook), 'first': inbook[0][1], 'last': inbook[-1][1], 'hours_fall_back_a_round_minutes': back_h, 'growth_first_to_last_days': round(grow, 3), 'hours_at_the_first_at_most_days': round(1 - grow, 3)}
print('Mars: %d rounds begin in the book\'s years by modern mean elements (%s to %s); by chapter 14\'s round each begins 1 hour 37 minutes (%.4f of a day) earlier against the tens; from the first to the last the hours before noon grow by %.3f of a day, so for the place to stay they stood at %.3f of a day or less at the first and at %.3f or more at the last' % (len(inbook), inbook[0][1], inbook[-1][1], step, grow, 1 - grow, grow))
assert 24 * 60 - (22 * 60 + 14) == 106 and 4 * 106 == 7 * 60 + 4          # Venus: 1 hour 46 minutes is what 22 hours 14 minutes want of a day; four times that is 7 hours 4 minutes
print('Venus: 1 hour 46 minutes is what 22 hours 14 minutes want of a day; four times that is 7 hours 4 minutes, %.3f of a day' % (4 * 106 / 1440.0))
# (b)
RAW = {}
for Y in (1505, 1506):
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) == mth and l[2].strip().isdigit() and l[3].strip().isdigit(): RAW[bp.jdn(Y, mth, int(l[1]))] = int(l[2]) * 60 + int(l[3])
V = {}; prev = None
for j in sorted(RAW):
    v = RAW[j]
    if prev is not None: v += 1800 * round((prev - v) / 1800.0)
    V[j] = v; prev = v


def date(j):
    for Y in (1505, 1506):
        for mth in range(1, 13):
            for d in range(1, 32):
                if bp.jdn(Y, mth, d) == j: return '%d.%d.%d' % (d, mth, Y)
    raise ValueError(j)


j0, j1, ny = bp.jdn(1505, 1, 1), bp.jdn(1506, 12, 31), bp.jdn(1506, 1, 1); st = {}
for e in (3, 2):
    st[e] = [a for a in range(j0 - j0 % 10 + e, j1 - 9, 10) if a >= j0 and all(x in V for x in range(a, a + 11)) and kind(V, a, 10)]
back = sorted(j for j in V if j + 1 in V and V[j + 1] < V[j]); loop = [j for j in back if j >= bp.jdn(1505, 7, 1)]; assert loop
old_before = [a for a in st[3] if a + 10 <= loop[0]]; new_after = [a for a in st[2] if a >= loop[-1]]; old_after = [a for a in st[3] if a >= loop[-1]]; new_before = [a for a in st[2] if a + 10 <= loop[0]]
last_old, first_new = max(old_before), min(new_after)
out['where'] = {'backward_first': date(loop[0]), 'backward_last': date(loop[-1] + 1), 'last_old_place_stretch_before_ends': date(last_old + 10), 'first_new_place_stretch_after_begins': date(first_new), 'new_year_between': bool(last_old + 10 < ny < first_new), 'days_between': first_new - (last_old + 10),
                'old_place_before': len(old_before), 'new_place_before': len(new_before), 'old_place_after': len(old_after), 'new_place_after': len(new_after)}
print('Mars goes backward from %s to %s.  Before that, in 1505: %d evenly filled stretches at the old place and %d at the new; the last at the old place ends on %s.  After it: %d at the new place and %d at the old; the first at the new begins on %s.  Between the two lie %d days, and 1 January 1506 is among them: %s' % (date(loop[0]), date(loop[-1] + 1), len(old_before), len(new_before), date(last_old + 10), len(new_after), len(old_after), date(first_new), first_new - (last_old + 10), 'yes' if last_old + 10 < ny < first_new else 'NO'))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 35 COUNTS B DONE')
