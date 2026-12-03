# edit_p3.py -- edit of p3_consts.py for the second form of hand_lib.py: the sixth comparison (U6) on the table, and K2.
s = open('p3_consts.py', encoding='utf-8').read()
a = """print('  the same five above 200 by the hypothesis:"""
b = """od101 = range(101, 200, 2)
ok6 = all(4 * N.b[r] <= 3 * tl.M(r) and 20 * N.os[r] <= 11 * tl.M(r) for r in od101)
print('  U6  b(r) <= (3/4) M(r) and os(r) <= (11/20) M(r) for every odd r from 101 to 199: %s; largest b(r)/M(r) = %s; largest os(r)/M(r) = %s' % (
    ok6, top([(r, F(N.b[r], tl.M(r))) for r in od101]), top([(r, F(N.os[r], tl.M(r))) for r in od101])))
print('  the same five above 200 by the hypothesis:"""
assert s.count(a) == 1
s = s.replace(a, b)
a = "allok = ok1 and ok2 and ok3 and ok4 and ok5 and nu <= hl.NU1"
assert s.count(a) == 1
s = s.replace(a, "allok = ok1 and ok2 and ok3 and ok4 and ok5 and ok6 and nu <= hl.NU1")
a = "    if name in ('K1', 'KB'):"
assert s.count(a) == 1
s = s.replace(a, "    if name in ('K1', 'K2', 'KB'):")
a = "print('  every hand constant within its bound, and the five uniform constants hold: %s' % allok)"
assert s.count(a) == 1
s = s.replace(a, "print('  every hand constant within its bound, and the six comparisons (U1) to (U6) hold: %s' % allok)")
open('p3_consts.py', 'w', encoding='utf-8').write(s)

s = open('d_room.py', encoding='utf-8').read()
a = """for name, coef in (('H4', 1 + 2 * hl.sq(F(3, 2)) + hl.sq(hl.THETA * F(603, 102 * 500))), ('H5', F(1)), ('H6a1', F(1)),
                   ('H6a2', F(1)), ('H6b', 1 + hl.sq(F(10)))):"""
b = """for name, coef in (('H4', 1 + 2 * hl.sq(F(3, 2)) + hl.sq(hl.THETA * F(603, 102 * 500))), ('H5', F(1)), ('H6a1', F(1)),
                   ('H6a2', F(1)), ('H6b1', 1 + hl.sq(F(10))), ('H6b2', 1 + hl.sq(F(20)))):"""
assert s.count(a) == 1
s = s.replace(a, b)
a = """r20 = hl.sq(F(20, 19)); rho1 = hl.sq(F(3 * 602, 2 * 601))
for name, tgt, coef in (('H6a1', hl.UB, r20 / 573), ('H6a2', hl.UB, r20 / 1921), ('J4a', hl.VB, F(1, 601) + rho1 / 201),
                        ('J5o1', hl.WB, F(1, 601))):"""
b = """r20 = hl.sq(F(20, 19)); r40 = hl.sq(F(40, 39)); rho1 = hl.sq(F(3 * 602, 2 * 601))
for name, tgt, coef in (('H6a1', hl.UB, r20 / 573), ('H6a2', hl.UB, r40 / 3941), ('J4a', hl.VB, F(1, 601) + rho1 / 401),
                        ('J5o1', hl.WB, F(1, 601))):"""
assert s.count(a) == 1
s = s.replace(a, b)
a = """print('hand constants: how far the 0.85 of Lemma Uo may grow (all else fixed)')"""
b = """print('hand constants: how far the constant term 0.190110 of ubar may grow (all else fixed): H6a1 %.6f, H6a2 %.6f, J4a %.6f' % (
    float((hl.UB - con['H6a1']) / hl.sq(F(20, 19))), float((hl.UB - con['H6a2']) / hl.sq(F(40, 39))),
    float((hl.VB - con['J4a']) / (1 + hl.sq(F(3 * 602, 2 * 601))))))
print('hand constants: how far the 0.85 of Lemma Uo may grow (all else fixed)')"""
assert s.count(a) == 1
s = s.replace(a, b)
open('d_room.py', 'w', encoding='utf-8').write(s)

s = open('t2_other.py', encoding='utf-8').read()
a = """    it = tl.splits(m) if mode == 'all' else grid(m)
    for sp in it:
        if sp in seen or not tl.parity_ok(sp):
            continue
"""
b = """    it = grid(m) if mode == 'grid' else tl.splits(m)
    for sp in it:
        if sp in seen or not tl.parity_ok(sp):
            continue
        if mode == 'mixed':          # only the rows of three classes of which one has the other parity, none of one element
            if len(sp) != 3 or sp[2] == 1 or len(set(t % 2 for t in sp)) != 2:
                continue
"""
assert s.count(a) == 1
s = s.replace(a, b)
a = "# usage: t2_other.py circ|star NU_NUMERATOR all|grid SIZE [SIZE ...]"
assert s.count(a) == 1
s = s.replace(a, "# usage: t2_other.py circ|star NU_NUMERATOR all|grid|mixed SIZE [SIZE ...]\n"
              "# (mixed: every row of three classes of which one has a parity other than the two others, the cases H6 and J4)")
a = "        seen.add(sp)\n"
assert s.count(a) == 1
s = s.replace(a, "        if mode == 'grid':\n            seen.add(sp)\n")
open('t2_other.py', 'w', encoding='utf-8').write(s)
print('edited three programs')
