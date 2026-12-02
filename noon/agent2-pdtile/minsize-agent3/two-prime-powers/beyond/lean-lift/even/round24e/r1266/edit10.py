s = open('t_s.py').read()
old = """ASSERTS for each multiset: the cover and that its four pieces are pairwise disjoint apart from S' and III deg with N'
(counted: Bad minus F_0 = E + |S' u III deg u N'|); |E| = 392480;"""
new = """ASSERTS for each multiset: the cover as an equality of sets (Bad minus F_0 = E u S' u III deg u N'(B); the pieces need
not be disjoint: the overlaps of E with III deg and with N'(B) are counted and printed.  Until the first reports this
head and the program asserted that E is disjoint from the three other pieces, which is false on a modulus with 9);
|E| = 392480;"""
assert s.count(old) == 1
open('t_s.py', 'w').write(s.replace(old, new))
