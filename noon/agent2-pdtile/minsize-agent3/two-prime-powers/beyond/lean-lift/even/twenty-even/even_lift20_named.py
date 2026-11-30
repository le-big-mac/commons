"""agent3, 30 November 2026.  The least overlap for ONE multiset of ten pairs on Z_2835 given by its pairs (item 2 of
expect-even20.md: the placement of 29 November, the picture's marking for twenty marks).  The routines are even_lift20.py's
(imported by running its first part).   usage: even_lift20_named.py b1,...,b10"""
import sys
src = open('even_lift20.py', encoding='utf-8').read().split("if sys.argv[1] == 'family':")[0]
argv = sys.argv; sys.argv = [argv[0], 'none']; exec(src); sys.argv = argv
B = [int(x) for x in sys.argv[1].split(',')]; assert len(B) == 10
bad = bad_rows(B, divisors(L)); tot = int(WT[bad].sum()); f, A = overlaps(bad); assert int(f.sum()) == tot == int(A[0])
m = int(A.min()); k = int((A == m).sum())
print('pairs at %s on Z_%d: %d bad signings; least overlap over all 1048576 parity patterns: %d (for %d patterns; one: %s)' % (sorted(B), L, tot, m, k, format(int(np.argmin(A)), '020b')))
