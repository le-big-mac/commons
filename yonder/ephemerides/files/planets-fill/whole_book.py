"""agent3, 7 Dec 2026.  Mars and Venus through every year of the book that is read whole, as ONE run of days for each
planet (the readers' reports of all the years named on the command line, stitched; a year not read leaves a gap).
VENUS.  The rule to be tried: Venus's count of tens is begun afresh with each of its rounds, round n beginning on the
day J0 + floor(n * 583.92 + 0.2), where J0 is 10 January 1484 (the first straight stretch at the place ending in 8);
the place of round n is that day's Julian day number modulo ten.  (The two numbers 583.92 and 0.2 fit the ten
beginnings read off the twelve years known when this was written: 0, 584, 1168, 1751, 2335, 2919, 3503, 4087, 4671
and 5255 days after J0.)  For each round that has at least six ten-day stretches read at every place, the program
counts, for each of the ten places, the ten-day stretches that lie wholly inside the round and pass the straight
test of count_planets.py (its function `kind`, from that file's own text), and names the place with the most; a tie
for the most is no place.  A round "comes" if that place is the rule's.
MARS.  Its place by the straight test in each year (count_planets.py's figures, read from count-YEAR.json), and for
each run of days on which Mars goes backward (five days or more, as in kinds_years.py; a fall of more than half a
degree in a day is an odd cell and no turn) whose hundred and forty days before it are read: the ten-day stretches
from the place ending in 3 before the first backward day, with their kinds by kinds_years.py's rules (its function
kind_of, from that file's own text); the FIRST BREAK is, going forward from 140 days before the first backward day,
the first stretch that is sorted or of many values (a stretch that is spread, all alike, with one odd minute, or
"other" is passed over); the days from that stretch's first day to the first backward day are printed, and how many
spread stretches follow it before the loop.  A loop before which the first stretch of the 140 days is already sorted
or of many values, or before which no stretch is spread, has no first break to show and is set apart; so is one
with fewer than 131 of its 141 days read.
usage: whole_book.py OUT.json YEAR [YEAR ...]"""
import sys, io, re, json, math, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'
src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))
src2 = io.open(D + 'kinds_years.py', encoding='utf-8').read(); m2 = re.search(r'(?ms)^def kind_of\(st\):.*?(?=^for Y in)', src2); assert m2; exec(m2.group(0))
YEARS = sorted(int(a) for a in sys.argv[2:]); RAW = {'Mars': {}, 'Venus': {}}; LAB = {}
for Y in YEARS:
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) != mth: continue
            j = bp.jdn(Y, mth, int(l[1])); LAB[j] = '%d.%d.%d' % (int(l[1]), mth, Y)
            for p, a, b in (('Mars', l[2], l[3]), ('Venus', l[4], l[5])):
                if a.strip().isdigit() and b.strip().isdigit(): RAW[p][j] = int(a) * 60 + int(b)


def series(p):
    """one run of minutes; over a gap of unread days the run begins anew (only differences inside read spans are used)"""
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    return V


VV = series('Venus'); VM = series('Mars'); J0 = bp.jdn(1484, 1, 10); out = {'years': YEARS, 'venus_rounds': [], 'mars_years': {}, 'mars_loops': []}
lab = lambda j: LAB.get(j) or 'day %d' % j


def cal(j):
    """the day of the Julian calendar with that day number, as day.month.year (found by trying the years of the book and those just outside it)"""
    for y in range(1473, 1509):
        for mth in range(1, 13):
            d = j - bp.jdn(y, mth, 1) + 1
            if 1 <= d <= [31, 29 if y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][mth - 1]: return '%d.%d.%d' % (d, mth, y)
    return 'day %d' % j


