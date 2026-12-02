"""Referee's arithmetic for the joining of the four texts (on claims that are not final) and for what the totals rest on.
usage: joinref.py"""
from math import comb, prod
REC = 501954; TT = 335920
def C(r, w):
    if r < 0 or (r + w) % 2 or abs(w) > r: return 0
    return comb(r, (r + w) // 2)
def pfive(s): return sum(prod(C(t, w) for t in s) for w in range(-24, 25) if w != 0)
def Q(s, a): return sum(prod(C(s[t], w) for t in range(5) if t != a) * C(s[a] - 4, w + tau) for w in range(-24, 25) if w != 0 for tau in (2, -2))
U22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234,
       (8,8,2,2,2): 6786, (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7128}
N24 = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936,
       (12,4,4,2,2): 28552, (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (8,6,6,2,2): 27256, (8,8,4,2,2): 27144,
       (12,6,2,2,2): 27096, (16,2,2,2,2): 26984, (10,8,2,2,2): 26696}
def rows():
    out = []
    for s in N24:
        for size in sorted(set(s), reverse=True):
            if size >= 6:
                a = s.index(size); t = list(s); t[a] -= 2; A = tuple(sorted(t, reverse=True))
                out.append((s, 'pi2 class of %d' % size, Q(s, a) + U22[A] - pfive(A)))
        if 4 in s:
            a = s.index(4); t = list(s); t[a] -= 2; out.append((s, 'pi1', U22[tuple(sorted(t, reverse=True))]))
        out.append((s, 'pi3', 514)); out.append((s, 'pi4', 5174))
    return out
R = [r for r in rows() if not (r[0] == (6,6,4,4,4) and r[1] == 'pi1')]
assert len(R) == 52

def totals(zall, z2, z3):
    res = []
    for (s, pl, S) in R:
        z = zall
        if pl == 'pi1' and s == (8,4,4,4,4): z = min(z2, zall)
        if pl == 'pi1' and s == (10,4,4,4,2): z = min(z3, zall)
        res.append((TT + 4 * z + S + N24[s], s, pl))
    return res

print('== (b) with the numbers that Z20b claims')
for label, zall, z2, z3 in [('the map: Z1 32428, Z2 31892, Z3 32178', 32428, 31892, 32178),
                            ('Z20b: Z1 32328 (so 32346 for every C with Theorem 7, second sentence), Z2 31778, Z3 31792', 32346, 31778, 31792),
                            ('Z20b, with its 31778 for a C without a class of three under Z3 as well', 32346, 31778, 31778),
                            ('R20a\'s Lemma Y20 for Z1 (32362 for every C), Z20b\'s Z2, Z3', 32362, 31778, 31792)]:
    t = totals(zall, z2, z3)
    tw = [x for x in t if x[1] != (6,6,4,4,4)]
    print(label)
    print('   (8,4,4,4,4) pi1: %d; (10,4,4,4,2) pi1: %d' % ([x[0] for x in t if x[1] == (8,4,4,4,4) and x[2] == 'pi1'][0], [x[0] for x in t if x[1] == (10,4,4,4,2) and x[2] == 'pi1'][0]))
    print('   the largest total over the twelve lists: %s, %d below 501954; placements at 501954 or more: %d; all at most 501954: %s' % (max(tw), REC - max(tw)[0], sum(1 for x in tw if x[0] >= REC), all(x[0] <= REC for x in tw)))
    print('   by list: %s' % ', '.join('%s %d' % (s, max(x[0] for x in tw if x[1] == s)) for s in N24 if s != (6,6,4,4,4)))
    print('   (6,6,4,4,4) outside case (alpha), by this text\'s rows: %d' % max(x[0] for x in t if x[1] == (6,6,4,4,4)))

print('== what the placements rest on')
may = {(s, pl): (REC - TT - S - N24[s]) // 4 for (s, pl, S) in R}
z1p = [(s, pl) for (s, pl) in may if may[(s, pl)] < 32872 and not (pl == 'pi1' and s in ((8,4,4,4,4), (10,4,4,4,2)))]
print('placements that do not close at 32872 (they use Z1 and the second sentence of Theorem 7): %d, of them of the twelve lists: %d' % (len(z1p), sum(1 for x in z1p if x[0] != (6,6,4,4,4))))
for zz, what in [(32626, '(8,6,6) with T20\'s 850 for R866\'s 468'), (32458, '(10,6,4) with T20\'s 850 for 738'), (32406, '(12,4,4) with T20\'s 816'), (32528, '(8,8,4) with 4896 for 4512')]:
    print('   if a row other than (16,2,2) had %d (%s): not closed: %s' % (zz, what, [(s, pl, may[(s, pl)]) for (s, pl) in z1p if may[(s, pl)] < zz]))
print('(pi4): |S| may be at most (with 32428 for every C; with 32346):')
for s in N24:
    a = REC - TT - 4 * 32428 - N24[s]; b = REC - TT - 4 * 32346 - N24[s]
    print('   %s: %d; %d%s' % (s, a, b, '   <- would not close with 7450 + 560 = 8010 for a not heavy A' if a < 8010 else ''))
print('(pi3) with 1028 for 514: the largest total at 32872: %d' % max(TT + 4 * 32872 + 1028 + N24[s] for s in N24))
print('(pi2) with U22\'s number of A alone in the place of Lemma SP (II): may be')
for (s, pl, S) in R:
    if pl.startswith('pi2'):
        size = int(pl.split()[-1]); a = s.index(size); t = list(s); t[a] -= 2; A = tuple(sorted(t, reverse=True))
        m = (REC - TT - U22[A] - N24[s]) // 4
        if m < 32428: print('   %s %s: A %s, U22 %d, |Z(C)| may be %d%s' % (s, pl, A, U22[A], m, ' (closes with 32346 for every C)' if m >= 32346 else ' (needs Lemma SP (II))'))
print('the row: 501954 + C(24,12) = %d' % (REC + comb(24, 12)))
