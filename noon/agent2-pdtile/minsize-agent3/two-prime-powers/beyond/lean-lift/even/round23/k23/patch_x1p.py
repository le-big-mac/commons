"""Role K23, after the referee's report.  Makes the new version of test_m23.py: the assertion of (X1') (a signing bad
at a divisor, all levels live, with at least two primes from 11 on, lies in X(B)) and of the referee's middle bounds
947054 ((v) or (vi) fails) and 947018 ((v) fails).  Every old text must stand exactly once."""
s = open('test_m23.as-in-run-16.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)
rep("Z13a = exact.copy(); Z13b = exact.copy(); Qonly = {q: exact.copy() for q in QS}",
    "Z13a = exact.copy(); Z13b = exact.copy(); Qonly = {q: exact.copy() for q in QS}; multi = exact.copy(); ndiv2 = 0")
rep("            if sum(1 for p in fd if p >= 11) == 1: Qonly[q][ix] = True\n",
    "            if sum(1 for p in fd if p >= 11) == 1: Qonly[q][ix] = True\n            else: multi[ix] = True; ndiv2 += 1      # a divisor, all levels live, with at least two primes from 11 on, that has a bad signing\n")
rep("    assert later == 0, (",
    "    assert not (multi & ~pr['X']).any(), (\"(X1'): a signing bad at a divisor, all levels live, with two primes from 11 on, outside X\", B, n)\n    if pr['configX'] is not None: assert (multi == pr['X']).all(), (\"(X1'): in a configuration the signings at such divisors are X\", B, n)\n    x1p['multisets with such a signing'] += bool(multi.any()); x1p['such divisors with a bad signing'] += ndiv2; x1p['of the multisets, in a configuration'] += bool(multi.any()) and pr['configX'] is not None\n    assert later == 0, (")
rep("n_dropped = 0; kinds = {}; pens = {};", "n_dropped = 0; x1p = {'multisets with such a signing': 0, 'such divisors with a bad signing': 0, 'of the multisets, in a configuration': 0}; mid = {'(v) or (vi) fails': [0, 0], '(v) holds, (vi) fails': [0, 0], '(v) fails': [0, 0]}; kinds = {}; pens = {};")
rep("    # Theorem 2 and Proposition T3: the count near the top\n",
    "    if c and not (c11 and c13):                  # the middle case of Theorem 1: the referee's 947054, and 947018 without (v)\n        assert cnt <= 947054, ('the middle bound 947054', B, n, cnt)\n        if not c11: assert cnt <= 947018, ('the bound 947018 without (v)', B, n, cnt)\n        for key, ok in (('(v) or (vi) fails', True), ('(v) holds, (vi) fails', c11), ('(v) fails', not c11)):\n            if ok: mid[key][0] += 1; mid[key][1] = max(mid[key][1], cnt)\n    # Theorem 2 and Proposition T3: the count near the top\n")
rep("print('  plans that the builder could not build",
    "print(\"  ASSERTED ((X1'), the referee's): every signing bad at a divisor, all levels live, with at least two primes from 11 on, lies in X, and in a configuration these signings are X: %s\" % sorted(x1p.items()))\nprint('  ASSERTED (the middle case of Theorem 1, pairwise disjoint): count <= 947054 when (v) or (vi) fails, count <= 947018 when (v) fails: (case, [multisets, largest count met]): %s' % sorted(mid.items()))\nprint('  plans that the builder could not build")
open('test_m23.py', 'w').write(s)
print('written')
