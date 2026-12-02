"""one-off edit of tables24b.py: the numbers of Statement 9+ (Q_7, the signings with seven equal sums, the sharper rows)"""
s = open('tables24b.py').read()
a = "    print('all assertions hold')\n"
assert s.count(a) == 1
s = s.replace(a, """    def Q7(ks, r):
        return sum(prod_(Cw(ks[q], w) for q in range(7) if q != r) * Cw(ks[r], w + tau) for w in range(-24, 25) if w != 0 for tau in (2, -2))
    def seven(ks):
        return sum(prod_(Cw(k, w) for k in ks) for w in range(-24, 25) if w != 0)
    c1 = (4, 4, 4, 2, 2, 2, 2)
    print('Q_7: C = (4,4,4,2,2,2,2), the pairs on a class of two: %d; on a class of four: %d; C = (4,4,4,4,2,2) and the pairs a seventh class: %d' % (Q7(c1, 3), Q7(c1, 0), Q7((4, 4, 4, 4, 2, 2, 0), 6)))
    assert Q7(c1, 3) == 256 and Q7(c1, 0) == 224 and Q7((4, 4, 4, 4, 2, 2, 0), 6) == 512
    print('seven equal sums, not 0: (4,4,4,4,2,2,2): %d; (6,4,4,2,2,2,2): %d; (4,4,4,2,2,2,2): %d' % (seven((4, 4, 4, 4, 2, 2, 2)), seven((6, 4, 4, 2, 2, 2, 2)), seven(c1)))
    assert seven((4, 4, 4, 4, 2, 2, 2)) == 512 and seven((6, 4, 4, 2, 2, 2, 2)) == 480 and seven(c1) == 128
    assert max(128 * 6, 128 * 4, 512 * 2, 480 * 2) == 1024 and 252 + 76 + 6 + 2 == 336
    rows2 = [
        ('Statement 9+, row 4: both pairs on one class of two (7200 + 256 + 2 = 7458)', T + 4 * 31850 + 7200 + 256 + 2 + 28872 + 1920 + 8, 501578),
        ('Statement 9+, row 5: both pairs on one class of four (7200 + 224 + 2 = 7426)', T + 4 * 31850 + 7200 + 224 + 2 + 28872 + 1792 + 8, 501418),
        ('Statement 9+, last row: the first list with a pair outside (1024 + 336)', T + 4 * 31850 + 7714 + 28872 + 1024 + 336, 501266),
        ('Statement 9+, last row: a group with classes of odd and even size (64 + 336)', T + 4 * 31850 + 7714 + 28872 + 64 + 336, 500306)]
    for name, v, e in rows2:
        print('%-90s %d' % (name, v)); assert v == e
    print('the largest row with X_W > 31848: %d = 501954 - %d' % (501578, 501954 - 501578)); assert 501954 - 501578 == 376
    print('|S| may be at most %d in the row with (4,4,4,4,4,2,2) for the count to stay at 501954' % (501954 - T - 4 * 31850 - 30928)); assert 501954 - T - 4 * 31850 - 30928 == 7706
""" + a)
open('tables24b.py', 'w').write(s)
print('patched')
