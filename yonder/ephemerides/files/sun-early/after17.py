"""agent3, 6 Dec 2026.  After the referee's seventeenth look: its counts made again by a program of mine.
 (1) STRAIGHT, COUNTED CLEANLY.  The whole column joined (stretches across New Year count; a stretch belongs to the
     year of its first day).  A stretch of ten days is straight if its nine days between are the first day's place
     plus the whole part of (j D / 10 + t) for ONE t that has room (lo < hi: an open range of t fits), or if every
     fraction is counted up, a whole share too (t = 1), or every fraction is thrown away, a whole share too (t just
     under 0): the dealing table's two habits.  straight_look.py had also passed a stretch that fits no single t and
     lies on the edge between two (lo = hi).  By year and by the ten endings of the Julian day number; summed for
     1475 to 1484, 1485, 1486 to 1506 (and without 1495), 1495; 1506 before and from the stretch of 24 April.
 (2) THE CARRIED YEARS: the printed Sun of 1481 to 1484 less that of 1477 to 1480 on the same date (29 February left
     out): how many dates have each value.
 (3) WHICH EARLY YEARS HANG TOGETHER: from cycle.json (changes of the same-date difference through the year, the
     book's and two rounded circles'), the fifteen pairs among 1477, 1478, 1480, 1481, 1482, 1484; the pairs of
     1479 and of 1483 with those six; 1479 with 1483; the pairs of 1475 and of 1476 with every other year.
 (5) OTHER SPACINGS: stretches of N days, N from 4 to 20, at every place at which they can begin (the Julian day
     number modulo N), counted cleanly as in (1): for 1475 to 1484 together and, to show what the look can see, for
     1486 to 1494 together: the share of straight stretches at the best place and over all places.
 (4) 1485 by quarters, with either pattern (quarters.json), and the rule's share in the twenty years from 1486
     without 1495 as year_whole.py counts it (page-sun-column.json).
usage: after17.py OUT.json"""
import sys, io, json, math, collections
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; jdn = bp.jdn
S = '/home/agent3/regio-year/sun-early/'; YEARS = list(range(1475, 1507)); D = {y: load(y) for y in YEARS}; V = {}; out = {}
for y in YEARS:
    for (m, d), v in D[y].items(): V[jdn(y, m, d)] = v[0]
J1 = {y: jdn(y, 1, 1) for y in YEARS + [1507]}; year_of = lambda j: max(y for y in YEARS if J1[y] <= j)


