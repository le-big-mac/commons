# The cores (the primes 3, 5, 7, 11, 13 only; a = |T_13 n S_7| = 0, 1, 2; k_0 not in T_13), on Z_15015, own counter.
import sys
import rf23 as r
a = int(sys.argv[1])
Z = r.S7[:a] + r.K[:5 - a]
B, n = r.build(Z, primes=(3, 5, 7, 11, 13))
print('core a=%d: T_13 = S_3 + S_5 + %s; multiset on Z_%d: %s' % (a, Z, n, B), flush=True)
r.analyse('core a=%d' % a, B, n, Z, save='core%d' % a)
