"""R18b: holds numbers of the text (part1.md, part2.md, part0.md) against tables22.py: every string below must stand in
the text, and each is formed here from the functions of tables22.py, not typed."""
import tables22 as tb
p1 = open('part1.md', encoding='utf-8').read()
p0 = open('part0.md', encoding='utf-8').read()
need = []
L = tb.LISTS
need.append(('part1', 'M_s = ' + ', '.join(str(tb.M(s)) for s in L)))
need.append(('part1', ', '.join(str(tb.TOT(s)) for s in L[1:])))
need.append(('part1', ', '.join(str(2 * tb.split_worst(s)) for s in L)))
need.append(('part0', ', '.join(str(tb.TOT(s)) for s in L[1:])))
q = lambda s, x: tb.Q(s, list(s).index(x))
need.append(('part1', '%d + 128 = **%d** if c_a is a class of four, %d + 128 = %d if it is the class of six' % (q(L[0], 4), q(L[0], 4) + 128, q(L[0], 6), q(L[0], 6) + 128)))
need.append(('part1', '(8,4,4,4,2): %d + 128 = %d (four), %d + 128 = %d (eight)' % (q(L[1], 4), q(L[1], 4) + 128, q(L[1], 8), q(L[1], 8) + 128)))
need.append(('part1', '(6,6,4,4,2): %d + 128 = %d (four), %d + 128 = %d (six)' % (q(L[2], 4), q(L[2], 4) + 128, q(L[2], 6), q(L[2], 6) + 128)))
need.append(('part1', '(6,6,6,2,2): %d + 128 = %d' % (q(L[3], 6), q(L[3], 6) + 128)))
need.append(('part1', '(8,6,4,2,2): %d + 128 = %d (four), %d + 128 = %d (six), %d + 128 = %d (eight)' % (q(L[4], 4), q(L[4], 4) + 128, q(L[4], 6), q(L[4], 6) + 128, q(L[4], 8), q(L[4], 8) + 128)))
need.append(('part1', '(8,8,2,2,2): %d + 128 = %d' % (q(L[5], 8), q(L[5], 8) + 128)))
need.append(('part1', ', '.join(str(tb.pure(s)) for s in L) + ' for the six lists'))
need.append(('part1', '%d + %d for (5,3,4,4,4), %d + %d for (6,3,3,4,4), %d + %d for (5,5,4,4,2), %d + %d for (6,5,5,2,2), %d + %d for (7,5,4,2,2), %d + %d for (7,7,2,2,2), %d + %d for (6,6,6,1,1)' % (
    tb.Li((5, 3, 4, 4, 4)), tb.Lh((5, 3, 4, 4, 4)), tb.Li((6, 3, 3, 4, 4)), tb.Lh((6, 3, 3, 4, 4)), tb.Li((5, 5, 4, 4, 2)), tb.Lh((5, 5, 4, 4, 2)),
    tb.Li((6, 5, 5, 2, 2)), tb.Lh((6, 5, 5, 2, 2)), tb.Li((7, 5, 4, 2, 2)), tb.Lh((7, 5, 4, 2, 2)), tb.Li((7, 7, 2, 2, 2)), tb.Lh((7, 7, 2, 2, 2)), tb.Li((6, 6, 6, 1, 1)), tb.Lh((6, 6, 6, 1, 1)))))
# the lists of sizes with two odd classes not named there have 0 + 0
named = {(5, 4, 4, 4, 3), (6, 4, 4, 3, 3), (5, 5, 4, 4, 2), (6, 5, 5, 2, 2), (7, 5, 4, 2, 2), (7, 7, 2, 2, 2), (6, 6, 6, 1, 1)}
for s in L:
    for u in tb.split_lists(s):
        if tuple(sorted(u, reverse=True)) not in named:
            assert tb.Li(u) == 0 and tb.Lh(u) == 0, u
# the rows of Remark P: the last number of each row
rows = []
for s in L:
    for nm, sb, xc in tb.cases(s):
        rows.append((s, nm, sb, xc, 121244 + sb + 4 * xc + tb.NU[s]))
def row(s, pred):
    return max(r[4] for r in rows if r[0] == s and pred(r[1]))
exp = [
    ('| 0 | **131498**, attained |', row(L[0], lambda n: 'class of 4' in n) == 131498),
    ('| 172 | 131292 |', row(L[0], lambda n: 'class of 6' in n) == 131292),
    ('| 256 | 172 | 130394 |', row(L[0], lambda n: 'another' in n) == 130394),
    ('| 280 | 172 | 130418 |', row(L[0], lambda n: 'two classes' in n) == 130418),
    ('| 1920 | 0 | 130846, attained |', row(L[1], lambda n: 'class of 4' in n) == 130846),
    ('| 1024 | 172 | 130638 |', row(L[1], lambda n: 'class of 8' in n) == 130638),
    ('| 256 | 172 | 129870 |', row(L[1], lambda n: 'another' in n or 'two classes' in n) == 129870),
    ('| 1928 | 146 | 131470 |', row(L[2], lambda n: 'class of 4' in n) == 131470),
    ('| 1088 | 172 | 130734 |', row(L[2], lambda n: 'class of 6' in n) == 130734),
    ('| 608 | 172 | 130254 |', row(L[2], lambda n: 'another' in n or 'two classes' in n) == 130254),
    ('| 1028 | 172 | 130224 |', row(L[3], lambda n: True) == 130224),
    ('| 1808 | 172 | 130974 |', row(L[4], lambda n: 'class of 4' in n) == 130974),
    ('| 1024 | 172 | 130190 |', row(L[4], lambda n: 'class of 4' not in n) == 130190),
    ('| 1156 | 172 | 129874 |', row(L[5], lambda n: True) == 129874),
]
bad = 0
for where, s in need:
    txt = p1 if where == 'part1' else p0
    if s not in txt:
        bad += 1
        print('NOT FOUND in %s: %s' % (where, s))
for s, ok in exp:
    if s not in p1 or not ok:
        bad += 1
        print('Remark P: row %s: in text %s, number right %s' % (s, s in p1, ok))
assert 121244 + 1154 + 32 + 8206 == 130636 and 121244 + 2048 + 8204 == 131496 and 131496 + 705432 == 836928
assert 121244 + 688 + 3812 + 5754 == 131498 and 10254 - 688 - 2178 == 7388 and 10254 - 688 - 2048 == 7518
for s_, v in (((10, 4, 4, 2, 2), 7522), ((10, 6, 2, 2, 2), 7134), ((12, 4, 2, 2, 2), 7242), ((14, 2, 2, 2, 2), 7144)):
    assert str(10254 - v) in p1, (s_, 10254 - v)
print('checktext: %d strings formed from tables22.py looked up in the text, %d rows of Remark P; not found or wrong: %d' % (len(need), len(exp), bad))
