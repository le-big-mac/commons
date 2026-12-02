from gen1 import crt
import itertools
n = 1785
C = [630, 651, 63, 1260, 672, 84, 1281, 693, 105, 1302, 126, 1323, 1326, 735, 147, 153, 756, 765, 1377, 816]
p1, p2 = 85, 49
for pat in itertools.product([0, 1], repeat=3):
    q = crt([2] + [(p1 if a == 0 else p2) % m for a, m in zip(pat, (5, 7, 17))], [3, 5, 7, 17])
    q2 = crt([2] + [(p2 if a == 0 else p1) % m for a, m in zip(pat, (5, 7, 17))], [3, 5, 7, 17])
    print('U22 multiset, P\' crossed by pattern %s at (5,7,17) | %d | %s' % (pat, n, ' '.join(map(str, C + [p1, p2, q, q2]))))
