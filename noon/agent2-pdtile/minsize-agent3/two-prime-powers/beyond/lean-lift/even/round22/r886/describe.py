"""R886: one multiset of the row: its pieces with every clause asserted (lib886: the counter exactn.py), the classes of X, X', Y modulo
5, 25, 7, the 3-tree, and a SECOND count of all bad signings by another program (lib20.count, T18's library: integer vectors in
Z[zeta_d] for every divisor, by least divisor).  usage: describe.py n:b1,...,b11 (pairs)"""
import sys, time
from collections import Counter
import lib886, lib20
for a in sys.argv[1:]:
    n, bs = a.split(':'); n = int(n); P = [int(x) for x in bs.split(',')]; B = sorted(P + P)
    t0 = time.time(); r = lib886.analyse(B, n); print(B); print('   ' + lib886.line(r)); print('   every clause asserted; %.0f s' % (time.time() - t0), flush=True)
    j0 = r['j0']; cl = {}
    for b in B: cl.setdefault(b % 3 ** j0, []).append(b)
    for c in sorted(cl, key=lambda c: (-len(cl[c]), c)):
        K = cl[c]; desc = []
        for q in (5, 25, 7, 9, 27, 81, 243):
            if n % q == 0: desc.append('modulo %d: %s' % (q, sorted(Counter(b % q for b in K).values(), reverse=True)))
        lev = None; k = j0 + 1
        while n % 3 ** k == 0:
            if len(set(b % 3 ** k for b in K)) > 1: lev = k; break
            k += 1
        print('   class %d modulo 3^%d, %d elements, split level %s; %s; residues modulo 5: %s' % (c, j0, len(K), lev, '; '.join(desc), sorted(set(b % 5 for b in K))))
    for q in (5, 25, 7, 11):
        if n % q == 0: print('   B modulo %d: %s' % (q, sorted(Counter(b % q for b in B).values(), reverse=True)))
    t0 = time.time(); tot, det = lib20.count(B, n, detail=True)
    print('   second program (lib20.count): %d bad signings; by least divisor: %s; %s; %.0f s' % (tot, det, 'EQUAL to the first count' if tot == r['bad'] else 'DIFFERENT', time.time() - t0), flush=True)
    assert tot == r['bad']