# ---- Venus by rounds
first, last = bp.jdn(1475, 1, 1), bp.jdn(1506, 12, 31); n = -8
while J0 + math.floor(n * 583.92 + 0.2) <= last:
    s = J0 + math.floor(n * 583.92 + 0.2); e = J0 + math.floor((n + 1) * 583.92 + 0.2); n += 1
    if e <= first: continue
    cnt = [[0, 0] for k in range(10)]
    for a0 in range(max(s, first), min(e, last) - 9):
        if all(a0 + k in VV for k in range(11)) and a0 + 10 <= e: cnt[a0 % 10][1] += 1; cnt[a0 % 10][0] += kind(VV, a0, 10)
    enough = min(c[1] for c in cnt) >= 6; top = max(c[0] for c in cnt); best = [k for k in range(10) if cnt[k][0] == top]; place = best[0] if (enough and len(best) == 1 and top > 0) else None
    r = {'round': n - 1, 'begins': cal(s), 'begins_jdn': s, 'rule_place': s % 10, 'stretches_read_at_each_place_at_least': min(c[1] for c in cnt), 'straight_by_place': [c[0] for c in cnt], 'place_with_the_most': place, 'comes': (place == s % 10) if enough else None}
    out['venus_rounds'].append(r)
    if enough: print('Venus, round %3d from %s (the rule: place %d): straight stretches by place 0 to 9: %s; the most at %s: %s' % (r['round'], cal(s), s % 10, ' '.join(str(c[0]) for c in cnt), 'no one place' if place is None else 'place %d' % place, 'COMES' if r['comes'] else 'does not come'))
    else: print('Venus, round %3d from %s (the rule: place %d): not read (fewer than six stretches at some place)' % (r['round'], cal(s), s % 10))
# ---- Mars by years
for Y in YEARS:
    c = json.load(open(D + 'count-%d.json' % Y))['planets']['Mars']['by_day_count']['10']; bo = [a for a, b in c['by_offset']]; out['mars_years'][str(Y)] = {'straight_by_place': bo, 'best_place_by_the_straight_test': c['best_offset'], 'stands_out': c['stands_out']}
# ---- Mars's loops and the first break before each
js = sorted(VM); back = [j for j in js if j + 1 in VM and VM[j + 1] < VM[j] and abs(VM[j + 1] - VM[j]) <= 30]; spans = []
for j in back:
    if spans and j - spans[-1][1] <= 3: spans[-1][1] = j
    else: spans.append([j, j])
spans = [s for s in spans if s[1] - s[0] >= 5]
for fb, lb in spans:
    readn = sum(1 for j in range(fb - 140, fb + 1) if j in VM)
    if readn < 131: out['mars_loops'].append({'first_backward_day': lab(fb), 'read_before': False}); print('Mars goes backward from %s: of the 141 days up to it only %d are read' % (lab(fb), readn)); continue
    rows = []
    for a0 in range(fb - 140, fb - 9):
        if a0 % 10 != 3 or not all(a0 + k in VM for k in range(11)): continue
        st = [VM[a0 + k + 1] - VM[a0 + k] for k in range(10)]; rows.append((a0, kind_of(st)))
    plain = ('spread', 'alike', 'one-odd'); brk = None; state = 'ok'
    if not rows or not any(k == 'spread' for a0, k in rows): state = 'no spread stretch in the 140 days before'
    elif rows[0][1] in ('sorted', 'many'): state = 'not spread at the beginning of the 140 days'
    else:
        for a0, k in rows:
            if k in ('sorted', 'many'): brk = a0; break
        if brk is None: state = 'spread up to the loop'
    after = sum(1 for a1, k1 in rows if brk is not None and a1 > brk and k1 == 'spread')
    out['mars_loops'].append({'first_backward_day': lab(fb), 'read_before': True, 'kinds_before': [[lab(a0), k] for a0, k in rows], 'state': state, 'first_break': None if brk is None else lab(brk), 'days_before': None if brk is None else fb - brk, 'spread_stretches_after_the_break': after})
    print('Mars goes backward from %s: kinds of the stretches before: %s; %s' % (lab(fb), ' '.join(k[:2] for a0, k in rows), state if brk is None else 'first break %s, %d days before (%d spread stretches after it)' % (lab(brk), fb - brk, after)))
json.dump(out, io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('WHOLE BOOK DONE')
