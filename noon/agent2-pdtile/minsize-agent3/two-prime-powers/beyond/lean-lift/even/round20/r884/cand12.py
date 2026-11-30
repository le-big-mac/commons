"""R884: built multisets with first split (8,8,4) under the structure (12,2,2,2,2) of 5 (the class of twelve is X u Z or Y u Z,
itself (4,2,2,2,2) modulo 25; the other class of eight is four pairs in the four classes of two), (4,4,4,2,2,2,2) modulo 7, and
the 3-tree of the brief's multiset.  Exact pieces (pieces.py) and a second count (lib20.count)."""
import sys, itertools, random
import lib20
from pieces import pieces
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x % M
n = 4725
# 3-parts modulo 27 by pair: the class A (0 mod 3) splits (4,2,2) at level 3; the class C (1 mod 3) splits (4,2,2) at level 2; Z never splits
A3 = [0, 0, 9, 18]; C3 = [1, 1, 4, 7]; Z3 = [2, 2]
best = None
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
def build(big, z25, big25, small5, sev):
    """big: 'A' or 'C' (the class of eight that lies with Z in the class of twelve modulo 5); residues modulo 25 of the four pairs
    of the big class and of the two pairs of Z; residues modulo 25 of the pairs of the other class; residues modulo 7 of the ten pairs"""
    B = []
    bigs, smalls = (A3, C3) if big == 'A' else (C3, A3)
    pr = [(r3, r25) for r3, r25 in zip(bigs, big25)] + [(r3, r25) for r3, r25 in zip(smalls, small5)] + [(r3, r25) for r3, r25 in zip(Z3, z25)]
    for (r3, r25), r7 in zip(pr, sev): B += [crt([(27, r3), (25, r25), (7, r7)])] * 2
    return B
cands = []
# Z is the subclass of four modulo 25 (residue 0), the pairs of the big class have 5, 10, 15, 20; the small class has 1, 2, 3, 4 modulo 5
for big in ('A', 'C'):
    for zmode in ('Z four', 'Z two pairs'):
        if zmode == 'Z four': z25 = [0, 0]; big25 = [5, 10, 15, 20]
        else: z25 = [5, 10]; big25 = [0, 0, 15, 20]
        for trial in range(3):
            small5 = [1, 2, 3, 4]; rng.shuffle(small5); b25 = list(big25); rng.shuffle(b25)
            sev = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6]; rng.shuffle(sev)
            cands.append((big, zmode, build(big, z25, b25, small5, sev)))
for big, zmode, B in cands:
    p = pieces(B, n)
    print(big, zmode, sorted(B), 'classes mod 5', lib20.classes(B, 5), 'mod 25', lib20.classes(B, 25), 'mod 7', lib20.classes(B, 7))
    print('   ', p, flush=True)
    if best is None or p['bad'] > best[0]: best = (p['bad'], B)
print('best', best[0], sorted(best[1]))
c2, det = lib20.count(best[1], n, detail=True)
print('second count (lib20.count): %d bad signings of 1048576, that is %d outside sum 0; by least divisor %s' % (c2, c2 - 184756, det))
