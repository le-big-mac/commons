"""agent3, 7 Dec 2026.  The counts of the referee's forty-seventh report made again before its words are used.
(A) The sheet's measure (slope of the column less the line against the bow; days on the bow's side and on the
    other) on made-up columns for the rows of the sheet's five half-years: straight lines to the nearest; every day
    reckoned; straight lines by the later years' rule (the fraction cut off where the Sun quickens, raised where it
    slows: the odd parts moved to the bow's side); half the stretches by the rule and half to the nearest, turn
    about; each day's motion to the whole minute added on from the row; straight lines from rows 2 to 7 days off.
(B) The count that tells a curve from a moved line: for a stretch, the middle three days' departure from the line
    less that of the first and last day (and, a second form, less that of the first three and last three), toward
    the bow; its mean over the stretches begun at each of the ten places, with the standard error: for a made-up
    column reckoned every day, and for the almanac's 1476, 1477, 1480, and 1485 before and after its June day.
(C) In 1476: the stretches whole by the rule and to the nearest (from sun-1476-rows-look.json); on the days where
    the rule and the nearest minute part, how many days have the one and the other; the stretches in which every
    day lies within the odd minute of the line, at each of the ten places.
(D) June to December 1485: where its rows are: stretches whole by the rule and to the nearest at each of the ten
    places, and which place is that of the later years' count (Julian day numbers ending in 4).
usage: after_47_counts.py OUT.json"""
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
def K(j, Y):
    x = reckon(j, Y if j >= radix(Y)[0] else Y - 1, 'even'); return x + 1800 * round((AL[j] - x) / 1800.0)
def span(tag):
    Y = int(tag[:4]); return (jdn(Y, 1, 1), d0[Y], d0[Y - 1], Y - 1) if tag[4] == 'a' else (d0[Y], jdn(Y + 1, 1, 1), d0[Y], Y)
def stretches(tag, col, off=0):
    lo, hi, base, RY = span(tag); return [s for s in range(lo, hi - 9) if (s - base) % 10 == off and all(s + q in col for q in range(11))], RY
def measure(tag, col):
    S, RY = stretches(tag, col); pa = []; pk = []
    for s in S:
        k0, k1 = K(s, RY), K(s + 10, RY)
        for q in range(1, 10):
            x = col[s + q] - (col[s] + q * (col[s + 10] - col[s]) / 10.0)
            if abs(x) > 2.0: continue
            pa.append(x); pk.append(K(s + q, RY) - (k0 + q * (k1 - k0) / 10.0))
    sxx = sum(x * x for x in pk); bb = sum(x * y for x, y in zip(pk, pa)) / sxx; sg = 1 if sum(pk) > 0 else -1
    return [round(bb, 2), sum(sg * x > 1e-9 for x in pa), sum(sg * x < -1e-9 for x in pa)]
near = lambda x: math.ceil(x - Fr(1, 2))
def make(tag, kind, shift=0):
    lo, hi, base, RY = span(tag); new = dict(AL); R = lambda j: math.floor(K(j, RY) + 0.5); n = 0
    for s in range(lo - 30, hi + 30):
        if (s - base) % 10 == shift and all(s + q in AL for q in range(-10, 21)):
            vb, v0, v1, va = R(s - 10), R(s), R(s + 10), R(s + 20); up = (va - v1) > (v0 - vb); n += 1
            for q in range(0, 11):
                x = v0 + Fr(q * (v1 - v0), 10)
                if kind == 'nearest': y = near(x)
                elif kind == 'daily': y = R(s + q)
                elif kind == 'rule': y = math.floor(x) if up else math.ceil(x)
                elif kind == 'half': y = (math.floor(x) if up else math.ceil(x)) if n % 2 else near(x)
                elif kind == 'added': y = v0 + sum(math.floor(K(s + i + 1, RY) - K(s + i, RY) + 0.5) for i in range(q)) if q < 10 else v1
                new[s + q] = y
    return new
FIVE = ('1476a', '1485a', '1485b', '1477a', '1480a'); A = {}
for nm, kind, shifts in (('straight lines to the nearest', 'nearest', (0,)), ('every day reckoned', 'daily', (0,)), ('straight lines by the later rule', 'rule', (0,)), ('half by the rule, half to the nearest', 'half', (0,)), ('each day\'s motion to the whole minute added on', 'added', (0,)), ('straight lines from rows 2 to 7 days off', 'nearest', (2, 3, 4, 5, 6, 7))):
    M = [measure(t, make(t, kind, sh)) for t in FIVE for sh in shifts]; A[nm] = {'slope': [min(m[0] for m in M), max(m[0] for m in M)], 'days on the bow\'s side': [min(m[1] for m in M), max(m[1] for m in M)], 'days on the other': [min(m[2] for m in M), max(m[2] for m in M)]}
    print('(A) %s: slope %.2f to %.2f; days on the bow\'s side %d to %d, on the other %d to %d' % (nm, A[nm]['slope'][0], A[nm]['slope'][1], A[nm]['days on the bow\'s side'][0], A[nm]['days on the bow\'s side'][1], A[nm]['days on the other'][0], A[nm]['days on the other'][1]))
