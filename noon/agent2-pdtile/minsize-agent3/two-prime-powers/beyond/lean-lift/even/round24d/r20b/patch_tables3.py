"""one-off edit of tables24b.py: the numbers that changed or were added after the two referees' reports"""
s = open('tables24b.py').read()
a = "    print('all assertions hold')\n"
assert s.count(a) == 1
s = s.replace(a, """    # ---- after the reports
    W0 = T + 4 * 31850; W1 = T + 4 * 31848
    rows3 = [
        ('Statement 9 as changed, row 1 (7202)', W0 + 7202 + 28872 + 2056, 501450),
        ('Statement 9 as changed, row 2 (7202)', W0 + 7202 + 28872 + 1928, 501322),
        ('Statement 9 as changed, row 3 (7202)', W0 + 7202 + 28872 + 1808, 501202),
        ('Statement 9 as changed, row 4', W0 + 7714 + 28872 + 1928, 501834),
        ('Statement 9 as changed, row 5', W0 + 7714 + 28872 + 1800, 501706),
        ('Statement 9 as changed, last row (1360)', W0 + 7714 + 28872 + 1360, 501266),
        ('Statement 9+ (b), (c): 336 for 400', W0 + 7714 + 28872 + 336, 500242),
        ('Statement 9++: B none of the four', W1 + 7714 + 28872 + 1360, 501258),
        ('Statement 9++: the pairs on two classes of two', W1 + 7202 + 28872 + 2056, 501442),
        ('Statement 9++: on a class of four and a class of two', W1 + 7202 + 28872 + 1928, 501314),
        ('Statement 9++: on two classes of four', W1 + 7202 + 28872 + 1808, 501194),
        ('Statement 9++: both on one class of two', W1 + 7458 + 28872 + 1928, 501570),
        ('Statement 9++: both on one class of four', W1 + 7426 + 28872 + 1800, 501410),
        ('Statement 9++: a pair over two classes (7200 + 70 + 22 + 2 = 7294)', W1 + 7200 + 70 + 22 + 2 + 30928, 501534),
        ('(delta1) at 514', base + 4 * 32872 + 514, 498850),
        ('(delta2) at 1124 + 560 = 1684', base + 4 * 32872 + 1124 + 560, 500020)]
    print('after the reports:')
    for name, v, e in rows3:
        print('%-90s %d' % (name, v)); assert v == e
    assert max(v for name, v, e in rows3[:6]) == 501834 and 501954 - 501834 == 120 and 7714 + 30928 - (501834 - W0) == 128
    assert 574 + 560 == 1134 and 586 + 560 == 1146 and max(v for name, v, e in rows3[7:14]) == 501570
""" + a)
open('tables24b.py', 'w').write(s)
print('patched')
