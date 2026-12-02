# Referee n24b: the numbers of my part, recomputed from the text's definitions (own code; nothing imported from
# the author's tab24.py).  Every number of the text that is compared here is typed from the text and ASSERTED.
from math import comb
from itertools import combinations_with_replacement

def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0

def parts_exact(n, k, lo):
    # partitions of n into exactly k parts, each >= lo, largest first
    def rec(n, k, hi):
        if k == 0:
            if n == 0:
                yield ()
            return
        for a in range(min(hi, n - lo * (k - 1)), lo - 1, -1):
            if a * k < n:
                break
            for rest in rec(n - a, k - 1, a):
                yield (a,) + rest
    yield from rec(n, k, n)

def groups5(total):
    # full groups at a level of 5: five sizes >= 1 of one parity (a signing bad at 5^i needs one parity)
    return [g for g in parts_exact(total, 5, 1) if len({x % 2 for x in g}) == 1]

def tool1(groups, R):
    """Tool 1's number: signings outside sum 0 that are bad at 5^i when level i has the full groups given and R other
    elements: sum over common sums (s_G), sum s_G != 0, of prod C(r, (r+s_G)/2), times Z(R); 0 if R is odd"""
    if R % 2:
        return 0
    def rec(j, ssum):
        if j == len(groups):
            return 1 if ssum != 0 else 0
        g = groups[j]
        tot = 0
        m = min(g)
        for s in range(-m, m + 1):
            if (s - g[0]) % 2:
                continue
            w = 1
            for r in g:
                w *= comb(r, (r + s) // 2)
            tot += w * rec(j + 1, ssum + s)
        return tot
    return rec(0, 0) * Z(R)

NP_TEXT = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136}          # the text's n'(r)
NP_SHARP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 32, 16: 128}         # at divisors 5^k m, k live (see report)

def t_of(s, R, NP):
    a = 1
    b = 1
    for r in s:
        a *= Z(r) + NP[r]
        b *= Z(r)
    return (a - b) * Z(R)

