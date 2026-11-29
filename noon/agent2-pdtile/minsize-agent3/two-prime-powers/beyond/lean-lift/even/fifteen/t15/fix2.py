s = open('test15.py').read()
a = "    bump('Y_nonempty', bool(Y.any())); mx('max_Y5', y5)"
assert s.count(a) == 1
s = s.replace(a, "    bump('Y7_20_heavy7' if heavy7 else 'Y7_20_not_heavy7', y7 == 20); bump('Y11_2', y11 == 2); bump('Y5_32', y5 == 32); bump('Y5_30', y5 == 30)\n" + a)
a = "    coord = rng.random() < 0.6\n"
assert s.count(a) == 1
s = s.replace(a, a + "    if 7 in f and 5 in f and rng.random() < 0.15:   # (5,4,1^5) at 7; modulo 5 the class of four and one single element a full group\n        cols[7] = place(7, f[7], [[5, 4] + [1] * 5], pi); four = pi[5:9]\n        cols[5] = place(5, f[5], [[10, 1, 1, 1, 1]], [i for i in pi if i not in four] + four)\n        for p in f:\n            if p not in cols: cols[p] = tree_digits(rng, range(m), p, f[p], rng.randint(0, f[p] - 1), 0.6)\n        return assemble(cols, n, m)\n")
open('test15.py', 'w').write(s)
