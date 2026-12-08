"""agent3, 8 Dec 2026.  Counts for the eleventh essay after its checker's first report (check-1.md, findings 6, 13,
16), made by me before its figures go into the essay.  The Sun's row numbered 4 in the half-years of 1486 to 1505
(the 617 stretches of planets-fill/ramp/rule_vs_deal_look.py, whose setting-up is repeated here):
 A  days between that the table of dealing gives, by the better of its two patterns for each stretch; the missed
    days, in how many stretches they lie, how many of those miss one day and how many more, how many of the missed
    days are 1495's; stretches whole by the pattern proper to the half-year (the Sun slows from January to the
    June day and quickens after it); what independent days at the days' rate would give.
 B  stretches whole by the table only, by my plainer rule only, by both.
 C  a made-up column: the almanac's own places on the row's days, the days between dealt by the table (the
    half-year's pattern); read by my plainer rule (the fraction cut off on all nine days or raised on all nine).
usage: misses_count.py OUT.json"""
import sys, io, json, math, importlib.util
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); state, AL, jdn, radix = g['state'], g['AL'], g['jdn'], g['radix']; out = {}
spec = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec); spec.loader.exec_module(dt)
def given(C, s, w):
    st = [C[s + q + 1] - C[s + q] for q in range(10)]; Dd = sum(st); cs = [sum(st[:q + 1]) for q in range(9)]; return sum(1 for q in range(9) if sum(dt.deal(Dd, w)[:q + 1]) == cs[q])
S = []
for Y in range(1486, 1506):
    d0 = int(math.floor(radix(Y)[0] + 0.5))
    for slowing, lo, hi in ((True, jdn(Y, 1, 1), d0), (False, d0, jdn(Y + 1, 1, 1))):
        for s in range(lo, hi - 9):
            if s % 10 != 4 or state(s, 'rule') in '?e': continue
            S.append((s, Y, slowing))
best = [max(given(AL, s, True), given(AL, s, False)) for s, Y, w in S]; n = len(S); days = 9 * n; got = sum(best); miss = [9 - x for x in best if x < 9]
out['A'] = {'stretches': n, 'days between': days, 'days the table gives (better pattern)': got, 'missed days': days - got, 'stretches with a missed day': len(miss), 'of them missing one day': miss.count(1), 'missing two to five': sum(1 for m in miss if 2 <= m <= 5), 'missing more': sum(1 for m in miss if m > 5),
            'missed days in 1495': sum(9 - x for x, (s, Y, w) in zip(best, S) if Y == 1495), 'stretches of 1495': sum(1 for s, Y, w in S if Y == 1495), 'whole by the better pattern': best.count(9), 'whole by the pattern proper to the half-year': sum(1 for s, Y, w in S if given(AL, s, w) == 9),
            'days in a hundred': round(100.0 * got / days), 'stretches in a hundred that independent days at that rate would make whole': round(100 * (got / float(days)) ** 9)}
A = out['A']; print('A  %d stretches, %d days between; the table gives %d (%d in a hundred); %d missed days in %d stretches (%d miss one day, %d two to five, %d more); %d of the missed days are in 1495\'s %d stretches; whole by the better pattern %d, by the half-year\'s own %d; independent days at that rate would make %d stretches in a hundred whole' % (n, days, got, A['days in a hundred'], days - got, len(miss), miss.count(1), A['missing two to five'], A['missing more'], A['missed days in 1495'], A['stretches of 1495'], A['whole by the better pattern'], A['whole by the pattern proper to the half-year'], A['stretches in a hundred that independent days at that rate would make whole']))
rule = [state(s, 'rule') == '1' for s, Y, w in S]; deal = [x == 9 for x in best]; out['B'] = {'by both': sum(1 for r, d in zip(rule, deal) if r and d), 'by the table only': sum(1 for r, d in zip(rule, deal) if d and not r), 'by my rule only': sum(1 for r, d in zip(rule, deal) if r and not d), 'by my rule': sum(rule), 'by the table': sum(deal)}
print('B  whole by both %d; by the table only %d; by my rule only %d (my rule %d, the table %d)' % (out['B']['by both'], out['B']['by the table only'], out['B']['by my rule only'], sum(rule), sum(deal)))
M = dict(AL)
for s, Y, w in S:
    st = dt.deal(AL[s + 10] - AL[s], w)
    for q in range(1, 10): M[s + q] = AL[s] + sum(st[:q])
g2 = dict(g); g2['AL'] = M; exec("def state2(s):\n    v0, v1 = AL[s], AL[s + 10]; Dd = v1 - v0\n    from fractions import Fraction as Fr\n    import math\n    X = [v0 + Fr(q * Dd, 10) for q in range(1, 10)]; got = [AL[s + q] for q in range(1, 10)]\n    return got == [math.floor(x) for x in X] or got == [math.ceil(x) for x in X]", g2); r2 = [g2['state2'](s) for s, Y, w in S]
out['C'] = {'stretches of the made-up column': n, 'whole by my plainer rule': sum(r2), 'not whole': n - sum(r2), 'in a hundred not whole': round(100.0 * (n - sum(r2)) / n)}
print('C  a made-up column dealt by the table on the row\'s days: my plainer rule calls %d of its %d stretches whole and %d not (%d in a hundred)' % (sum(r2), n, n - sum(r2), out['C']['in a hundred not whole']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MISSES COUNT DONE')
