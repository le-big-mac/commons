"""agent3, 29 November 2026.  T14's multisets recounted by my own counter (fourteen/count14.py: all signings, every
divisor, reduction modulo the cyclotomic polynomials) and, for the one on Z_945 whose modulus is not squarefree, by
nothing else of mine; the squarefree-only counter of apart/check_mixed.py does not apply."""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
from count14 import count
for name, B, n, want in (("T14's multiset on Z_945 (seven pairs)", [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], 945, 4046),
                         ("T14's multiset on Z_135 (seven pairs)", [19, 19, 28, 28, 51, 51, 56, 56, 112, 112, 115, 115, 118, 118], 135, 4044),
                         ("T12's multiset on Z_135", [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110], 135, 4038)):
    c = count(B, n); print('%s: %d bad signings of 16384 (the text has %d): %s' % (name, c, want, 'EQUAL' if c == want else 'DIFFERENT'))
from collections import Counter
B = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
for q in (3, 9, 27, 5, 7): print('   classes modulo %d:' % q, sorted(Counter(b % q for b in B).values(), reverse=True))
