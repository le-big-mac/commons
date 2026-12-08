"""agent3, 8 Dec 2026.  The counts of the referee's fifty-second look made again, before its words go into the page
(report-reader-52.md, findings 1 to 4).
 A  The Sun, the row numbered 4 in 1486 to 1505: of the stretches that the table of dealing gives, how many are not
    on the plain line (the fraction cut off on all nine days or raised on all nine), and in those, on which days
    the table's place differs from the plain line's and by how much; the same for 1492's row.
 B  The table itself: for each odd part from 1 to 9 and each of its two patterns, the day and the amount by which
    it differs from the plain line (raised for the pattern of a slowing Sun, cut off for a quickening one).
 C  The planets (Saturn, Jupiter, Mars, Venus), the stretches of 1485 to 1506 that rounding_rule_look.py counts
    (its own setting-up is run here, and its count of stretches and of the plainer RULE must come out again):
    all nine days as the Sun's table deals them, by the pattern proper to a quickening or slowing planet, and by
    either pattern.
 D  The nineteen later years of the Sun's row counted by stretches within the year (as the picture of two years
    counts 1492) and not by half-years: the squares lacking.
usage: after_52_counts.py OUT.json"""
import sys, io, json, math, importlib.util
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; out = {}
spec = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec); spec.loader.exec_module(dt)
src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); state, AL, jdn, radix = g['state'], g['AL'], g['jdn'], g['radix']
def dealt(C, s):          # which of the table's two patterns give all nine days (True: slowing; False: quickening)
    st = [C[s + q + 1] - C[s + q] for q in range(10)]; Dd = sum(st); cs = [sum(st[:q + 1]) for q in range(9)]
    return [w for w in (True, False) if all(sum(dt.deal(Dd, w)[:q + 1]) == cs[q] for q in range(9))]
# A
def sunA(years):
    n = whole = off = 0; where = {}
    for Y in years:
        d0 = int(math.floor(radix(Y)[0] + 0.5))
        for lo, hi in ((jdn(Y, 1, 1), d0), (d0, jdn(Y + 1, 1, 1))):
            for s in range(lo, hi - 9):
                if s % 10 != 4: continue
                k = state(s, 'rule')
                if k in '?e': continue
                n += 1; w = dealt(AL, s)
                if not w: continue
                whole += 1
                if k == '1': continue
                off += 1; v0, Dd = AL[s], AL[s + 10] - AL[s]
                for q in range(1, 10):
                    x = v0 + Fr(q * Dd, 10); plain = math.ceil(x) if w[0] else math.floor(x)
                    if AL[s + q] != plain: where[(q, AL[s + q] - plain)] = where.get((q, AL[s + q] - plain), 0) + 1
    return n, whole, off, where
n, whole, off, where = sunA(range(1486, 1506)); out['A'] = {'stretches': n, 'as the table deals': whole, 'of those not on the plain line': off, 'day and amount of the difference': dict(('day %d, %+d' % k, v) for k, v in sorted(where.items()))}
print('A  the Sun\'s row, 1486 to 1505: %d stretches; %d as the table deals; %d of those are not on the plain line; where they differ from it (day, amount: stretches): %s' % (n, whole, off, '; '.join('day %d, %+d: %d' % (k[0], k[1], v) for k, v in sorted(where.items()))))
# 1492's row by stretches within the year, as the picture counts
R2 = json.load(open(D + 'sun-rows-picture-2.json'))['1492']; R1 = json.load(open(D + 'sun-rows-picture.json'))['1492']; f92 = sum(1 for x, y in zip(R2['rows']['4'], R1['rows']['4']) if x == '1' and y != '1'); out['A']['1492: filled squares of its row that are not on the plain line'] = [f92, R2['rows']['4'].count('1')]
print('A  1492: %d of the %d filled squares of its row are not on the plain line' % (f92, R2['rows']['4'].count('1')))
# B
B = {}
for k in range(1, 10):
    for slowing in (True, False):
        st = dt.deal(600 + k, slowing); diffs = []
        for q in range(1, 10):
            x = Fr(q * (600 + k), 10); plain = math.ceil(x) if slowing else math.floor(x)
            if sum(st[:q]) != plain: diffs.append((q, sum(st[:q]) - plain))
        B['%d odd minutes, %s' % (k, 'raised' if slowing else 'cut off')] = diffs
