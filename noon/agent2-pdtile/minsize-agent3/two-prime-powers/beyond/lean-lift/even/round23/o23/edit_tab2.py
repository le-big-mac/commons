"""Role O23.  One-off edit of tab23.py: for the levels of 5 of twenty-two elements the count "three levels" is
replaced by the set T(D, i) (T20's, Lemma C20 (5)): the lowest level by Tool 1, all higher levels together by the
classes modulo 5^i."""
s = open('tab23.py').read()
old1 = "LEV5_22 = 3                                                      # at most three levels of 5 have signings (the proof)\n"
assert s.count(old1) == 1
new1 = '''OM5OUT = {u: (OM5[u] if u % 2 else {10: 2, 12: 8, 14: 34}.get(u, 0)) for u in range(1, 15)}   # the largest |P5 outside "sum 0"| of u elements
def tb(sizes):
    """the classes modulo 5^i have the sizes given: a bound for the signings outside "sum 0" whose restriction to
    every class c lies in P5(c): some class has a restriction outside "sum 0" """
    tot = 0
    for j, c0 in enumerate(sizes):
        w = OM5OUT[c0]
        for k, c in enumerate(sizes):
            if k != j: w *= OM5[c]
        tot += w
    return tot
TB_22 = {p: tb(p) for k in range(5, 12) for p in partitions(22, k) if min(p) >= 2}
TMAX_22 = max(TB_22.values())
'''
s = s.replace(old1, new1)
old2 = "N22C = LEV5_22 * PURE5_22 + LIVE7_22 * PL7_22 + DREST\n"
assert s.count(old2) == 1
s = s.replace(old2, "N5_22 = PURE5_22 + TMAX_22                                       # |N_5(D) outside \"sum 0\"|\nN22C = N5_22 + LIVE7_22 * PL7_22 + DREST\n")
old3 = '''    print("twenty-two elements, crude (Lemma N22c): |N'(D)| <= %d * %d + %d * %d + %d = %d; (O2) with it: %d + %d = %d, below %d by %d" % (LEV5_22, PURE5_22, LIVE7_22, PL7_22, DREST, N22C, CASE_NOT5_0, N22C, CASE_NOT5_0 + N22C, TARGET, TARGET - CASE_NOT5_0 - N22C))'''
assert s.count(old3) == 1
new3 = '''    print('twenty-two elements, crude: the levels of 5 above the lowest one with a signing outside sum 0, by the classes modulo 5^i (all of at least two elements, at least five classes):', top(TB_22, 6))
    print("twenty-two elements, crude (Lemma N22c): |N'(D)| <= (%d + %d) + %d * %d + %d = %d; (O2) with it: %d + %d = %d, below %d by %d" % (PURE5_22, TMAX_22, LIVE7_22, PL7_22, DREST, N22C, CASE_NOT5_0, N22C, CASE_NOT5_0 + N22C, TARGET, TARGET - CASE_NOT5_0 - N22C))'''
s = s.replace(old3, new3)
open('tab23.py', 'w').write(s)
