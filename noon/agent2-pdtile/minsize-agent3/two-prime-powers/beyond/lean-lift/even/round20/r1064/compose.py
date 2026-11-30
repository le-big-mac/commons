r"""R1064: a multiset of the row (10,6,4) on Z_14175 = 81 * 175: the residues modulo 525 of a multiset found by the search s1
(|S' u N'| = 2388 on Z_525), with the 3-tree of the brief's best multiset: the class of ten is ((2,2,2),2,2) at 9 and 27, the
class of six is (2,2,2) at 81, the class of four is one residue modulo 81.  All ten choices of the two pairs of the class
of ten that stand alone are counted (an.pieces: fast20's sets); the best is counted again by lib20.count."""
import itertools
import lib20, an
W = [10, 20, 55, 249, 252, 365, 366, 400, 423, 474]          # the ten pairs on Z_525
X = [b for b in W if b % 3 == 0]; Y = [b for b in W if b % 3 == 1]; Z = [b for b in W if b % 3 == 2]
assert (len(X), len(Y), len(Z)) == (5, 3, 2)
n = 81 * 175
def crt(r81, b): return (r81 * 175 * pow(175, -1, 81) + (b % 175) * 81 * pow(81, -1, 175)) % n
best = None
for alone in itertools.combinations(range(5), 2):
    six = [i for i in range(5) if i not in alone]
    B = []
    for r, i in zip((0, 9, 18), six): B += [crt(r, X[i])] * 2
    for r, i in zip((3, 6), alone): B += [crt(r, X[i])] * 2
    for r, b in zip((1, 28, 55), Y): B += [crt(r, b)] * 2
    for b in Z: B += [crt(2, b)] * 2
    assert sorted(x % 525 for x in B) == sorted(W + W)
    p = an.pieces(B, n)
    print('alone %s: total %d outside F_0 %d = E %d + III° %d + S\' %d + N\' %d (their sum %d); split %s tree %s' % (
        alone, p['total'], p['out'], p['E'], p['III0'], p['Sp'], p['Np'], p['E'] + p['III0'] + p['Sp'] + p['Np'], p['sizes'], an.tree3(B, n)), flush=True)
    if best is None or p['total'] > best[0]: best = (p['total'], sorted(B), p)
tot, B, p = best
c2, det = lib20.count(B, n, detail=True)
print('best: %d on Z_%d: %s' % (tot, n, B)); print('lib20.count: %d %s; by the least divisor: %s' % (c2, 'EQUAL' if c2 == tot else 'DIFFERENT', det))
print('classes modulo 5: %s, modulo 25: %s, modulo 7: %s' % (lib20.classes(B, 5), lib20.classes(B, 25), lib20.classes(B, 7)))
assert c2 == tot
