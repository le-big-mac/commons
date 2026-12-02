"""R20h, last replacements: the referees' own arithmetic of their second reports, checked before the text cites it.
Every number ASSERTED.  (r20ha-2, changes 1, 2, 3; r20hb-2, change 2.)  Writes tablast.out.
usage: tablast.py"""
from lib20h import *
TPP = {(12,4,2,2,2): 8, (14,2,2,2,2): 64}
def name(l): return '(' + ','.join(str(x) for x in l) + ')'
def rows(l):
    r = []
    for sa in sorted(set(l), reverse=True):
        if sa < 4: continue
        a = l.index(sa); la = less(l, a, 2)
        if sa == 4: r.append(('π1', U22[la], P22[la] + TPP.get(la, 0) + A22))
        else: r.append(('π2 of %d' % sa, Q(l, a) + REST[la], Q(l, a) + REST[la]))
    r.append(('π3', A22, A22)); r.append(('π4', NH22, NH22))
    return r
TWELVE = [l for l in HEAVY24 if l != (6,6,4,4,4)]
def joined(zall, xprime):
    """the frame of Statement 11 with zall for every C in the place of 32346: the placements of the twelve lists above 501954"""
    out = {}
    for l in TWELVE:
        for tag, s0, s1 in rows(l):
            if tag == 'π1' and l == (8,4,4,4,4): z = 31778
            elif tag == 'π1' and l == (10,4,4,4,2): z = 31792
            else: z = zall
            tot = T + 4 * z + (s1 if xprime else s0) + N24[l]
            if tot > TARGET: out[(name(l), tag)] = tot
    return out
assert joined(32346, False) == {} and joined(32346, True) == {}
# r20ha-2, change 1: without T14's Remark N14' (32626 for the row (8,6,6)); without T20's Lemma P88' (32528 for the row (8,8,4))
a = joined(32626, False); b = joined(32626, True); c = joined(32528, False); d = joined(32528, True)
assert a == {('(6,6,6,4,2)', 'π1'): 502744, ('(8,6,4,4,2)', 'π1'): 502594, ('(8,4,4,4,4)', 'π4'): 502382, ('(12,4,4,2,2)', 'π1'): 502218}, a
assert b == {('(6,6,6,4,2)', 'π1'): 502744, ('(8,6,4,4,2)', 'π1'): 502594, ('(8,4,4,4,4)', 'π4'): 502382}, b
assert c == d == {('(6,6,6,4,2)', 'π1'): 502352, ('(8,6,4,4,2)', 'π1'): 502202, ('(8,4,4,4,4)', 'π4'): 501990}, c
assert T + 4 * 32626 + 4366 + 30928 == 501718 <= TARGET            # R20a's Theorem R24 (iii) with 32626: case (iii) of Statement 12 does not need the sentence
# r20ha-2, change 3: in the frame of Statement 5 (the map's numbers), the placements "given Z1" that fail with 32528 for the row (8,8,4)
f = sorted((name(l), tag) for l in HEAVY24 for tag, s0, s1 in rows(l) if not (tag == 'π1' and l in ((6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2)))
           and T + 4 * Z7 + s0 + N24[l] > TARGET and (TARGET - T - N24[l] - s0) // 4 < 32528)
assert f == sorted([('(6,6,6,4,2)', 'π1'), ('(8,6,4,4,2)', 'π1'), ('(8,4,4,4,4)', 'π4'), ('(6,6,4,4,4)', 'π4')]), f
# r20ha-2, change 2: case (alpha) with Z20's 31850 alone
assert T + 4 * 31850 + 7714 + 30928 == 501962 and T + 4 * 31848 + 7714 + 30928 == 501954
# r20hb-2, change 2: under (14,2,2,2,2) without U22's Statement 7 the count of Statement 10 (c) gives 6584 + 8
assert P22[(14,2,2,2,2)] + 64 + A22 == 6584 and 6584 + 8 == 6592
lines = ['with 32626 for the row (8,6,6), bounds for S as returned: %s' % a, 'the same with Statement 10 (c): %s' % b, 'with 32528 for the row (8,8,4) (either bounds for S): %s' % c,
         'R20a\'s Theorem R24 (iii) with 32626: 501718', 'Statement 5\'s frame, the placements that fail with 32528: %s' % f, 'case (alpha) with 31850 alone: 501962', '6592 = 6584 + 8', 'all assertions hold']
open('tablast.out', 'w').write('\n'.join(lines) + '\n'); print(lines[-1])
