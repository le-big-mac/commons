"""agent3, 4 Dec 2026.  Recomputes by program what the reader's second look summed by hand: the birds against the
cold by span, the winters' own foot, the hours watched against the cold, the cold against the beech, and which
birds hold against the beech on both sides of the change.     usage: after_second_look.py   (run with -I)"""
import json, math
J = json.load(open('series-all.json')); Y = J['winters']; B = J['birds']; WT = json.load(open('winter-temperature.json')); T = dict(zip(WT['winters'], WT['mean_of_three_regions_F']))
S = json.load(open('seed-series.json'))['series']; C2 = json.load(open('feeder-counts-2.json')); E = {w: v for w, v in zip(C2['winters'], C2['effort_mean']) if v}
st = {w: T[w] - (T[w - 1] + T[w + 1]) / 2 for w in T if w - 1 in T and w + 1 in T}; ag = lambda b: {w: v for w, v in zip(Y, B[b]['against_neighbours']) if v is not None}
def r(u, v, ys):
    a = [u[y] for y in ys]; b = [v[y] for y in ys]; ma, mb = sum(a) / len(a), sum(b) / len(b); return sum((p - ma) * (q - mb) for p, q in zip(a, b)) / math.sqrt(sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b))
for b in ('northern cardinal', 'red-bellied woodpecker', 'european starling', 'dark-eyed junco', 'american tree sparrow', 'mourning dove', 'blue jay'):
    print('%-24s against the temperature: 1989-2011 %+.2f | 2012-2022 %+.2f | whole %+.2f' % (b, r(ag(b), st, range(1989, 2012)), r(ag(b), st, range(2012, 2023)), r(ag(b), st, range(1989, 2023))))
cold_even = lambda w: (st[w] < 0) == (w % 2 == 0); on_even = lambda b, w: (ag(b)[w] > 0) == (w % 2 == 0)
print('cold on the even foot: 1996-2011 %d of 16 (%s); 2012-2022 %d of 11 (%s); 1993-1995: %s' % (sum(cold_even(w) for w in range(1996, 2012)), ''.join('C' if cold_even(w) else '.' for w in range(1996, 2012)), sum(cold_even(w) for w in range(2012, 2023)), ''.join('C' if cold_even(w) else '.' for w in range(2012, 2023)), ''.join('C' if cold_even(w) else '.' for w in range(1993, 1996))))
odd = [w for w in range(2012, 2023) if not cold_even(w)]; print('winters since 2012 with the cold on the odd foot:', odd)
for b in ('northern cardinal', 'red-bellied woodpecker', 'dark-eyed junco', 'european starling'): print('   %-24s on the even foot in %d of these %d; on the cold\'s foot in %d' % (b, sum(on_even(b, w) for w in odd), len(odd), sum(not on_even(b, w) for w in odd)))
print('winter 2013: %.1f degrees, %.1f colder than its neighbours; the coldest of 1988 to 2022: %d' % (T[2013], -st[2013], min(range(1988, 2023), key=lambda w: T[w])))
print('2006 and 2007 stand against their neighbours by %.3f and %.3f of a degree' % (st[2006], st[2007]))
se = {w: math.log(E[w]) - (math.log(E[w - 1]) + math.log(E[w + 1])) / 2 for w in E if w - 1 in E and w + 1 in E}; ys = [w for w in sorted(se) if w in st and 1995 <= w <= 2022]
print('hours watched against the temperature, %d to %d (%d winters): %+.2f' % (ys[0], ys[-1], len(ys), r(se, st, ys)))
x = dict(zip(S['beech']['years'], S['beech']['mean'])); tb = {y: x[y] - (x[y - 1] + x[y + 1]) / 2 for y in x if y - 1 in x and y + 1 in x}
print('the temperature against the beech crop of the autumn before: 1994-2007 %+.2f | 2008-2015 %+.2f' % (r(st, tb, range(1994, 2008)), r(st, tb, range(2008, 2016))))
both = [b for b in B if r(ag(b), tb, range(1994, 2008)) < -0.3 and r(ag(b), tb, range(2008, 2016)) < -0.3]; print('birds below -0.3 against the beech on both sides (%d): %s' % (len(both), ', '.join('%s %+.2f %+.2f' % (b, r(ag(b), tb, range(1994, 2008)), r(ag(b), tb, range(2008, 2016))) for b in both)))
seven = ['american tree sparrow', 'northern cardinal', 'european starling', 'red-bellied woodpecker', 'dark-eyed junco', 'mourning dove', 'blue jay']; print('the seven with the beech to 2007:', ', '.join('%s %+.2f' % (b, r(ag(b), tb, range(1994, 2008))) for b in seven))
print('cardinal and starling on the odd foot 1993-1995:', [(w, on_even('northern cardinal', w), on_even('european starling', w), cold_even(w)) for w in (1993, 1994, 1995, 1996)])