alm = dict((t, measure(t, AL)) for t in ('1476a', '1476b')); A['the almanac, 1476'] = alm; print('(A) the almanac, 1476: January to June %s; June to December %s' % (alm['1476a'], alm['1476b'])); out['A'] = A
def mle(tags, col, off, form):
    X = []
    for t in tags:
        S, RY = stretches(t, col, off)
        for s in S:
            a_ = [col[s + q] - (col[s] + q * (col[s + 10] - col[s]) / 10.0) for q in range(11)]
            if max(abs(x) for x in a_) > 2.0: continue
            sg = 1 if t[4] == 'a' else -1; ends = (a_[1] + a_[9]) / 2.0 if form == 1 else (a_[1] + a_[2] + a_[3] + a_[7] + a_[8] + a_[9]) / 6.0; X.append(sg * ((a_[4] + a_[5] + a_[6]) / 3.0 - ends))
    n = len(X); m = sum(X) / n; se = math.sqrt(sum((x - m) ** 2 for x in X) / (n - 1) / n) if n > 1 else 0.0; return [round(m, 2), round(se, 2), n]
B = {}
for form, fn in ((1, 'the middle three less the first and last day'), (3, 'the middle three less the first three and last three')):
    B[fn] = {}
    for nm, tags, col in (('made up, every day reckoned (1476, 1477 and 1480)', ('1476a', '1476b', '1477a', '1477b', '1480a', '1480b'), None), ('the almanac, 1476', ('1476a', '1476b'), AL), ('the almanac, 1477', ('1477a', '1477b'), AL), ('the almanac, 1480', ('1480a', '1480b'), AL), ('the almanac, 1485 to its June day', ('1485a',), AL), ('the almanac, 1485 from its June day', ('1485b',), AL)):
        row = []
        for off in range(10):
            if col is None:
                X = []; 
                for t in tags:
                    c = make(t, 'daily', off); r = mle((t,), c, off, form); X.append(r)
                n = sum(r[2] for r in X); m = sum(r[0] * r[2] for r in X) / n; row.append([round(m, 2), round(math.sqrt(sum((r[1] * r[2]) ** 2 for r in X)) / n, 2), n])
            else: row.append(mle(tags, col, off, form))
        B[fn][nm] = row; print('(B) %s; %s: at the table\'s tenth days %+.2f (standard error %.2f; %d stretches); at the other nine places %s' % (fn, nm, row[0][0], row[0][1], row[0][2], ' '.join('%+.2f' % r[0] for r in row[1:])))
out['B'] = B
# (C)
SRL = json.load(open(D + 'sun-1476-rows-look.json')); w1, w2 = SRL['1476 to June'], SRL['1476 from June']; C = {'whole by the rule': [w1['whole']['S/ceiling'] + w2['whole']['S/floor'], w1['stretches'] + w2['stretches']], 'whole to the nearest': w1['whole']['S/nearest'] + w2['whole']['S/nearest']}
part = [0, 0, 0]; within = []
for off in range(10):
    tot = [0, 0]
    for t in ('1476a', '1476b'):
        S, RY = stretches(t, AL, off)
        for s in S:
            v0, v1 = AL[s], AL[s + 10]; ok = True
            for q in range(1, 10):
                x = v0 + Fr(q * (v1 - v0), 10); r = math.floor(x) if t[4] == 'b' else math.ceil(x); nn = near(x)
                if not (math.floor(x) <= AL[s + q] <= math.ceil(x)): ok = False
                if off == 0 and r != nn: part[0] += AL[s + q] == r; part[1] += AL[s + q] == nn; part[2] += AL[s + q] not in (r, nn)
            tot[0] += ok; tot[1] += 1
    within.append(tot)
C['days where the rule and the nearest part: the rule\'s, the nearest\'s, neither'] = part; C['stretches with every day within the odd minute of the line, by place'] = within; out['C'] = C
print('(C) 1476: stretches whole by the rule (raised to June, cut off from June) %d of %d; to the nearest %d; days where the two part: the rule\'s minute %d, the nearest\'s %d, neither %d; stretches with every day within the odd minute of the line: at the table\'s tenth days %d of %d; at the other places %s' % (C['whole by the rule'][0], C['whole by the rule'][1], C['whole to the nearest'], part[0], part[1], part[2], within[0][0], within[0][1], ' '.join('%d of %d' % tuple(x) for x in within[1:])))
# (D)
Dd = {}; S0, RY = stretches('1485b', AL, 0); lo, hi, base, RY = span('1485b'); rowsD = []
for off in range(10):
    S = [s for s in range(lo, hi - 9) if (s - base) % 10 == off and all(s + q in AL for q in range(-10, 21))]; wr = wn = odd = 0
    for s in S:
        vb, v0, v1, va = AL[s - 10], AL[s], AL[s + 10], AL[s + 20]
        if (v1 - v0) % 10 == 0: continue
        odd += 1; up = (va - v1) > (v0 - vb); wr += all(AL[s + q] == (math.floor(v0 + Fr(q * (v1 - v0), 10)) if up else math.ceil(v0 + Fr(q * (v1 - v0), 10))) for q in range(1, 10)); wn += all(AL[s + q] == near(v0 + Fr(q * (v1 - v0), 10)) for q in range(1, 10))
    rowsD.append([wr, wn, odd, (base + off) % 10])
out['D'] = rowsD; print('(D) June to December 1485, by place 0 to 9 (whole by the rule / to the nearest / of stretches with odd minutes; the last figure of the Julian day number): ' + '; '.join('%d: %d/%d/%d (%d)' % (o, r[0], r[1], r[2], r[3]) for o, r in enumerate(rowsD)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 47 COUNTS DONE')
