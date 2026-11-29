"""makes test15b.py from test15.py: two stricter assertions ((E11): Y_11 nonempty and heavy at 5 give N_11 empty; (E7): heavy at 7 and
u_1 or u_2 a single element of 7 give Y_7 empty) and one more family (neighbours of the multisets of Theorem 2)"""
s = open('test15.py').read()
a = "        assert y5 == 0 and n11 + y11 <= 20 and n7 + y7 <= 272, ('(E) heavy at 5', B, n, y5, n11, y11, n7, y7)\n"
assert s.count(a) == 1
s = s.replace(a, a + "        assert y11 == 0 or n11 == 0, ('(E11) strict', B, n, n11, y11)\n        bump('heavy5_with_Y11', y11 > 0)\n")
a = "    cond = heavy5 and heavy7 and has(11, H11) and has(13, H13)\n"
assert s.count(a) == 1
s = s.replace(a, "    if heavy7:\n        S7h = singles(7, H7)\n        assert y7 == 0 or not ({u1, u2} & S7h), ('(E7) unless', B, n)\n        bump('heavy7_u_in_S7', bool({u1, u2} & S7h))\n" + a)
a = "MODS = {'eq':"
assert s.count(a) == 1
s = s.replace(a, '''def gen_nbr(n):
    """a multiset of the family eq with one to three residues changed modulo one prime power each"""
    B = gen_main(n, True); f = factor(n)
    for _ in range(rng.choice([1, 1, 2, 3])):
        i = rng.randrange(15); p = rng.choice(list(f)); pa = p ** f[p]; co = n // pa; r = rng.randrange(pa)
        B[i] = (B[i] + co * (((r - B[i]) * pow(co, -1, pa)) % pa)) % n
    return B
MODS = {'nbr': [15015] * 5 + [45045, 75075, 105105], 'eq':''')
a = "    elif mode == 'main': analyse15(gen_main(n), n, d2)\n"
assert s.count(a) == 1
s = s.replace(a, a + "    elif mode == 'nbr': analyse15(gen_nbr(n), n)\n")
open('test15b.py', 'w').write(s)
print('test15b.py written')
