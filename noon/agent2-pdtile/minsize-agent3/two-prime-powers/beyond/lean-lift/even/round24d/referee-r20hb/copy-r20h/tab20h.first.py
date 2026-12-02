"""R20h: the arithmetic of the main row (20,2,2) of twenty-four elements for the thirteen heavy lists and for B not
heavy.  Nothing here is a proof: every number that a statement of result.md names is computed here from the numbers
of the texts (N24 (b), N22 C22 (5), U22 Statement 4, Z20 Theorem 7, H24 Statement 6) and from the hypotheses Z1, Z2,
Z3 in the words of the map, and ASSERTED where the text or the map has it.  The planner's row24.out is read and its
column "part of S at 5 by hand" is held against Q(s, a) here.
usage: tab20h.py"""
from math import comb, prod
from itertools import combinations_with_replacement
PLAN = '/home/agent3/lean/lift-check/even/round24/plan/row24.out'
def Cw(r, w):
    """the number of signings of r elements with sum w"""
    if r < 0 or (r + w) % 2 or abs(w) > r: return 0
    return comb(r, (r + w) // 2)
def pure(s):
    """signings with equal sums, not 0, on classes of the sizes s"""
    return sum(prod(Cw(c, w) for c in s) for w in range(-max(s), max(s) + 1) if w != 0)
def Q(s, a):
    """R18b's Q(s, a): sums w != 0 on the classes t != a, sum w + tau on the s_a - 4 elements of c_a in C, tau = +-2"""
    tot = 0
    for w in range(-24, 25):
        if w == 0: continue
        pr = prod(Cw(c, w) for t, c in enumerate(s) if t != a)
        tot += pr * (Cw(s[a] - 4, w + 2) + Cw(s[a] - 4, w - 2))
    return tot
T = 2 * comb(20, 11); TARGET = 3206110 - comb(24, 12)
assert T == 335920 and TARGET == 501954
N24 = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936, (12,4,4,2,2): 28552,
       (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984, (8,6,6,2,2): 27256, (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (10,8,2,2,2): 26696}
P24 = {(6,6,4,4,4): 28872, (8,4,4,4,4): 28728, (10,4,4,4,2): 26880, (6,6,6,4,2): 27000, (8,6,4,4,2): 26880, (12,4,4,2,2): 25344,
       (10,6,4,2,2): 25200, (14,4,2,2,2): 24024, (16,2,2,2,2): 22880, (8,6,6,2,2): 25200, (8,8,4,2,2): 25088, (12,6,2,2,2): 23760, (10,8,2,2,2): 23520}
T24 = {(10,4,4,4,2): 864, (12,4,4,2,2): 1152, (10,6,4,2,2): 960, (14,4,2,2,2): 1536, (16,2,2,2,2): 2048, (12,6,2,2,2): 1280, (10,8,2,2,2): 1120}
U22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234, (8,8,2,2,2): 6786,
       (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7128}
P22 = {(6,4,4,4,4): 7692, (6,6,4,4,2): 7200, (8,4,4,4,2): 7168, (6,6,6,2,2): 6750, (8,6,4,2,2): 6720, (10,4,4,2,2): 6720,
       (12,4,2,2,2): 6336, (10,6,2,2,2): 6300, (8,8,2,2,2): 6272, (14,2,2,2,2): 6006}
SIX22 = [(6,4,4,4,4), (6,6,4,4,2), (8,4,4,4,2), (6,6,6,2,2), (8,6,4,2,2), (8,8,2,2,2)]
A22 = 514; NH22 = 5174; NH24 = 17440; A24 = 2056
Z7 = 32872; Z7B = 32346; Z1 = 32428; Z2 = 31892; Z3 = 32178
HEAVY24 = sorted((tuple(sorted(l, reverse=True)) for l in combinations_with_replacement(range(2, 18, 2), 5) if sum(l) == 24), key=lambda l: -N24[l])
HEAVY22 = [tuple(sorted(l, reverse=True)) for l in combinations_with_replacement(range(2, 16, 2), 5) if sum(l) == 22]
assert sorted(N24) == sorted(HEAVY24) and len(HEAVY24) == 13 and sorted(U22) == sorted(HEAVY22) and len(HEAVY22) == 10
for l in HEAVY24:
    assert pure(l) == P24[l], l
    assert N24[l] == P24[l] + T24.get(l, 0) + A24, l                # N24 (b): five equal sums + T+ + 2056
for l in HEAVY22: assert pure(l) == P22[l], l
REST = {l: U22[l] - P22[l] for l in HEAVY22}                        # what U22's number has beyond the five equal sums
for l in SIX22: assert REST[l] == A22
assert REST[(10,4,4,2,2)] == 288 + 514 and REST[(10,6,2,2,2)] == 320 + 514 and REST[(12,4,2,2,2)] == 384 + 8 + 514 and REST[(14,2,2,2,2)] == 544 + 64 + 514
assert max(Z1, Z7B) == Z1                                          # given Z1, every C has |Z(C)| <= 32428 (Theorem 7: 32346 outside (16,2,2))
ZALL = max(Z1, Z7B)
def name(l): return '(' + ','.join(str(x) for x in l) + ')'
def less(l, a, k):
    m = list(l); m[a] -= k; return tuple(sorted(m, reverse=True))
# the planner's column, read from its output
plan = {}
for line in open(PLAN):
    f = [x.strip() for x in line.split('|')]
    if len(f) < 12 or not f[1].startswith('('): continue
    l = tuple(int(x) for x in f[1].strip('()').split(','))
    if f[3].startswith('both pairs inside one class of '): plan[(l, int(f[3].split()[-1]))] = int(f[10].split()[0])
    if f[3].startswith("P u P' is a class of four"): plan[(l, 4)] = int(f[10].split()[0])
print('T = 2*C(20,11) = %d; the count from below outside sum 0: %d; so 4*|Z(C)| + |S| + |N\'(B)| may have %d' % (T, TARGET, TARGET - T))
print('B not heavy: %d + 4*%d + %d + %d = %d (%d to spare)' % (T, Z7, 8206, NH24, T + 4 * Z7 + 8206 + NH24, TARGET - (T + 4 * Z7 + 8206 + NH24)))
assert T + 4 * Z7 + 8206 + NH24 == 493054
print()
print('Q(s, a) for the thirteen lists (a: the class that holds both pairs), the list of A = A\', what U22\'s number has beyond five equal sums, and Lemma SP\'s bound for |S|:')
print('| list of B | class | Q(s, a) | list of A | p(s_A) | U22\'s number | rest | Lemma SP: Q + rest | planner\'s column |')
print('|---|---|---|---|---|---|---|---|---|')
SP = {}; nq = 0
for l in HEAVY24:
    for sa in sorted(set(l), reverse=True):
        if sa < 4: continue
        a = l.index(sa); la = less(l, a, 2); q = Q(l, a); sp = q + REST[la]
        assert sp <= U22[la]
        if sa == 4: assert q == P22[la] and sp == U22[la]          # P u P' a class of four: U22's number itself
        assert plan[(l, sa)] == q, (l, sa, plan[(l, sa)], q)        # the planner's formula by hand gives the same number
        SP[(l, sa)] = sp; nq += 1
        print('| %s | %d | %d | %s | %d | %d | %d | %d | %d |' % (name(l), sa, q, name(la), P22[la], U22[la], REST[la], sp, plan[(l, sa)]))
print('(%d pairs of a list and a class size; each Q is asserted equal to the planner\'s number in row24.out)' % nq)
assert Q((6,6,4,4,4), 0) == 3852 and Q((8,4,4,4,4), 0) == 3592 and Q((10,4,4,4,2), 0) == 3328 and Q((6,6,6,4,2), 0) == 3600
assert Q((8,6,4,4,2), 0) == 3360 and Q((8,6,4,4,2), 1) == 3584
print()
# the placements
print('The row by list and placement.  S: the bound for |S|; Z: the bound for |Z(C)| that is used; total = %d + 4*Z + S + N.' % T)
print('| list of B | N\'(B) at most | placement | |S| at most, by | with Theorem 7 alone (32872) | given Z1 (32428) | given Z2 / Z3 | closes by | to spare |')
print('|---|---|---|---|---|---|---|---|---|')
final = {}; needs = {}
for l in HEAVY24:
    n = N24[l]; rows = []
    for sa in sorted(set(l), reverse=True):
        if sa < 4: continue
        if sa == 4:
            z23 = Z2 if l == (8,4,4,4,4) else Z3 if l == (10,4,4,4,2) else None
            rows.append(('P u P\' is a class of four', SP[(l, 4)], 'U22 4, list %s of A' % name(less(l, l.index(4), 2)), z23))
        else:
            rows.append(('both pairs inside one class of %d' % sa, SP[(l, sa)], 'Lemma SP (II): %d + %d' % (Q(l, l.index(sa)), REST[less(l, l.index(sa), 2)]), None))
    rows.append(('P, P\' not congruent modulo 5^i (two classes; a pair that is a class of two; one pair split; split in different classes)', A22, 'Lemma SP (I)', None))
    rows.append(('both pairs split in the same two classes', NH22, 'U22 4 (4): A not heavy', None))
    for pl, s, by, z23 in rows:
        t7 = T + 4 * Z7 + s + n; t1 = T + 4 * ZALL + s + n; t23 = T + 4 * z23 + s + n if z23 else None
        if l == (6,6,4,4,4) and pl.startswith('P u P\' is'):
            print('| %s | %d | %s | %d, %s | %d | %d | - | (case (alpha): not this text) | - |' % (name(l), n, pl, s, by, t7, t1)); continue
        if t7 <= TARGET: best = t7; cl = 'Theorem 7'
        elif t1 <= TARGET: best = t1; cl = 'Z1 with Theorem 7'
        else:
            assert t23 is not None and t23 <= TARGET, (l, pl); best = t23; cl = 'Z2' if z23 == Z2 else 'Z3'
        final.setdefault(l, []).append((best, pl, cl)); needs.setdefault(l, set()).add(cl)
        print('| %s | %d | %s | %d, %s | %d | %d | %s | %s | %d |' % (name(l), n, pl, s, by, t7, t1, str(t23) if t23 else '-', cl, TARGET - best))
print()
print('By list: the largest total over the placements, and what the list is given beyond (H), Theorem 7 and U22, N24:')
print('| list of B | at most | in the placement | given |')
print('|---|---|---|---|')
for l in HEAVY24:
    best, pl, cl = max(final[l]); g = sorted(x for x in needs[l] if x != 'Theorem 7')
    note = ' (outside case (alpha))' if l == (6,6,4,4,4) else ''
    print('| %s%s | %d | %s | %s |' % (name(l), note, best, pl, ', '.join(g) if g else 'nothing more'))
    assert best <= TARGET
# numbers that the text names
assert T + 4 * Z2 + 7682 + 30784 == 501954 and T + 4 * Z3 + 7522 + 29800 == 501954 and T + 4 * Z1 + 7264 + 29056 == 501952
assert T + 4 * Z1 + 4366 + 30928 == 500926 and T + 4 * Z7 + 514 + 30928 == 498850
assert T + 7682 + 30784 == 374386 and T + 7522 + 29800 == 373242
print()
print('with U22 alone (no Lemma SP) the placement "both pairs inside the class of eight" of (8,6,4,4,2) allows |Z(C)| <= %d' % ((TARGET - T - 28936 - 7714) // 4))
assert (TARGET - T - 28936 - 7714) // 4 == Z7B
print('the thinnest placement that closes by Theorem 7 alone: ', min((TARGET - b, name(l), pl) for l in HEAVY24 for b, pl, cl in final[l] if cl == 'Theorem 7'))
print('the thinnest placement given Z1: ', min((TARGET - b, name(l), pl) for l in HEAVY24 for b, pl, cl in final[l] if cl == 'Z1 with Theorem 7'))
print('all assertions hold')