def t2_of(s, R, c16=10, c18=40):
    s = sorted(s, reverse=True)
    tot = s[0] + s[-1]
    mid = s[1:-1]
    assert s[1] + s[-1] <= 12
    if tot <= 12:
        return 0
    if tot == 14:
        w = 2
        for r in mid:
            w *= comb(r, r // 2 + 1)
        return w * Z(R)
    w = c16 if tot == 16 else c18
    assert tot in (16, 18)
    for r in mid:
        w *= Z(r)
    return w * Z(R)

def fmt(g):
    return '(' + ','.join(map(str, g)) + ')'

out = []
def P(*a):
    line = ' '.join(str(x) for x in a)
    out.append(line)
    print(line)

# ---- 1. the thirteen heavy lists
heavy = [g for g in parts_exact(24, 5, 2) if all(x % 2 == 0 for x in g)]
assert len(heavy) == 13
TEXT = {(6,6,4,4,4): (28872, 0, 0, 30928), (8,4,4,4,4): (28728, 0, 0, 30784), (10,4,4,4,2): (26880, 864, 0, 29800),
        (6,6,6,4,2): (27000, 0, 0, 29056), (8,6,4,4,2): (26880, 0, 0, 28936), (12,4,4,2,2): (25344, 1152, 32, 28584),
        (10,6,4,2,2): (25200, 960, 0, 28216), (14,4,2,2,2): (24024, 1632, 240, 27952), (16,2,2,2,2): (22880, 2176, 320, 27432),
        (8,6,6,2,2): (25200, 0, 0, 27256), (8,8,4,2,2): (25088, 0, 0, 27144), (12,6,2,2,2): (23760, 1280, 30, 27126),
        (10,8,2,2,2): (23520, 1120, 0, 26696)}
PLAN = {(6,6,4,4,4): (28872, 0), (8,4,4,4,4): (28728, 0), (10,4,4,4,2): (26880, 864), (6,6,6,4,2): (27000, 0),
        (8,6,4,4,2): (26880, 0), (12,4,4,2,2): (25344, 1152), (10,6,4,2,2): (25200, 960), (14,4,2,2,2): (24024, 1536),
        (8,6,6,2,2): (25200, 0), (8,8,4,2,2): (25088, 0), (12,6,2,2,2): (23760, 1280), (16,2,2,2,2): (22880, 2048),
        (10,8,2,2,2): (23520, 1120)}
assert set(heavy) == set(TEXT) == set(PLAN)
P('1. the thirteen heavy lists: p (five equal sums, not 0), t, t″ by the text\'s rules, the sum with 2056; then the plan\'s second number; then with the sharper numbers (32, 128 for t; 8, 32 for t″)')
for g in sorted(heavy, key=lambda g: -TEXT[g][3]):
    p = tool1([g], 0)
    t = t_of(g, 0, NP_TEXT)
    t2 = t2_of(g, 0)
    tot = p + t + t2 + 2056
    assert (p, t, t2, tot) == TEXT[g], (g, p, t, t2, tot)
    assert p == PLAN[g][0]
    ts = t_of(g, 0, NP_SHARP)
    t2s = t2_of(g, 0, 8, 32)
    P('  ', fmt(g), p, '+', t, '+', t2, '+ 2056 =', tot, '| plan: higher levels', PLAN[g][1], 'equal to t' if PLAN[g][1] == t else 'DIFFERS from t',
      '| sharper: t', ts, 't″', t2s, 'sum', p + ts + t2s + 2056, '| without t″:', p + ts + 2056)
P('   all thirteen (p, t, t″, sum) equal the text\'s (asserted); the plan\'s thirteen p equal them (asserted)')

# ---- 2. every structure of a level of 5 for twenty-four elements
allg = []
for tot in range(5, 25):
    allg += groups5(tot)
structs = []
def rec(start, chosen, used):
    if chosen:
        structs.append((tuple(chosen), 24 - used))
    for j in range(start, len(allg)):
        g = allg[j]
        if used + sum(g) <= 24:
            rec(j, chosen + [g], used + sum(g))
rec(0, [], 0)
rows = []
for gs, R in structs:
    v = tool1(list(gs), R)
    if v:
        rows.append((v, gs, R))
rows.sort(key=lambda r: (-r[0], r[1]))
P('2. structures of a level of 5 (any number of full groups, each of one parity; R others) with a number other than 0:', len(rows))
def kind(gs, R):
    if len(gs) == 1 and gs[0][0] % 2 == 0:
        if R == 0:
            return 'heavy'
        if R <= 6:
            return 'E'
    if R == 0 and sorted(gs) == sorted([(1,1,1,1,1), (15,1,1,1,1)]):
        return 'O'
    return 'other'
def name(gs, R):
    return '(' + ' and '.join(fmt(g) for g in gs) + '; ' + str(R) + ')'
nh = [r for r in rows if kind(r[1], r[2]) != 'heavy']
P('   not heavy, Tool 1\'s number from the top:', '; '.join(name(gs, R) + ': ' + str(v) + ' [' + kind(gs, R) + ']' for v, gs, R in nh[:16]))
assert nh[0][0] == 15384 and nh[0][1] == ((6,4,4,4,4),) and nh[0][2] == 2
# rule E
erows = []
for v, gs, R in rows:
    if kind(gs, R) == 'E':
        g = gs[0]
        t = t_of(g, R, NP_TEXT); t2 = t2_of(g, R)
        ts = t_of(g, R, NP_SHARP); t2s = t2_of(g, R, 8, 32)
        erows.append((v + t + t2 + 2056, v, t, t2, ts, t2s, g, R))
erows.sort(reverse=True)
P('   rule E (one full group of even sizes, R = 2, 4, 6):', len(erows), 'structures; p + t + t″ + 2056 from the top:',
  '; '.join(name((g,), R) + ': ' + str(v) + ' + ' + str(t) + ' + ' + str(t2) + ' + 2056 = ' + str(s) for s, v, t, t2, ts, t2s, g, R in erows[:8]))
assert len(erows) == 22 and erows[0][0] == 17440 and erows[0][6] == (6,4,4,4,4)
assert max(v + t for s, v, t, t2, ts, t2s, g, R in erows) == 15384
P('   the largest p + t under rule E:', max(v + t for s, v, t, t2, ts, t2s, g, R in erows), '; the largest p + t + t″:', max(v + t + t2 for s, v, t, t2, ts, t2s, g, R in erows))
# the other structures, with the second level's number (delta) where the text's case (gamma) allows one
def delta(gs, R):
    if len(gs) != 1 or gs[0] not in [(2,2,2,2,2), (4,2,2,2,2), (6,2,2,2,2), (4,4,2,2,2)]:
        return 0
    best = 0
    zc = 1
    for r in gs[0]:
        zc *= Z(r)
    for K in (10, 12, 14):
        if K <= R:
            best = max(best, NP_TEXT[K] * zc * Z(R - K))
    return best
orows = sorted(((v + delta(gs, R), v, delta(gs, R), gs, R) for v, gs, R in rows if kind(gs, R) in ('other', 'O')), reverse=True)
P('   every other structure, Tool 1 + (δ), from the top:', '; '.join(name(gs, R) + ': ' + str(v) + (' + ' + str(dl) if dl else '') + ' = ' + str(s) for s, v, dl, gs, R in orows[:12]))
assert orows[0][0] == 12870 and orows[1][0] == 10296
two = sorted(((v + delta(gs, R), gs, R) for v, gs, R in rows if delta(gs, R)), reverse=True)
P('   two levels with the class of ten or more outside the full group:', '; '.join(name(gs, R) + ': ' + str(s) for s, gs, R in two[:6]))
assert two[0][0] == 8640
# is there a structure with one even full group, R >= 8, that has a class of ten or more INSIDE the group?  (no: 10+8+8 > 24)
assert not [1 for v, gs, R in rows if len(gs) == 1 and gs[0][0] % 2 == 0 and R >= 8 and gs[0][0] >= 10]
# s_2 + s_5 <= 12 for every even full group with at least eighteen elements
for v, gs, R in rows:
    if kind(gs, R) in ('heavy', 'E'):
        g = gs[0]
        assert g[1] + g[4] <= 12 and g[0] + g[4] in (4, 6, 8, 10, 12, 14, 16, 18)
        if g[0] + g[4] == 14:
            assert g[0] == 12 and g[4] == 2
# ---- 3. the sums
o7, o11, o13, o17, o19 = 13006, 1202, 330, 26, 8
S = o7 + o11 + o13 + o17 + o19
assert S == 14572
assert 10296 + S == 24868 and 28872 + S == 43444 and 12870 + 20 + 2056 == 14946 and 15384 + 2056 == 17440
assert 28872 + 2048 + 8 == 30928 and 28872 + 2048 == 30920 and 28872 + 8 == 28880 and 10296 + 1202 + 330 + 26 + 8 == 11862
P('3. sums: 13006 + 1202 + 330 + 26 + 8 =', S, '; 10296 +', S, '=', 10296 + S, '; 15384 +', S, '=', 15384 + S, '(the sum that N22 (c) would give one size up);',
  'least heavy number', min(v[3] for v in TEXT.values()))
assert 15384 + S == 29956 < 30784
P('   with 1204 (T15\'s refereed Lemma B15) in the place of 1202 (its Proposition B′):', S + 2, 'and', 10296 + S + 2)
P('   Lemma O24 with R14a\'s 8 in the place of 10: 12870 + 16 + 2056 =', 12870 + 16 + 2056)
P('all assertions of tabb.py hold')
