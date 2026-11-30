"""Role R8: the named multisets with the first split (8,6,4), counted twice: by lib18.count (T18's counter) and by
rcount.Counter (the counter of T18's third referee), both copied unchanged into this folder; and their pieces (r8lib),
the vectors k_X, k_Y, k_Z at level 1 of 5 (classes of 5 by decreasing size) and the numbers n_X, n_Y, n_Z.
The two counts are ASSERTED equal, and equal to 48620 + Bad outside F_0 of the pieces.
usage: named864.py FILE     lines 'n:b1,...,b18  # comment'"""
import sys
from collections import Counter
import lib18, rcount, r8lib
for line in open(sys.argv[1]):
    com = line.split('#')[1].strip() if '#' in line else ''
    line = line.split('#')[0].strip()
    if not line: continue
    n, bs = line.split(':'); n = int(n); B = [int(x) for x in bs.split(',')]
    a = lib18.count(B, n); b = rcount.Counter(n).count(B); out = r8lib.pieces(B, n)
    assert a == b == 48620 + out['BAD'], (a, b, out)
    X, Y, Z = [[B[k] for k in c] for c in out['classes']]
    ks = ''
    if n % 5 == 0:
        cl = Counter(x % 5 for x in B); res = sorted(cl, key=lambda r: (-cl[r], r))
        ks = '; s = %s, k_X = %s, k_Y = %s, k_Z = %s' % tuple(str(tuple(sum(1 for x in C if x % 5 == r) for r in res)) for C in (B, X, Y, Z))
    nn = (r8lib.nprime(Y + Z, n), r8lib.nprime(X + Z, n), r8lib.nprime(X + Y, n))
    print('Z_%d %s: %d bad signings by both counters (EQUAL); first split %s at level %d; outside F_0: %d; pieces E %d, S\' %d, III %d, N\' %d (their sum %d)%s; n_X, n_Y, n_Z = %s; classes modulo 7: %s  [%s]'
          % (n, sorted(B), a, out['split'], out['j0'], out['BAD'], out['E'], out['S'], out['III'], out['N'], out['E'] + out['S'] + out['III'] + out['N'],
             ks, nn, lib18.classes(B, 7) if n % 7 == 0 else '-', com), flush=True)
