"""agent3, 1 December 2026.  Twenty-two elements on an even modulus: can twice the odd count be reached on Z_(2n') by
lifting the record of Z_93555?  On Z_(2n') (n' odd) an element b' has a residue b modulo n' and a parity; a signing eps is
bad at 2d (d | n') exactly if the signing eps_b·(-1)^(b') is bad at d.  So with P the set of the elements of odd parity,
Bad(B') = Bad(B) ∪ flip_P(Bad(B)), and |Bad(B')| = 2·|Bad(B)| − c(P), c(P) = |Bad(B) ∩ flip_P(Bad(B))|.
c is the autocorrelation of the indicator of Bad(B) under XOR, computed for all P at once by a Walsh–Hadamard transform.
usage: twice22.py"""
import sys, numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
from exactn import count
N = 93555
pairs = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
B = sorted(pairs + pairs); m = len(B); assert m == 22
total, first, bad = count(B, N)[:3]
print('the record on Z_%d: %d bad signings of %d' % (N, total, 1 << m)); assert total == 836930
f = np.asarray(bad, dtype=np.int64).reshape(-1).copy(); assert f.size == 1 << m and int(f.sum()) == total
def wht(a):
    h = 1
    while h < a.size:
        a = a.reshape(-1, 2, h); x = a[:, 0, :] + a[:, 1, :]; y = a[:, 0, :] - a[:, 1, :]
        a = np.stack((x, y), axis=1).reshape(-1); h *= 2
    return a
F = wht(f.copy()); c = wht(F * F); assert (c % (1 << m) == 0).all(); c //= (1 << m)
assert int(c[0]) == total
cm = c.copy(); cm[0] = 1 << 62
k = int(cm.min()); where = np.flatnonzero(cm == k)
print('least |Bad ∩ flip_P(Bad)| over P ≠ ∅: %d, at %d sets P; so the most on Z_%d by a lift of this multiset: %d (twice the odd count is %d)' % (k, len(where), 2 * N, 2 * total - k, 2 * total))
for P in where[:6]:
    bits = [i for i in range(m) if (int(P) >> i) & 1]
    print('   P = elements number', bits, ': sizes', len(bits), '; the lifted multiset on Z_%d:' % (2 * N), sorted((b if ((b % 2 == 1) == (i in bits)) else b + N) for i, b in enumerate(B)))
vals, cnt = np.unique(cm[cm < (1 << 62)], return_counts=True)
print('the five smallest values of c with the number of sets P:', [(int(v), int(n)) for v, n in zip(vals[:5], cnt[:5])])
np.save('c-first.npy', where[:1000])
