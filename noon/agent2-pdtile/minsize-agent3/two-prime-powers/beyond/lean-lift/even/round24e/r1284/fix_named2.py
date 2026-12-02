s = open('t_named.py').read()
old = "for tag, n, X, Y, want in named:"
assert s.count(old) == 1
new = '''# (k) the classes X (twelve) and Y (eight) of the multiset known of the row, on Z_8505.  Expected 10896.
from lift25 import XP, YP
named.append(('(k) the classes X, Y of the multiset known of the row:', 8505, [x for x in XP for _ in (0, 1)], [y for y in YP for _ in (0, 1)], 10896))
'''
s = s.replace(old, new + old)
old = " (e) case (C2) with pairs of type B1, on Z_2835 (see below).  Expected 11008."
assert s.count(old) == 1
s = s.replace(old, old + "\n (k) the classes X and Y of the multiset known of the row (Z_8505).  Expected 10896.")
open('t_named.py', 'w').write(s)