out['B'] = B; print('B  the table against the plain line: ' + '; '.join('%s: %s' % (k, ', '.join('day %d %+d' % d for d in v) or 'the same') for k, v in B.items() if v))
print('B  odd parts for which the table is the plain line: raised %s; cut off %s' % ([k for k in range(1, 10) if not B['%d odd minutes, raised' % k]], [k for k in range(1, 10) if not B['%d odd minutes, cut off' % k]]))
# C
srcp = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = srcp.index('D = '); b = srcp.index("MODELS = ("); gp = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(srcp[a:b], gp); bp, RY, RAW = gp['bp'], gp['RY'], gp['RAW']; L = 10; RR = json.load(open(D + 'rounding-rule-look.json'))['by year']; C = {}
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    T = {'n': 0, 'RULE': 0, 'proper': 0, 'either': 0}
    for Y in range(1485, 1507):
        lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']
        for r, nxt in zip(rounds, rounds[1:] + [None]):
            s = r['first_noon_jdn']; end = nxt['first_noon_jdn'] if nxt else hi_y + 1
            while s + L <= min(end, hi_y):
                ok = s - L >= lo_y and s + 2 * L <= min(end, hi_y) and s not in seen and all(s + q in V for q in range(-L, 2 * L + 1)) and all(abs(V[s + q + 1] - V[s + q]) < 300 for q in range(-L, 2 * L))
                if ok:
                    seen.add(s); vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]
                    if (v1 - v0) % L and (va - v1) != (v0 - vb):
                        up = (va - v1) > (v0 - vb); T['n'] += 1
                        T['RULE'] += all((math.floor(v0 + Fr(j * (v1 - v0), L)) if up else math.ceil(v0 + Fr(j * (v1 - v0), L))) == V[s + j] for j in range(1, L)); w = dealt(V, s); T['proper'] += ((not up) in w); T['either'] += bool(w)
                s += L
    C[p] = T; print('C  %-8s %d stretches of 1485 to 1506; the plainer rule %d; as the Sun\'s table deals, by the proper pattern %d (%d in a hundred), by either pattern %d (%d in a hundred)' % (p + ':', T['n'], T['RULE'], T['proper'], round(100.0 * T['proper'] / T['n']), T['either'], round(100.0 * T['either'] / T['n'])))
tot = dict((k, sum(C[p][k] for p in C)) for k in ('n', 'RULE', 'proper', 'either')); C['all four'] = tot; out['C'] = C; assert tot['n'] == sum(RR[str(Y)]['n'] for Y in range(1485, 1507)) == 2512 and tot['RULE'] == sum(RR[str(Y)]['RULE'] for Y in range(1485, 1507)) == 1238
print('C  all four: %d stretches; the plainer rule %d (%d in a hundred); as the table deals, by the proper pattern %d (%d in a hundred), by either pattern %d (%d in a hundred)' % (tot['n'], tot['RULE'], round(100.0 * tot['RULE'] / tot['n']), tot['proper'], round(100.0 * tot['proper'] / tot['n']), tot['either'], round(100.0 * tot['either'] / tot['n'])))
# D
lack = {}
for Y in range(1486, 1506):
    if Y == 1495: continue
    S = [s for s in range(jdn(Y, 1, 1), jdn(Y, 12, 31) - 9) if s % 10 == 4 and state(s, 'rule') not in '?e']; lack[Y] = sum(1 for s in S if not dealt(AL, s))
srt = sorted(lack.values()); out['D'] = {'squares lacking in the row, by year': lack, 'years with none': srt.count(0), 'the two greatest': srt[-2:], 'the middle one': srt[len(srt) // 2], 'at most in seventeen': srt[16]}
print('D  by stretches within the year: squares lacking in the row: %s; none in %d years; the middle one %d; at most %d in seventeen; the two greatest %s' % (' '.join('%d:%d' % kv for kv in sorted(lack.items())), srt.count(0), srt[len(srt) // 2], srt[16], srt[-2:]))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 52 COUNTS DONE')
