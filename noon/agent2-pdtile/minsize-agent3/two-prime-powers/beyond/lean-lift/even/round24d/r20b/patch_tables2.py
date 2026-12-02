"""one-off edit of tables24b.py: the numbers of Statement 13 (the remark on (Z1))"""
s = open('tables24b.py').read()
a = "    print('all assertions hold')\n"
assert s.count(a) == 1
s = s.replace(a, """    z1 = 22880 + 544 + 8904
    print('Statement 13: 22880 + 544 + 8904 = %d (484 + 34 = %d); (beta) with it: %d' % (z1, 484 + 34, T + 4 * z1 + 4366 + 30928))
    assert z1 == 32328 and 484 + 34 == 518 and T + 4 * z1 + 4366 + 30928 == 500526 and sum(comb(16, (16 + u) // 2) * comb(2, (2 + u) // 2) ** 2 for u in (-2, 2)) == 22880
""" + a)
open('tables24b.py', 'w').write(s)
print('patched')
