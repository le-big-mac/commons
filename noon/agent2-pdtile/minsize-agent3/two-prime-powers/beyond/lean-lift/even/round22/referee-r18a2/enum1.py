# Referee's own enumeration of the structures of one level of 5 for twenty-two elements, with T18's Tool 1 number
# (signings outside "sum 0" with five equal sums in every group), written from T18's statement of Tool 1:
# full groups G_1..G_k with sizes r_(j,t) and R other elements: sum over (s_1..s_k), sum s_j != 0, of
# prod_j prod_t C(r_(j,t), (r_(j,t)+s_j)/2), times Z(R); Z(R) = C(R, R/2) for even R, 0 for odd R; 0 if a full group has
# sizes of both parities.
from math import comb
from itertools import combinations_with_replacement, product

M = 22

def parts(g, k, mx=None):
    if mx is None:
        mx = g
    if k == 0:
        if g == 0:
            yield ()
        return
    for a in range(min(g - (k - 1), mx), 0, -1):
        for rest in parts(g - a, k - 1, a):
            yield (a,) + rest

groups = [p for g in range(5, M + 1) for p in parts(g, 5)]

def Z(R):
    return comb(R, R // 2) if R % 2 == 0 else 0

def number(struct, R, outside0=True):
    fs = []
    for g in struct:
        par = g[0] % 2
        if any(r % 2 != par for r in g):
            return 0
        lo = min(g)
        f = {}
        for s in range(-lo, lo + 1):
            if (s - par) % 2 == 0:
                v = 1
                for r in g:
                    v *= comb(r, (r + s) // 2)
                f[s] = v
        fs.append(f)
    tot = 0
    for ss in product(*[list(f.keys()) for f in fs]):
        if outside0 and sum(ss) == 0:
            continue
        v = 1
        for f, s in zip(fs, ss):
            v *= f[s]
        tot += v
    return tot * Z(R)

structs = []
def rec(start, chosen, used):
    if chosen:
        structs.append((tuple(chosen), M - used))
    for i in range(start, len(groups)):
        g = groups[i]
        if used + sum(g) <= M:
            rec(i, chosen + [g], used + sum(g))
rec(0, [], 0)

rows = [(number(s, R), s, R) for s, R in structs]
rows.sort(key=lambda t: (-t[0], t[1]))
print('structures with at least one full group (multisets of lists of five positive sizes, at most 22 elements in all):', len(rows))
print('  with one full group only:', sum(1 for _, s, R in rows if len(s) == 1))
onepar = [(v, s, R) for v, s, R in rows if all(len(set(r % 2 for r in g)) == 1 for g in s)]
print('  every full group with sizes of one parity:', len(onepar))
print('  ... and R even:', sum(1 for v, s, R in onepar if R % 2 == 0))
print('  with a number above 0:', sum(1 for v, s, R in rows if v > 0))
print('  with a number above 0, the lists of all twenty-two elements in one full group taken out:',
      sum(1 for v, s, R in rows if v > 0 and not (len(s) == 1 and R == 0)))
print('top 24 by Tool 1 number:')
for v, s, R in rows[:24]:
    print('   %5d  %s ; %d' % (v, s, R))
above = [(v, s, R) for v, s, R in rows if v > 3600]
heavy = [(v, s, R) for v, s, R in above if len(s) == 1 and R == 0]
other = [(v, s, R) for v, s, R in above if not (len(s) == 1 and R == 0)]
print('above 3600: %d structures; one full group of all twenty-two elements: %d; others: %s' % (len(above), len(heavy), other))
assert len(heavy) == 10 and all(all(r % 2 == 0 for r in s[0]) for v, s, R in heavy)
assert sorted(v for v, s, R in heavy) == sorted([7692, 7200, 7168, 6750, 6720, 6720, 6336, 6300, 6272, 6006])
assert sorted(other) == sorted([(4100, ((4, 4, 4, 4, 4),), 2), (3840, ((6, 4, 4, 4, 2),), 2)])
# every full group of all 22 elements with a number above 0 is one of the ten heavy lists
allB = [(v, s, R) for v, s, R in rows if len(s) == 1 and R == 0 and v > 0]
assert len(allB) == 10
nxt = [(v, s, R) for v, s, R in rows if v <= 3600][:6]
print('next below:', nxt)
assert nxt[0][0] == 3600 and nxt[0][1] == ((6, 6, 4, 2, 2),) and nxt[0][2] == 2
print('asserted: above 3600 only the ten heavy lists, ((4,4,4,4,4);2) = 4100 and ((6,4,4,4,2);2) = 3840; 3600 at ((6,6,4,2,2);2)')
# the two-level sums of N22's Lemma C22 (5): Tool 1 for the lower level + the bound for T(B,i)
two = {
    '(12,2,2,2,2)+class of 2': number((((12, 2, 2, 2, 2)),), 2) + 8 * 2 ** 5,
    '(10,4,2,2,2)+class of 2': number((((10, 4, 2, 2, 2)),), 2) + 2 * 6 * 2 ** 4,
    '(10,2,2,2,2)+class of 4': number((((10, 2, 2, 2, 2)),), 4) // Z(4) * 6 + 2 * 2 ** 4 * 6,
    '(10,2,2,2,2)+two classes of 2': number((((10, 2, 2, 2, 2)),), 4) // Z(4) * 4 + 2 * 2 ** 6,
    '(2,2,2,2,2)+class of 10+class of 2': number((((2, 2, 2, 2, 2)),), 12) // Z(12) * Z(10) * 2 + 2 * 2 ** 6,
    '(2,2,2,2,2)+class of 12': number((((2, 2, 2, 2, 2)),), 12) + 8 * 2 ** 5,
    '(4,2,2,2,2)+class of 10': number((((4, 2, 2, 2, 2)),), 10) + 2 * 6 * 2 ** 4,
}
print('two levels (lower level by Tool 1 + bound for T):', two, 'largest', max(two.values()))
print('done')
