s = open('test_p88.py').read()
old = "    if o: assert M <= 40\n"
new = old + """    # added after the report (the referee's E1)
    assert M <= 40, ('M <= 40 for every 3-split', C, n, s, M)
    if s in ((7, 1), (5, 2, 1)): assert not ge.any(), ('no signing at a d with 3^j | d', C, n, s)
    if s == (4, 4): assert M <= 36, (C, n, M)
"""
assert s.count(old) == 1; s = s.replace(old, new)
i = s.index("def casebound("); j = s.index("def tree(")
new = '''NONE = ((7, 1), (5, 2, 1))
def casebound(jc, sc, oc, jk, sk, ok):
    """the bound of the proofs for the pair (Lemma P88+ and, added after the report, Remark P88++, the referee's E1); the class with the
    lower split level first (None = never splits = infinity)"""
    INF = 10 ** 6; a = INF if jc is None else jc; b = INF if jk is None else jk
    if a == INF and b == INF: return 0, 'both never split'
    if a == b:
        if sc in NONE or sk in NONE: return 0, 'equal levels, a class (7,1) or (5,2,1)'
        if oc and ok:
            if (4, 2, 2) in (sc, sk): return 576, 'equal levels, both O nonempty, a class (4,2,2)'
            return 704, 'equal levels, both O nonempty, no class (4,2,2)'
        return 320, 'equal levels, an O empty'
    if a > b: sc, sk, oc, ok = sk, sc, ok, oc
    if sc in NONE: return 0, 'lower level %s' % (sc,)
    if sc == (4, 4): return 288, 'lower level (4, 4)'
    if oc == 0: return 320, 'lower level %s with O empty' % (sc,)
    return LOW[sc], 'lower level %s' % (sc,)
'''
s = s[:i] + new + s[j:]
old = "def one(n, C, K, tag=''):"
new = """# two more named pairs, added after the report: equal levels with an O empty (320), and a lower class (4,4) (288)
named.append((27, [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 0, 0, 1, 1]))
named.append((27, [0, 0, 0, 0, 1, 1, 1, 1], [0, 0, 0, 0, 3, 3, 6, 6]))
def one(n, C, K, tag=''):"""
assert s.count(old) == 1; s = s.replace(old, new)
old = "ASSERTED for every pair: pairs <= 752;"
new = """ASSERTED for every class, added after the report (Remark P88++, the referee's E1): M <= 40 for every 3-split; M <= 36 for (4,4); for
  (7,1) and (5,2,1) no signing at all is bad at a d with 3^j | d.  The case bounds are then: 0 if a class (7,1) or (5,2,1) is at the
  lower or at the same level; 288 for a lower class (4,4); 320 if the lower class has O empty, and at equal levels with an O empty;
  576 at equal levels with both O non-empty and a class (4,2,2), 704 without one; 752, 672, 632, 624, 500, 468 otherwise.
ASSERTED for every pair: pairs <= 752;"""
assert s.count(old) == 1; s = s.replace(old, new)
open('test_p88.py', 'w').write(s); print('edited test_p88.py')
