# one-off edit: m_row3.py = m_row2.py with (1) a hand-built multiset of the row in which N_5(C u Y) and N_5(C u Z) are
# empty and S' is large, (2) the record "largest |S'| when N_5(A) and N_5(A') are empty", (3) a climb on that (mode climbS0)
s = open("m_row3.py").read()
a = "]\n\ndef crt(res, mods):"
assert s.count(a) == 1
s = s.replace(a, ' ("referee: N_5(A) empty, (10,1^6) at 7 and (12,1,1,1,1) at 5 in A", 105, [0, 0, 15, 30, 45, 60, 75, 90, 21, 42, 63, 84, 70, 70, 70, 70, 35, 35, 35, 35]),\n' + a)
b = "    WY, nA = W_of(NA); WZ, nAp = W_of(NAp)\n"
assert s.count(b) == 1
s = s.replace(b, b + '''    def n5of(A):
        i1, fulls, rest = live5(A, n)
        return 0 if i1 is None else int((bad_at(A, 5 ** i1, 8) & (TOT8 != 0)).sum())
    n5A = n5of(C + Y); n5Ap = n5of(C + Z)
    if n5A == 0 and n5Ap == 0:
        rec("|S'| when N_5(A) and N_5(A') are empty", nS, B, n, (nA, nAp, WY, WZ))
        chk(nA <= 96 and nAp <= 96, "N_5 empty and more than 96", nA, nAp)
        chk(WY <= 576 and WZ <= 576, "N_5 empty and W > 576", WY, WZ)
''')
c = "from f8_t import bad_at, divisors, v_p, signs, one_group5, split3\n"
assert s.count(c) == 1
s = s.replace(c, "from f8_t import bad_at, divisors, v_p, signs, one_group5, split3, live5\n")
d = '    info = {"out": out,'
assert s.count(d) == 1
s = s.replace(d, '    info = {"S0": (nS if (n5A == 0 and n5Ap == 0) else -1), "out": out,')
e = '    key = "S" if mode == "climbS" else "out"\n'
assert s.count(e) == 1
s = s.replace(e, '    key = {"climbS": "S", "climbS0": "S0"}.get(mode, "out")\n    if mode == "climbS0": NAMED[:] = NAMED[-1:]\n')
f = "    starts = [(n, B) for _, n, B in NAMED]\n"
assert s.count(f) == 1
open("m_row3.py", "w").write(s)
print("edited m_row3.py")
