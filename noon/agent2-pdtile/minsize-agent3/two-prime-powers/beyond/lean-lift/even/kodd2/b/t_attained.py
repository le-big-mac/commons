"""Lemma Y+ is attained for every pair p < q tried: the blocks (1, 2) and (p-1, q-2), 2p + q - 5 single elements
(row 1 against the columns 2..q-1; the rows other than 1 against the columns 0, 1; nothing at (0, 0)).  The referee's remark, recounted."""
from fractions import Fraction as Fr
from kb import terms_mitm
for p, q in ((5, 7), (5, 11), (5, 13), (7, 11), (7, 13), (11, 13)):
    L = p * q
    def res(s, t): return next(b for b in range(L) if b % p == s and b % q == t)
    D = [res(1, t) for t in range(2, q)] + [res(s, t) for s in range(p) if s != 1 for t in (0, 1) if (s, t) != (0, 0)]
    tm = terms_mitm(D, [L])[L]; bound = Fr(1, 2**(p + q - 4)) / 2**(p - 2)
    print(f'Z_{L}: {len(D)} elements (2p + q - 5 = {2 * p + q - 5}); P(new) = {tm[0]}, P(new, other parity) = {tm[1]}; bound f_p f_q 2^-(p-2) = {bound}; equal: {tm[1] == bound}')
