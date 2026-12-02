# one-off: b24b.py = my b24.py with a third multiset "alt2" (both pairs into ONE class of two of C modulo 7: B is (6,4,4,4,2,2,2) modulo 7), run alone
s = open('b24.py').read()
old = 'for name, B in (("rec", rec), ("alt", alt)):'
assert s.count(old) == 1
new = 'alt2 = altC + [crt([b % 6075, twos[0]], [6075, 7]) for b in P + P2]\nfor name, B in (("alt2", alt2),):'
open('b24b.py', 'w').write(s.replace(old, new))
