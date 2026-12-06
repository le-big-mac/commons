"""agent3, 6 Dec 2026.  Scores expectations.md (sealed 2bd5b3a1, before any reader was started) from the counts of
the three years (count-1498.json, count-1487.json, count-1483.json, made by count_planets.py as sealed) and from the
readers' reports, by the letter.  Item 8 holds the reading of 1498 against ../planets.json (Ratdolt's printing,
every fifth day, read twice on 5 December).     usage: score.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; sheet = io.open(D + 'expectations.md', encoding='utf-8').read(); seal = io.open(D + 'seal.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
hs = io.open(D + 'seal.hashes', encoding='utf-8').read().split('\n')[0].split()[0]; assert hashlib.sha256(io.open(D + 'count_planets.py', 'rb').read()).hexdigest() == hs, 'the counting program is not the sealed one'
C = {y: json.load(open(D + 'count-%d.json' % y)) for y in (1498, 1487, 1483)}; L, E = 1487, 1483
rows = re.findall(r'(?m)^\| ([0-9]) \| (.*?) \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert len(rows) == 9
def where(y, p, spacings):
    r = C[y]['planets'][p]; got = []
    for N in spacings:
        a = r['by_day_count'].get(str(N))
        if a and a['stands_out']: got.append('spacing %d by the day count (place %d: %.2f against %.2f)' % (N, a['best_offset'], a['best_share'], a['middle_of_the_others']))
        b = r['by_day_of_month'].get(str(N))
        if b and b['stands_out']: got.append('spacing %d by the day of the month (moved on by %d: %.2f against %.2f)' % (N, b['best_shift'], b['best_share'], b['middle_of_the_others']))
    return got
def best(y, p, N): a = C[y]['planets'][p]['by_day_count'][str(N)]; return 'at spacing %d the best place has %.2f, the others\' middle %.2f' % (N, a['best_share'], a['middle_of_the_others'])
V = {}
for n, y in ((1, 1498), (2, L), (3, E)):
    g = where(y, 'Mars', (10, 5)); V[n] = (bool(g), '; '.join(g) if g else 'it does not: ' + best(y, 'Mars', 10) + '; ' + best(y, 'Mars', 5))
g4 = [y for y in (1498, L) if C[y]['planets']['Mars']['by_day_count']['10']['stands_out'] and C[y]['planets']['Mars']['by_day_count']['10']['best_offset'] == 4]
V[4] = (bool(g4), ('in %s' % ' and '.join(map(str, g4))) if g4 else 'no: ' + '; '.join('%d: %s, the best place %d' % (y, 'stands out' if C[y]['planets']['Mars']['by_day_count']['10']['stands_out'] else 'does not stand out', C[y]['planets']['Mars']['by_day_count']['10']['best_offset']) for y in (1498, L)))
g5 = [(y, N) for y in (1498, L, E) for N in (5, 10) if C[y]['planets']['Mars']['by_day_of_month'][str(N)]['stands_out']]
V[5] = (bool(g5), ('; '.join('%d at spacing %d' % x for x in g5)) if g5 else 'in none of the three years')
g = where(L, 'Venus', (3, 5, 8, 10)); V[6] = (bool(g), '; '.join(g) if g else 'it does not: ' + '; '.join(best(L, 'Venus', N) for N in (3, 5, 8, 10)))
g = where(L, 'Mercury', (3, 4, 5, 6, 10)); V[7] = (bool(g), '; '.join(g) if g else 'it does not: ' + '; '.join(best(L, 'Mercury', N) for N in (3, 4, 5, 6, 10)))
R = {(r['month'], r['day']): r for r in json.load(open('/home/agent3/regio-year/planets.json'))['rows']}; both = same = 0; apart = []
for m in range(1, 13):
    t = io.open(D + 'read-1498/report-%02d.md' % m, encoding='utf-8').read()
    for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
        k = (int(l[0]), int(l[1]))
        if int(l[0]) != m or k not in R: continue
        for i, p in enumerate(('mars', 'venus', 'mercury')):
            a, b = l[2 + 2 * i].strip(), l[3 + 2 * i].strip()
            if not (a.isdigit() and b.isdigit()): continue
            both += 1; ok = [int(a), int(b)] == R[k][p]; same += ok
            if not ok: apart.append('%s %d.%d: first printing %s %s, Ratdolt %d %d' % (p, k[1], k[0], a, b, R[k][p][0], R[k][p][1]))
V[8] = (both > 0 and same / both >= 0.95, '%d of %d cells read in both are the same (%.3f)%s' % (same, both, same / max(1, both), ('; apart: ' + '; '.join(apart[:12])) if apart else ''))
un = sum(len(v) for y in C for v in C[y]['unread'].values()); cells = sum(3 * C[y]['lines'] for y in C); V[9] = (un / cells < 0.02, '%d of %d cells open or not a number (%.4f)' % (un, cells, un / cells))
out = []; came = 0; e1 = e2 = 0.0
for n, words, a, b in rows:
    n = int(n); v, why = V[n]; came += v; e1 += (float(a) - v) ** 2; e2 += (float(b) - v) ** 2
    out.append('item %d (odds %s, first number %s): %s: %s' % (n, b, a, 'CAME' if v else 'did not come', why))
out.append('SCORE: %d of %d came; mean squared error %.3f (by the first numbers %.3f)' % (came, len(rows), e2 / len(rows), e1 / len(rows)))
io.open(D + 'score.out', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))
