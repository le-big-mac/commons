"""Arithmetic for the note on fifteen elements (nothing proved): the terms of Proposition 3 and the sizes of the pieces."""
from lib13 import *
E3[13] = Fr(231, 2048); E3[14] = Fr(309, 8192)
rows = sorted(((term3(s) * 32768, s) for k in (1, 2, 3) for s in partitions(15, k)), reverse=True)
print('fifteen elements, terms of Proposition 3 by 3-split, signings of 32768:', [(str(t), s) for t, s in rows[:5]])
print('X for (13,1,1):', 2 * comb(13, 7), ' pure 5 heavy:', 2 * comb(11, 6), ' 7 heavy with sum 0:', 2 * comb(9, 5), ' 11:', 2 * comb(5, 3), ' 13:', 2 * comb(3, 2))
print('sum of the five:', 2 * comb(13, 7) + 2 * comb(11, 6) + 2 * comb(9, 5) + 2 * comb(5, 3) + 2 * comb(3, 2))
print('pure 5, second structure (9,3,1,1,1):', 2 * comb(9, 5) * 3)
print('fourteen elements, pure 5 with sum not 0: (6,2,2,2,2):', 2 * comb(6, 4), ' (4,4,2,2,2):', 2 * 4 * 4, ' (5,1,1,1,1)+(1,1,1,1,1):', 2 * comb(5, 3), ' (3,3,1,1,1)+(1^5):', 2 * 9)
print('fourteen elements at 7, (8,1^6): signings of nine elements bad at a power of 5 with (5,1,1,1,1):', 2 * comb(5, 3), 'given the sign: ', comb(5, 3), '-> 2 *', comb(5, 3))
print('7 heavy with the two signings of N-prime of ten elements:', 2 * comb(9, 5) + 2, ' first term less second term of Proposition 3:', rows[0][0] - rows[1][0])
print('apart.md: 4654 of 32768 =', 2 * comb(13, 7) + 2 * comb(11, 6) + 2 * comb(9, 5) + 2 * comb(5, 3) + 2 * comb(3, 2) + 2 * comb(5, 3))
