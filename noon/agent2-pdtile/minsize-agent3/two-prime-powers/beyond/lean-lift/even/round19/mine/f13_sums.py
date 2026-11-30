"""agent3, 30 November 2026.  The sums of the signs of the signings of F_11({3,5}) and F_13({3,5}) in the nineteen-element
text's Theorem 2 (its definition of F_q(P; v, e): one sign v on the single elements of q, e_p on S_p, and the class T_q
has sum v + 3 e_3 + 5 e_5), counted over all signings of nineteen elements for one kind.  The text's Theorem 2 lists
for F_13({3,5}) "sums ±21, ±15, ±11, ±5"; nineteen signs cannot add up to 21.  usage: f13_sums.py"""
import itertools, collections
import numpy as np
import even_all19 as E
S3, S5, S7, K, M = E.S3, E.S5, E.S7, E.K, E.M
A = S7[:3]; z = S7[3]
for q, T in ((11, S3 + S5 + A), (13, S3 + S5 + [z])):
    Sq = [i for i in range(M) if i not in T]; sT = E.ssum(T); c = collections.Counter(); n = 0
    for v, e3, e5 in itertools.product((1, -1), repeat=3):
        m = E.const(Sq, v) & E.const(S3, e3) & E.const(S5, e5) & (sT == v + 3 * e3 + 5 * e5)
        k = int(m.sum()); n += k
        if k: c[int(E.TOT[m][0])] += k; assert len(set(E.TOT[m].tolist())) == 1
        print('  q = %d, (v, e_3, e_5) = (%+d, %+d, %+d): the formula\'s sum %+d, signings %d' % (q, v, e3, e5, q * v + 3 * e3 + 5 * e5, k))
    print('F_%d({3,5}): %d signings; by the sum of the signs: %s' % (q, n, sorted(c.items())))
