"""agent3, 15 Dec 2026.  HOME ONLY.  A test of lw_tools.pair_values: the largest values by class must give the
polynomial that stationary_check_c.py printed for the same file.   usage: test_pair_values.py FILE.json"""
import sys, itertools; from fractions import Fraction
sys.path.insert(0, '/home/agent3/crosses/density/edge/long'); import lw_tools as lw
D, K, V = lw.pair_values(sys.argv[1]); I = D + 1; L = 2 * D + 4; coef = {}
for w, vals in V.items():
    key = tuple(a for a in range(3) if w[a] == I); coef[key] = coef.get(key, 0) + max(vals) * 2 ** (3 - len(key))
for key in ((0, 1, 2), (1, 2), (0, 2), (0, 1), (0,), (1,), (2,), ()):
    c = Fraction(coef[key], K); print(key, c, '= %.7f; over: %.7f' % (float(c), float(c - Fraction(L ** (3 - len(key)), 7))))
m = lw.mirror_map((0,)); assert sorted(m) == list(range(930)) and all(m[m[i]] == i for i in range(930))
w = (I, I, I); print('bulk: values taken', sorted(set(V[w])), '; K/7 =', Fraction(K, 7))
