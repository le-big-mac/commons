"""one-off: built24.py, item 7: my expectation 26656 for ((4^5); 4) was an error of arithmetic made by hand (2050 * 6 = 12300, not 24600);
the table has 12300 + 2056 = 14356, and the largest structure that is not heavy is ((6,4,4,4,4); 2): 15384 + 2056 = 17440."""
s = open('built24.py').read()
old = """    B, n = build([two_level((20, 4), {0: (4, 4, 4, 4, 4)}, 5, rng), from_sizes(L7, 7, rng), from_sizes(L11, 11, rng)], [25, 7, 11])
    ck(show('NH1925-%d' % k, B, n), Nprime=26656, pure5=24600, a=2056)"""
new = """    B, n = build([two_level((20, 4), {0: (4, 4, 4, 4, 4)}, 5, rng), from_sizes(L7, 7, rng), from_sizes(L11, 11, rng)], [25, 7, 11])
    ck(show('NH1925-(4^5);4-%d' % k, B, n), Nprime=14356, pure5=12300, a=2056)
    B, n = build([two_level((22, 2), {0: (6, 4, 4, 4, 4)}, 5, rng), from_sizes(L7, 7, rng), from_sizes(L11, 11, rng)], [25, 7, 11])
    ck(show('NH1925-(6,4,4,4,4);2-%d' % k, B, n), Nprime=17440, pure5=15384, a=2056)"""
assert s.count(old) == 1; open('built24.py', 'w').write(s.replace(old, new))
