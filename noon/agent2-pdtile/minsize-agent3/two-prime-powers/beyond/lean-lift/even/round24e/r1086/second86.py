# A second method for the totals of part 3 (0): residues with multiplicities on Z_n; for every divisor d the sums of
# t_i * zeta_d^(b_i), t_i the sum of the signs at the residue b_i (with its binomial weight), in complex floating point at ONE primitive d-th root (a signing is bad at d
# exactly if its sum vanishes there); a sum counts as 0 if its absolute value is below 1e-8.  NOT exact arithmetic; it
# shares no code with exactn.py.  Prints the total and the numbers first bad at each divisor (divisors in rising order).
# usage: second86.py n b1,...,b24 FILE     (FILE: an output of pieces86.py whose line "first bad at the divisor" is compared)
import sys, cmath
import numpy as np
n = int(sys.argv[1]); B = [int(x) for x in sys.argv[2].split(',')]
from math import comb
res = sorted(set(B)); mult = [B.count(b) for b in res]; assert len(B) == 24
divs = [d for d in range(1, n + 1) if n % d == 0]
W = np.ones(1, dtype=np.int64)
for m in mult: W = np.concatenate([comb(m, k) * W for k in range(m + 1)])
seen = np.zeros(len(W), dtype=bool); first = {}
for d in divs:
    S = np.zeros(1, dtype=np.complex128)
    for b, m in zip(res, mult):
        z = cmath.exp(2j * cmath.pi * (b % d) / d)
        S = np.concatenate([S + (2 * k - m) * z for k in range(m + 1)])
    zero = np.abs(S) < 1e-8
    new = zero & ~seen
    c = int(W[new].sum())
    if c: first[d] = c
    seen |= zero
total = int(W[seen].sum())
line = ', '.join('%d: %d' % kv for kv in sorted(first.items()))
print('Z_%d: %d bad signings (floating point); first bad at the divisor: %s' % (n, total, line))
ref = open(sys.argv[3]).read()
assert ('bad %d,' % total) in ref and ('first bad at the divisor: ' + line + ';') in ref, 'the two methods differ'
print('  the same total and the same numbers by divisor as in %s (asserted)' % sys.argv[3])
