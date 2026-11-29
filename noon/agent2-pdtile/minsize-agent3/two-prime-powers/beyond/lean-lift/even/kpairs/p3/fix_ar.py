s = open('after_referee.py').read()
old1 = "assert dn(T3S) == '0.003710353145' and dn(T3A) == '0.007235209736' and dn(Fr(4, 3) * (Fr(1, 8) + T3S), 10) == '0.1716138041' or True\n"
old2 = "assert T3S12 == '0.003710353145' and T3A12 == '0.007235209736', (T3S12, T3A12)\n"
assert s.count(old1) == 1 and s.count(old2) == 1
s = s.replace(old1, "").replace(old2, "assert T3S12 == '0.003710353145' and T3A12 == '0.007235209735' and K0 == '0.1716138041', (T3S12, T3A12, K0)   # digits cut off, not rounded\n")
open('after_referee.py', 'w').write(s)
