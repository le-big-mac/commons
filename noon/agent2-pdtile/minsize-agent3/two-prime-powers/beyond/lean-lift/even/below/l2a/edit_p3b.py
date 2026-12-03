# edit_p3b.py -- p3_consts.py: the comparison (U0), b(r) >= Z(r) for the even table sizes (used for the signs of the
# constants in the family functions).
s = open('p3_consts.py', encoding='utf-8').read()
a = "ok1 = all(4 * (N.b[r] - tl.Z(r)) <= tl.Z(r) for r in ev)\n"
b = ("ok0 = all(N.b[r] >= tl.Z(r) for r in ev)\n"
     "print('  U0  b(r) >= Z(r) for every even r <= 200: %s' % ok0)\n" + a)
assert s.count(a) == 1
s = s.replace(a, b)
a = "allok = ok1 and ok2 and ok3 and ok4 and ok5 and ok6 and nu <= hl.NU1"
assert s.count(a) == 1
s = s.replace(a, "allok = ok0 and ok1 and ok2 and ok3 and ok4 and ok5 and ok6 and nu <= hl.NU1")
a = "the six comparisons (U1) to (U6) hold"
assert s.count(a) == 1
s = s.replace(a, "the comparisons (U0) to (U6) hold")
open('p3_consts.py', 'w', encoding='utf-8').write(s)
h = open('hand_lib.py', encoding='utf-8').read()
a = "NU1 = F(1, 40)            # NP(r) <= Z(r)/40 for every even r (table: checked by p3_consts.py; above 200: nu)\n"
assert h.count(a) == 1
h = h.replace(a, "NU1 = F(1, 40)            # NP(r) <= Z(r)/40 for every even r (table: checked by p3_consts.py; above 200: nu)\n"
              "if _os.environ.get('NU1M'):   # for part 7 only: another constant of (U4), in thousandths\n"
              "    NU1 = F(int(_os.environ['NU1M']), 1000)\n")
open('hand_lib.py', 'w', encoding='utf-8').write(h)
print('edited p3_consts.py and hand_lib.py')
