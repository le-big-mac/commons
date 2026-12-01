# x32.py -- the eighteen elements of T18's folder with the largest |Z(C)| that I counted (8464 and 8458), put into a
# multiset of the row: C -> 3C on Z_(3n), with two pairs of equal elements in the two other classes modulo 3; every
# choice of the residues modulo 35 of the two pairs is tried in a random sample.  Prints X_W, x_C and the pieces.
import sys, random
from row22 import pieces, list5

rng = random.Random(int(sys.argv[1]))
CS = [(2835, [324, 324, 327, 327, 406, 406, 820, 820, 1001, 1001, 2125, 2125, 2351, 2351, 2598, 2598, 2810, 2810]),
      (2835, [168, 168, 489, 489, 596, 596, 820, 820, 1055, 1055, 1540, 1540, 1782, 1782, 1801, 1801, 2810, 2810]),
      (2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468])]
for n0, C0 in CS:
    n = 3 * n0
    C = [(3 * c) % n for c in C0]
    best = None
    for trial in range(int(sys.argv[2])):
        p = 1 + 3 * rng.randrange(n0)
        q = 2 + 3 * rng.randrange(n0)
        B = C + [p, p, q, q]
        res = pieces(B, n)
        xC = max(0, res['XW'] - 8432)
        h = res['S'] + 4 * xC + res['NP']
        ok = res['W'] <= 4 * res['XW'] and xC <= 172 and res['BAD'] <= 121244 + h and res['BAD'] <= 131498
        if not ok:
            print('FAIL', B, res['BAD'], res['XW'])
        key = (res['XW'], res['BAD'])
        if best is None or key > best[0]:
            best = (key, dict(XW=res['XW'], xC=xC, BAD=res['BAD'], S=res['S'], W=res['W'], NP=res['NP'], list5=list5(B, n), H=h), sorted(B))
    print('C of T18 on Z_%d, lifted to Z_%d: largest (X_W, BAD) over the trials:' % (n0, n), best[1], best[2])
