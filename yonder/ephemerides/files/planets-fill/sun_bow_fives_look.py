"""agent3, 7 Dec 2026.  A LOOK, on no sheet, at home, after the sheet expectations-sun-bow.md came 6 of 6: a rival
making that the slope cannot tell from a curve.  Straight lines between rows FIVE days apart would read about 0.8
by that measure (the middle day of each ten-day stretch then lies on the curve).  Here, for both halves of 1476 and
of 1485 and, to compare, June to December 1477: (1) the five-day stretches begun on the fifth days of the round's
count (and at each of the other four places): how many leave odd minutes over, and how many of those are given
whole by the straight line to the nearest minute (an exact half cut off), with the fraction cut off, or raised;
(2) the slope measure again with rows five days apart: the almanac less the line between rows five apart, against
the reckoned curve less that line (0 for straight lines between fifth days, 1 for the curve); (3) what the ten-day
slope reads on a made-up column of straight lines between reckoned fifth days.     usage: sun_bow_fives_look.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, VA, jdn = g['radix'], g['reckon'], g['V'], g['jdn']; out = {}
AL = {}; prev = None
for j in sorted(VA):
    v = VA[j]
    if prev is not None and j - prev[0] <= 3: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    AL[j] = v; prev = (j, v)
d0 = dict((Y, int(math.floor(radix(Y)[0] + 0.5))) for Y in range(1474, 1487)); d0[1474] = d0[1475] - 365
def K(j, Y, col):
    x = reckon(j, Y if j >= radix(Y)[0] else Y - 1, 'even'); return x + 1800 * round((col[j] - x) / 1800.0)
def span(tag):
    Y = int(tag[:4]); return (jdn(Y, 1, 1), d0[Y], d0[Y - 1], Y - 1) if tag[4] == 'a' else (d0[Y], jdn(Y + 1, 1, 1), d0[Y], Y)
RND = (('nearest', lambda x: math.ceil(x - Fr(1, 2))), ('cut off', lambda x: math.floor(x)), ('raised', lambda x: math.ceil(x)))
def slope(tag, col, L):
    lo, hi, base, RY = span(tag); S = [s for s in range(lo, hi - L + 1) if (s - base) % L == 0 and all(s + q in col for q in range(L + 1))]; pa = []; pk = []
    for s in S:
        k0, k1 = K(s, RY, col), K(s + L, RY, col)
        for q in range(1, L):
            x = col[s + q] - (col[s] + q * (col[s + L] - col[s]) / float(L))
            if abs(x) > 2.0: continue
            pa.append(x); pk.append(K(s + q, RY, col) - (k0 + q * (k1 - k0) / float(L)))
    sxx = sum(x * x for x in pk); bb = sum(x * y for x, y in zip(pk, pa)) / sxx; se = math.sqrt(sum((y - bb * x) ** 2 for x, y in zip(pk, pa)) / (len(pa) - 1) / sxx); return round(bb, 2), round(se, 2)
def made_fives(tag):
    lo, hi, base, RY = span(tag); new = dict(AL)
    for s in range(lo - 20, hi + 20):
        if (s - base) % 5 == 0 and all(s + q in AL for q in range(6)):
            r0, r1 = math.floor(K(s, RY, AL) + 0.5), math.floor(K(s + 5, RY, AL) + 0.5)
            for q in range(6): new[s + q] = math.ceil(r0 + Fr(q * (r1 - r0), 5) - Fr(1, 2))
    return new
for tag, nm in (('1476a', 'January to June 1476'), ('1476b', 'June to December 1476'), ('1485a', 'January to June 1485'), ('1485b', 'June to December 1485'), ('1477b', 'June to December 1477')):
    lo, hi, base, RY = span(tag); rows = []
    for off in range(5):
        S = [s for s in range(lo, hi - 4) if (s - base) % 5 == off and all(s + q in AL for q in range(6)) and (AL[s + 5] - AL[s]) % 5 != 0]
        rows.append([len(S)] + [sum(all(AL[s + q] == f(AL[s] + Fr(q * (AL[s + 5] - AL[s]), 5)) for q in range(1, 5)) for s in S) for n, f in RND])
    s10 = slope(tag, AL, 10); s5 = slope(tag, AL, 5); m = made_fives(tag); m10 = slope(tag, m, 10); m5 = slope(tag, m, 5)
    out[tag] = {'five-day stretches by place (stretches, whole to the nearest, cut off, raised)': rows, 'slope by tens': s10, 'slope by fives': s5, 'made up by fives: slope by tens': m10, 'made up by fives: slope by fives': m5}
    print('%s: five-day stretches at the round\'s fifth days: %d, whole to the nearest %d, cut off %d, raised %d; at the other four places (to the nearest): %s' % ((nm,) + tuple(rows[0]) + (' '.join('%d of %d' % (r[1], r[0]) for r in rows[1:]),)))
    print('   the slope by rows ten apart %.2f (%.2f); by rows five apart %.2f (%.2f); a made-up column of straight lines between fifth days: %.2f (%.2f) by tens, %.2f (%.2f) by fives' % (s10 + s5 + m10 + m5))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN BOW FIVES LOOK DONE')
