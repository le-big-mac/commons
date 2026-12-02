# Referee r20aa: case (delta=) built for the kind k = i of Lemma V22 inside the row (my construction): A = B minus P'
# has two classes of odd size; modulo 7 the classes of A of even size are {0,1,2,3} (+ c, c for a six), those of odd
# size {4,5,6} (+ c, c for a five); the pairs have the same residues modulo 35.  On Z_105 and Z_315.
import sys
import importlib.util
spec = importlib.util.spec_from_file_location('g3', 'gen3lib.py')
g3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(g3)

def build(kind, n3, c, cp):
    # classes modulo 5: 0, 1 the sixes of B; 2, 3, 4 the fours.  returns residues (mod 5, mod 7) of C (20), P, P'
    if kind == '66':     # P = (class 0, class 1) = P' ; A has the fives  class 0, class 1
        C = [(0, 5), (0, 6), (0, c), (0, c), (1, 5), (1, 6), (1, cp), (1, cp)] + [(k, r) for k in (2, 3, 4) for r in (0, 1, 2, 3)]
        P = [(0, 4), (1, 4)]
    elif kind == '64':   # P = (class 0, class 2) = P' ; A: class 0 five, class 2 three, class 1 six
        C = [(0, 5), (0, 6), (0, c), (0, c), (2, 5), (2, 6), (1, 0), (1, 1), (1, 2), (1, 3), (1, cp), (1, cp)] + [(k, r) for k in (3, 4) for r in (0, 1, 2, 3)]
        P = [(0, 4), (2, 4)]
    else:                # '44': P = (class 2, class 3) = P' ; A: classes 2, 3 threes; classes 0, 1 sixes; class 4 four
        C = [(2, 5), (2, 6), (3, 5), (3, 6)] + [(k, r) for k in (0, 1) for r in (0, 1, 2, 3, c if k == 0 else cp, c if k == 0 else cp)] + [(4, r) for r in (0, 1, 2, 3)]
        P = [(2, 4), (3, 4)]
    els = [(0, a, b) for a, b in C] + [(1, a, b) for a, b in P] + [(2, a, b) for a, b in P]
    mods = [3 ** n3, 5, 7]
    return 3 ** n3 * 35, [g3.crt([x[0], x[1], x[2]], mods) for x in els]

t = 0
for kind in ('66', '64', '44'):
    for (n3, c, cp) in ((1, 0, 1), (1, 4, 5), (2, 2, 2)):
        n, B = build(kind, n3, c, cp)
        assert len(B) == 24
        g3.out('E%d delta= over %s built for the kind k = i (c = %d, c\' = %d)' % (t, kind, c, cp), n, B)
        t += 1