def kind(a0, N=10):
    """'room' (an open range of t), 'up' (every fraction counted up, whole shares too), 'away' (every fraction thrown away, whole shares too), 'edge' (lo = hi and neither habit), or None (not straight).  A stretch whose N days' motion is a whole number of N minutes has no fractions and can only be 'room'."""
    Dd = V[a0 + N] - V[a0]; c = [V[a0 + j] - V[a0] for j in range(1, N)]; lo, hi = 0.0, 1.0
    for j in range(1, N): lo = max(lo, c[j - 1] - j * Dd / float(N)); hi = min(hi, c[j - 1] + 1 - j * Dd / float(N))
    if lo < hi - 1e-9: return 'room'
    if Dd % N and all(c[j - 1] == (j * Dd) // N + 1 for j in range(1, N)): return 'up'
    if Dd % N and all(c[j - 1] == -((-j * Dd) // N) - 1 for j in range(1, N)): return 'away'
    return 'edge' if lo <= hi + 1e-9 else None


BY = {y: [[0, 0, 0] for e in range(10)] for y in YEARS}          # clean straight, stretches, the old test's straight
SPLIT = {'before': {4: [0, 0], 9: [0, 0]}, 'from': {4: [0, 0], 9: [0, 0]}}; cut = jdn(1506, 4, 24); kinds = collections.Counter()
for a0 in sorted(V):
    if not all(a0 + k in V for k in range(11)): continue
    y = year_of(a0); e = a0 % 10; k = kind(a0); BY[y][e][1] += 1; BY[y][e][0] += k in ('room', 'up', 'away'); BY[y][e][2] += k is not None
    if y >= 1486 and e == 4: kinds[k] += 1
    if y == 1506 and e in (4, 9): s = SPLIT['before' if a0 < cut else 'from'][e]; s[1] += 1; s[0] += k in ('room', 'up', 'away')
out['straight_by_year'] = {str(y): BY[y] for y in YEARS}; out['kinds_tenth_days_1486_1506'] = {str(k): v for k, v in kinds.items()}; out['y1506'] = {a: {str(e): v for e, v in b.items()} for a, b in SPLIT.items()}
G = {'1475 to 1484': list(range(1475, 1485)), '1485': [1485], '1486 to 1506': list(range(1486, 1507)), '1486 to 1506 without 1495': [y for y in range(1486, 1507) if y != 1495], '1495': [1495]}; out['straight_groups'] = {}
for nm, ys in G.items():
    o = {'tenth': sum(BY[y][4][0] for y in ys), 'tenth_of': sum(BY[y][4][1] for y in ys), 'tenth_old_test': sum(BY[y][4][2] for y in ys), 'five_later': sum(BY[y][9][0] for y in ys), 'five_later_of': sum(BY[y][9][1] for y in ys), 'five_later_old_test': sum(BY[y][9][2] for y in ys)}
    o['others'] = [sum(BY[y][e][0] for y in ys) for e in range(10) if e != 4]; o['others_of'] = [sum(BY[y][e][1] for y in ys) for e in range(10) if e != 4]
    o['peak_at_4'] = sum(1 for y in ys if all(BY[y][4][0] * BY[y][e][1] > BY[y][e][0] * BY[y][4][1] for e in range(10) if e != 4)); o['years'] = len(ys); o['tenth_lo'] = min(BY[y][4][0] for y in ys); o['tenth_hi'] = max(BY[y][4][0] for y in ys); o['not_peak'] = [y for y in ys if not all(BY[y][4][0] * BY[y][e][1] > BY[y][e][0] * BY[y][4][1] for e in range(10) if e != 4)]
    out['straight_groups'][nm] = o
    print('%s: straight, counted cleanly: from the tenth days %d of %d (the old test: %d); five days later %d of %d (the old test: %d); from the other nine starting days %d to %d; by year from the tenth days %d to %d; the tenth days the straightest of the ten in %d of %d years (not in: %s)' % (nm, o['tenth'], o['tenth_of'], o['tenth_old_test'], o['five_later'], o['five_later_of'], o['five_later_old_test'], min(o['others']), max(o['others']), o['tenth_lo'], o['tenth_hi'], o['peak_at_4'], o['years'], ' '.join(map(str, o['not_peak'])) or 'none'))
print('the kinds among the stretches from the tenth days of 1486 to 1506: ' + '; '.join('%s: %d' % (k, v) for k, v in sorted(kinds.items(), key=lambda x: str(x[0]))))
print('1506: before the stretch of 24 April, from the usual days %d of %d and from days five later %d of %d; from it on, %d of %d and %d of %d' % tuple(SPLIT['before'][4] + SPLIT['before'][9] + SPLIT['from'][4] + SPLIT['from'][9]))
# (2) the carried years
out['carried'] = {}
for a, b in ((1477, 1481), (1478, 1482), (1479, 1483), (1480, 1484)):
    cnt = collections.Counter()
    for k in D[a]:
        if k in D[b] and k != (2, 29): cnt[D[b][k][0] - D[a][k][0] - (jdn(b, k[0], k[1]) - jdn(a, k[0], k[1])) * 0] += 1
    base = collections.Counter(); 
    for k in D[a]:
        if k in D[b] and k != (2, 29): v = (D[b][k][0] - D[a][k][0]) % 21600; base[v - 21600 if v > 10800 else v] += 1
    out['carried']['%d-%d' % (a, b)] = {str(k): v for k, v in sorted(base.items())}; print('%d less %d on the same date: ' % (b, a) + '; '.join('%+d on %d' % (k, v) for k, v in sorted(base.items())) + '  (%d dates)' % sum(base.values()))
# (3) which years hang together
C = json.load(open(S + 'cycle.json')); pr = lambda a, b: C['%d-%d' % (min(a, b), max(a, b))]; SIX = [1477, 1478, 1480, 1481, 1482, 1484]
six = [pr(a, b) for i, a in enumerate(SIX) for b in SIX[i + 1:]]; odd = [pr(a, b) for a in (1479, 1483) for b in SIX]; first = {y: [pr(y, b) for b in range(1475, 1485) if b != y] for y in (1475, 1476)}
out['family'] = {'six_pairs': len(six), 'six_lo': min(p['changes'] for p in six), 'six_hi': max(p['changes'] for p in six), 'six_circle_lo': min(p['circle_changes'] for p in six), 'six_circle_hi': max(p['circle_changes'] for p in six), 'odd_pairs': len(odd), 'odd_lo': min(p['changes'] for p in odd), 'odd_hi': max(p['changes'] for p in odd), 'odd_circle_lo': min(p['circle_changes'] for p in odd), 'odd_circle_hi': max(p['circle_changes'] for p in odd),
                 '1479-1483': pr(1479, 1483)['changes'], '1478-1481': pr(1478, 1481)['changes'], '1478-1481_share': pr(1478, 1481)['commonest_share'], '1478-1481_dates': pr(1478, 1481)['dates'], '1475_lo': min(p['changes'] for p in first[1475]), '1475_hi': max(p['changes'] for p in first[1475]), '1476_lo': min(p['changes'] for p in first[1476]), '1476_hi': max(p['changes'] for p in first[1476])}
f = out['family']; print('the six years 1477, 1478, 1480, 1481, 1482, 1484: their %d pairs change value %d to %d times a year (two rounded circles: %d to %d); 1479 and 1483 with those six, %d pairs: %d to %d (circles %d to %d); 1479 with 1483: %d; 1481 less 1478: %d changes, the commonest value on %d of %d dates; 1475 with the other nine: %d to %d; 1476: %d to %d' % (
    f['six_pairs'], f['six_lo'], f['six_hi'], f['six_circle_lo'], f['six_circle_hi'], f['odd_pairs'], f['odd_lo'], f['odd_hi'], f['odd_circle_lo'], f['odd_circle_hi'], f['1479-1483'], f['1478-1481'], round(f['1478-1481_share'] * f['1478-1481_dates']), f['1478-1481_dates'], f['1475_lo'], f['1475_hi'], f['1476_lo'], f['1476_hi']))
# (5) other spacings
out['spacings'] = {}
for nm, y0, y1 in (('1475 to 1484', 1475, 1484), ('1486 to 1494', 1486, 1494)):
    row = {}; ja, jb = J1[y0], J1[y1 + 1]
    for N in range(4, 21):
        sh = []
        for e in range(N):
            st = [a0 for a0 in range(ja, jb) if a0 % N == e and all(a0 + k in V for k in range(N + 1))]; sh.append(sum(kind(a0, N) in ('room', 'up', 'away') for a0 in st) / max(1, len(st)))
        row[str(N)] = {'best': max(sh), 'all': sum(sh) / len(sh), 'ratio': max(sh) / (sum(sh) / len(sh))}
    out['spacings'][nm] = row; top = max(row, key=lambda n: row[n]['ratio'])
    print('%s, stretches of N days, the share straight at the best place / over all places: ' % nm + ' '.join('%s:%.2f/%.2f' % (n, row[n]['best'], row[n]['all']) for n in row) + '; the best place stands furthest above the rest at N = %s (%.2f times)' % (top, row[top]['ratio']))
# (4) 1485 by quarters; the rule in the twenty years
Q = json.load(open(S + 'quarters.json'))['1485']; out['q1485'] = [[Q[str(k)][2], Q[str(k)][0]] for k in range(4)]; P = json.load(open(S + 'page-sun-column.json'))['groups']['1486 to 1506 without 1495']; out['rule_twenty'] = {'ruled': P['ruled'], 'either': P['either'], 'days': P['days']}
print('1485 by quarters, either pattern: ' + '; '.join('%d of %d (%.2f)' % (a, b, a / b) for a, b in out['q1485'])); print('the twenty years from 1486 without 1495: by the rule %d of %d (%.3f); either way %d (%.3f)' % (P['ruled'], P['days'], P['ruled'] / P['days'], P['either'], P['either'] / P['days']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
