# mkstart.py -- start files for walk2.py
import sys
def crt2(r, q, s, p):
    for x in range(r, q * p, q):
        if x % p == s: return x
# sixteen elements, 3-split (6,6,4): the classes of six split at the levels of 9 and of 27 as (2,2,2), four equal elements;
# residues modulo 5 as in the author's control of test_b16 (classes (4,3,3,3,3) modulo 5)
K1 = [(0, 0), (0, 0), (3, 3), (3, 1), (6, 4), (6, 2)]
K2 = [(1, 0), (1, 0), (10, 1), (10, 4), (19, 2), (19, 3)]
K3 = [(2, 2), (2, 3), (2, 1), (2, 4)]
C = [crt2(r, 81, s, 5) for r, s in K1 + K2 + K3]
open('start664-405.txt', 'w').write(repr((405, C)) + '\n')
C7 = [crt2(x, 405, 0, 7) for x in C]
open('start664-2835.txt', 'w').write(repr((2835, C7)) + '\n')
print(C, C7)
