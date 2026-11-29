"""Reader: class sizes of the fifteen-element multiset reduced modulo 15015, against (i) to (vi)."""
from collections import Counter
E15 = [4950, 6440, 7590, 8580, 9303, 9870, 10017, 10731, 11010, 12870, 16590, 17160, 23170, 23310, 23604]
A = [a % 15015 for a in E15]
print('reduced, in the order of the even multiset:', A)
print('distinct elements:', len(set(A)))
single = {}
big = {}
for p in (3, 5, 7, 11, 13):
    c = Counter(a % p for a in A)
    sizes = sorted(c.values(), reverse=True)
    single[p] = sorted(a for a in A if c[a % p] == 1)
    big[p] = sorted(a for a in A if c[a % p] == max(c.values()))
    print('mod', p, 'class sizes', sizes, 'single elements', single[p])
u = single[3]
print('(vi) twelve different:', len(set(u) | set(single[5]) | set(single[7])), 'of', len(u) + len(single[5]) + len(single[7]))
print('class of five modulo 11:', big[11], 'all single at 7:', all(x in single[7] for x in big[11]))
print('class of three modulo 13:', big[13], 'single at 7:', [x in single[7] for x in big[13]], 'single at 5:', [x in single[5] for x in big[13]])
print('parities of the even multiset (element, parity):', [(a % 15015, a % 2) for a in E15])
E14 = [97, 298, 298, 500, 500, 870, 870, 1042, 1072, 1072, 1414, 1414, 1426, 1426]
print('fourteen modulo 945:', sorted(a % 945 for a in E14), 'parities', [a % 2 for a in E14])
print(2023**2 * 14, 8192**2, 2023**2 * 14 < 8192**2)
from fractions import Fraction as F
print(1 - 2*F(2023, 8192), 1 - 2*F(2327, 16384), F(4046,16384), F(4654,32768), F(8092,16384), F(9308,32768), F(17394,131072))
