s = open('test_p88.py').read()
old = """        if oc and ok:
            if (4, 2, 2) in (sc, sk): return 576, 'equal levels, both O nonempty, a class (4,2,2)'
            return 704, 'equal levels, both O nonempty, no class (4,2,2)'
"""
new = """        if oc and ok: return 448, 'equal levels, both O nonempty (448: the largest value of the sum over the list of Lemma S8; sixth run)'
"""
assert s.count(old) == 1; s = s.replace(old, new)
open('test_p88.py', 'w').write(s)
t = open('tables884.py').read()
old = "print('Remark P88++ (the referee\\'s E1) by case:', e1); assert list(e1.values()) == [0, 320, 288, 320]\n"
new = old + """corners = {(6, 2): [(4, 40)], (5, 3): [(8, 6)], (6, 1, 1): [(8, 0), (0, 8)], (4, 3, 1): [(6, 0)], (4, 2, 2): [(8, 24)], (3, 3, 2): [(6, 4)]}   # (|O|, M) of Lemma S8, at their largest
eq = max((o1 * o2 + o2 * m1 + o1 * m2, a, b) for a in corners for b in corners for o1, m1 in corners[a] for o2, m2 in corners[b])
print('equal levels, both O non-empty: the largest value of |O_C||O_K| + |O_K| M_C + |O_C| M_K over the list of Lemma S8 is %d (at %s and %s)' % eq); assert eq[0] == 448
"""
assert t.count(old) == 1; t = t.replace(old, new)
open('tables884.py', 'w').write(t); print('edited')
