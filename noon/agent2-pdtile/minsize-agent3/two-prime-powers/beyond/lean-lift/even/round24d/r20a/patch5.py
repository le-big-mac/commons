s = open('frame24.py').read()
a = "                    assert n % 25 == 0 and n % 7 == 0 and n % 11 == 0\n"
b = """                    assert n % 467775 == 0, 'Remark R24\\'\\' (5): the modulus'
                    a11 = [a_ for a_ in range(1, v(11, n) + 1) if classes(B, 11 ** a_) == [4] + [2] * 10][0]
                    r11 = set(x % 11 ** a11 for x in P + Pb)
                    assert len(r11) == 1 and sum(1 for x in B if x % 11 ** a11 in r11) == 4, 'Remark R24\\'\\' (3): the class of four modulo 11^a'
                    assert (P[0] - P[1]) % 243 == 0 and (Pb[0] - Pb[1]) % 243 == 0, 'Remark R24\\'\\' (6): the pairs modulo 3^5'
                    assert splitC == [8, 6, 6] and nZ == 31848, 'Remark R24\\'\\' (4)'
                    res['equality'] = True
"""
assert a in s
s = s.replace(a, b)
open('frame24.py', 'w').write(s)
print('RESULT: frame24.py patched (more assertions where 501954 occurs)')
