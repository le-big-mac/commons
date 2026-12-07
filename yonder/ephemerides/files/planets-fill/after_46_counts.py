"""agent3, 7 Dec 2026.  The figures of the referee's forty-sixth report made again before they are used: for each
calendar year 1475 to 1485, the ten-day stretches of the almanac's Sun (odd minutes over) begun on the tenth days
of the round's count, in the part of the year to its June day (the round begun the June before; for 1475 the count
that stands a day later than the table's noon of June 1474, and the table's own) and in the part after it (the
round begun that June): how many are whole by the nearest minute, an exact half cut off; the same begun five days
off; where the whole stretches of the round of June 1476 lie; the table's hours after noon for each year 1474 to
1485 and the first noon after against the nearest.  A stretch is put to the half-year in which it begins; a
second count leaves out stretches that cross the New Year or the June day.     usage: after_46_counts.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, VA, jdn = g['radix'], g['V'], g['jdn']; out = {}
AL = {}; prev = None
for j in sorted(VA):
    v = VA[j]
    if prev is not None and j - prev[0] <= 3: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    AL[j] = v; prev = (j, v)
def near(x): return math.ceil(x - Fr(1, 2))
def whole(s): return all(AL[s + j] == near(AL[s] + Fr(j * (AL[s + 10] - AL[s]), 10)) for j in range(1, 10))
def starts(lo, hi, d0, off, inside):          # stretches that begin in [lo, hi); inside: they must also end by hi
    return [s for s in range(lo, hi) if (s - d0) % 10 == off and all(s + q in AL for q in range(11)) and (AL[s + 10] - AL[s]) % 10 != 0 and (not inside or s + 10 <= hi)]
def cnt(S): return [sum(whole(s) for s in S), len(S)]
d0 = dict((Y, int(math.floor(radix(Y)[0] + 0.5))) for Y in range(1474, 1487)); hrs = dict((Y, 24 * (radix(Y)[0] - math.floor(radix(Y)[0]))) for Y in range(1474, 1487))
rows = []
for Y in range(1475, 1486):
    r = {}
    for nm, inside in (('by where it begins', False), ('wholly inside', True)):
        first_d0 = d0[Y - 1] if Y > 1475 else d0[1475] - 365
        A = starts(jdn(Y, 1, 1), d0[Y], first_d0, 0, inside); A5 = starts(jdn(Y, 1, 1), d0[Y], first_d0, 5, inside)
        B = starts(d0[Y], jdn(Y + 1, 1, 1), d0[Y], 0, inside); B5 = starts(d0[Y], jdn(Y + 1, 1, 1), d0[Y], 5, inside)
        r[nm] = {'to its June day': cnt(A), 'after it': cnt(B), 'to its June day, five days off': cnt(A5), 'after it, five days off': cnt(B5)}
    out[str(Y)] = r; x = r['by where it begins']; y = r['wholly inside']
    rows.append('%d: to its June day %d of %d (wholly inside %d of %d), after it %d of %d (%d of %d); five days off %d of %d and %d of %d' % ((Y,) + tuple(x['to its June day']) + tuple(y['to its June day']) + tuple(x['after it']) + tuple(y['after it']) + tuple(x['to its June day, five days off']) + tuple(x['after it, five days off'])))
print('\n'.join(rows))
t = cnt(starts(jdn(1475, 1, 1), d0[1475], d0[1474], 0, False)); out['1475 to its June day, at the table\'s own noon of June 1474'] = t
print('1475 to its June day, at the tenth days from the table\'s own nearest noon of June 1474 (JDN %d; the count that fits begins at %d): %d of %d' % (d0[1474], d0[1475] - 365, t[0], t[1]))
W = [s for s in starts(d0[1476], d0[1477], d0[1476], 0, False) if whole(s)]; out['round 1476: whole stretches'] = {'in 1476': sum(s < jdn(1477, 1, 1) for s in W), 'in 1477': sum(s >= jdn(1477, 1, 1) for s in W), 'first begins days after 1 Jan 1477': min(W) - jdn(1477, 1, 1)}
print('round of June 1476: %d whole stretches; %d begin in 1476, %d in 1477 (the first %d days after 1 January 1477, the last %d days after it)' % (len(W), sum(s < jdn(1477, 1, 1) for s in W), sum(s >= jdn(1477, 1, 1) for s in W), min(W) - jdn(1477, 1, 1), max(W) - jdn(1477, 1, 1)))
y76 = [cnt(starts(jdn(1476, 1, 1), d0[1476], d0[1475], 0, False)), cnt(starts(d0[1476], jdn(1477, 1, 1), d0[1476], 0, False))]; y85 = [cnt(starts(jdn(1485, 1, 1), d0[1485], d0[1484], 0, False)), cnt(starts(d0[1485], jdn(1486, 1, 1), d0[1485], 0, False))]
out['the year 1476'] = [y76[0][0] + y76[1][0], y76[0][1] + y76[1][1]]; out['the year 1485'] = [y85[0][0] + y85[1][0], y85[0][1] + y85[1][1]]
print('the calendar year 1476: %d of %d; the calendar year 1485: %d of %d' % tuple(out['the year 1476'] + out['the year 1485']))
hl = []
for Y in range(1474, 1486):
    t0 = radix(Y)[0]; near_noon = int(math.floor(t0 + 0.5)); after = int(math.ceil(t0)); before = int(math.floor(t0)); out['hours %d' % Y] = {'hours after a noon': round(hrs[Y], 2), 'nearest noon is the first noon after': near_noon == after, 'June day of the nearest noon': near_noon - jdn(Y, 6, 1) + 1}
    hl.append('%d: %.1f hours after noon of %d June; nearest noon %d June; first noon after %d June' % (Y, hrs[Y], before - jdn(Y, 6, 1) + 1, near_noon - jdn(Y, 6, 1) + 1, after - jdn(Y, 6, 1) + 1))
print('\n'.join(hl)); json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 46 COUNTS DONE')
