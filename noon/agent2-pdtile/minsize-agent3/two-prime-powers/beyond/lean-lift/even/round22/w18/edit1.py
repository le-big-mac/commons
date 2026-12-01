t = open('test_w18.py').read()
old = """            if not all(u[2] for u in un) and s > nonpure[0]: nonpure[0] = s; nonpure[1] = (sorted(C), (nX, nY, nZ))
"""
new = """            if not all(u[2] for u in un) and s > nonpure[0]: nonpure[0] = s; nonpure[1] = (sorted(C), (nX, nY, nZ))
            k7 = sum(1 for u in un if not u[2])
            if k7: applied["(6,6,6) with %d unions that have a signing of N' with a sum other than +-10" % k7] += 1
            assert r["S'"] <= (36, 32, 26, 54)[k7], ('Proposition 7 (e)', C, n, r["S'"], k7)
            if k7 == 3 and s > 0: applied["(6,6,6) with three such unions and s_C > 0"] += 1
"""
assert old in t; t = t.replace(old, new)
t = t.replace("s <= 80, ('Proposition 7', C, n)", "s <= 54, ('Proposition 7', C, n)")
t = t.replace("           (d): |S'| <= 36 if every signing of N' of the three unions has eleven equal signs",
              "           (d): |S'| <= 36 if every signing of N' of the three unions has eleven equal signs; (e): |S'| <= 32, 26, 54 if one, two, three unions have a signing of N' with another sum")
t = t.replace("s_C <= 36 if n_1 = n_2 = n_3 = 8; s_C <= 80;", "s_C <= 36 if n_1 = n_2 = n_3 = 8; s_C <= 54;")
t = t.replace("(6, 6, 6): 8528}", "(6, 6, 6): 8486}")
open('test_w18.py', 'w').write(t)
m = open('test_m.py').read()
old = "        for sv in np.unique(sm[Np & ~N5]): cnt['a sum of such a signing: +-%d' % int(sv)] += 1\n"
new = old + "        assert all(int(sv) in (2, 12) for sv in np.unique(sm[Np & ~N5])), (U, m)      # Lemma M': sum +-2 or +-12\n"
assert old in m; m = m.replace(old, new)
m = m.replace('5^(i_1) (i_1 the first live level of 5; none bad there if 5 has no live level) exactly if it has eleven equal signs.',
              "5^(i_1) (i_1 the first live level of 5; none bad there if 5 has no live level) exactly if it has eleven equal signs;\nand (Lemma M') a signing of N' that is not bad at 5^(i_1) has sum +-2 or +-12.")
open('test_m.py', 'w').write(m)
print('edited')
