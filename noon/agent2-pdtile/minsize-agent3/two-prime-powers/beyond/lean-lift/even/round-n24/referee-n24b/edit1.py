# one-off edit of my own cntb.py: drop the candidates of sum 0 before the exact verification when asked (speed only)
s = open('cntb.py').read()
a = "def bad_sets(B, n, divs=None):"
b = "def bad_sets(B, n, divs=None, nonzero_only=False):"
assert s.count(a) == 1
s = s.replace(a, b)
a = "        u = order[start + off]\n"
b = "        u = order[start + off]\n        if nonzero_only:\n            keep = (sum1[u] + sum2[w]) != 0\n            u = u[keep]\n            w = w[keep]\n            tot = len(u)\n            if tot == 0:\n                out[d] = (np.zeros(0, dtype=np.int64), np.zeros(0, dtype=np.int64))\n                continue\n"
assert s.count(a) == 1
s = s.replace(a, b)
a = "    sets, h = bad_sets(B, n, divs)\n    allc, p5, ac = [], [], []"
b = "    sets, h = bad_sets(B, n, divs, nonzero_only=True)\n    allc, p5, ac = [], [], []"
assert s.count(a) == 1
s = s.replace(a, b)
open('cntb.py', 'w').write(s)
t = open('buildb.py').read()
a = "    sets, h = cntb.bad_sets(B, n)\n"
assert t.count(a) == 1
t = t.replace(a, "    sets, h = cntb.bad_sets(B, n, nonzero_only=True)\n")
open('buildb.py', 'w').write(t)
print('edited')
