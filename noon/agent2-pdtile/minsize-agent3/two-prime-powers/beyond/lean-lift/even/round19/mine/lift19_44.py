"""agent3, 30 November 2026.  One lift counted: a multiset of nineteen elements of the kind for which even_all19.py finds the
least overlap over all kinds, 44 (kind (3, 'S7', (0, 3, 0, 0, 0, 0, 0)): the three further elements of the class of nine of 11
are single elements of 7; z, the further element of the class of seven of 13, is a single element of 7; the class of three of
17 is three of the four single elements of 5), built by its residues on Z_4849845 (all elements 0 modulo 19: the prime 19 is
not needed), with the parity pattern that even_all19.py printed for that kind.  Writes lift19_44.json for
nineteen/count19_4.py, which counts the multiset modulo L and its lift modulo 2L by a test modulo two primes at every divisor.
Expected by the Walsh transform of even_all19.py: 65526 modulo L and 2*65526 - 44 = 131008 modulo 2L.
usage: lift19_44.py"""
import json
M = 19; S3, S5, S7, K = [0, 1], [2, 3, 4, 5], [6, 7, 8, 9, 10, 11], list(range(12, 19))
A = S7[:3]; z = S7[3]; T17 = S5[:3]
T11 = S3 + S5 + A; T13 = S3 + S5 + [z]
def residues(big, p):
    """the elements of `big` in the class 0, the others in different classes 1, 2, ..."""
    r = {}; k = 0
    for i in range(M):
        if i in big: r[i] = 0
        else: k += 1; r[i] = k
    assert k <= p - 1; return r
R = {3: residues([i for i in range(M) if i not in S3], 3), 5: residues([i for i in range(M) if i not in S5], 5),
     7: residues([i for i in range(M) if i not in S7], 7), 11: residues(T11, 11), 13: residues(T13, 13), 17: residues(T17, 17),
     19: {i: 0 for i in range(M)}}
L = 3 * 5 * 7 * 11 * 13 * 17 * 19
B = []
for i in range(M):
    x = 0
    for p, r in R.items():
        Lp = L // p; x += r[i] * Lp * pow(Lp, -1, p)
    B.append(x % L)
for p, r in R.items(): assert all(B[i] % p == r[i] for i in range(M))
chi = '++---++++++++++++++'; assert len(chi) == M
json.dump({'B': B, 'L': L, 'chi': chi, 'tau': '+' * M}, open('lift19_44.json', 'w'))
print('the multiset on Z_%d, in my numbering (S_3, S_5, S_7, the seven others):' % L, B)
from collections import Counter
for p in (3, 5, 7, 11, 13, 17, 19): print('   classes modulo %d: %s' % (p, sorted(Counter(b % p for b in B).values(), reverse=True)))
print('   z (position %d) is in the class of nine of 11: %s' % (z, z in T11))
