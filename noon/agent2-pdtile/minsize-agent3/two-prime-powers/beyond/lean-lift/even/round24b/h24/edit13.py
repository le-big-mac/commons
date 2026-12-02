s = open('tabh24.py').read()
a = "say('all assertions hold')\n"
b = "assert INFO[(((4, 4, 2, 2, 2),), (10,), 1)]['P'] == 8064 and 8064 + 576 + 2056 == 10696 and 6864 + 1088 + 68 + 2056 == 10076 and 17440 - 16252 == 1188\nassert 2 * comb(9, 5) * 2 ** 3 == 2016 == 2 * comb(10, 5) * 2 * 2 and 2 * comb(13, 7) * 3 == 10296\nsay('all assertions hold')\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('tabh24.py', 'w').write(s)
print('edit 13 made')
