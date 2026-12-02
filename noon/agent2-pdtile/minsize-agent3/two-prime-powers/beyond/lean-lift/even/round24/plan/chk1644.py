"""Third map: the part of S' at the multiples of 5 in the row (16,4,4) by the placement of the two classes of four,
counted on built multisets of pairs on Z_8505 (exact, lib24.pieces).  The coordinator's best multiset of the row keeps
its residues modulo 243 and 7 and gets new residues modulo 5.  EXPECTATIONS written before the run (table3.py's
formula by hand): first bad at 15 (S' outside N' at 5):
 V0 the multiset itself, (8,4,4,4,4), Y u Z the class of eight: 8194
 V1 (8,6,4,4,2), Y u Z the class of eight:                      7680
 V2 (6,6,4,4,4), Y and Z each two and two in a six and a four:  2880
usage: chk1644.py"""
import lib24
from full24 import crt
n = 8505
X = [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]; Y = [3646, 3646]; Z = [8021, 8021]
def build(rx, ry, rz):
    out = []
    for p, r in zip(X + Y + Z, rx + ry + rz): out.append(crt([p % 243, r, p % 7], [243, 5, 7]))
    return out
CASES = {
 'V0 (8,4,4,4,4), Y u Z the class of eight': ([p % 5 for p in X], [1, 1], [1, 1]),
 'V1 (8,6,4,4,2), Y u Z the class of eight': ([0, 0, 0, 2, 2, 3, 3, 4], [1, 1], [1, 1]),
 'V2 (6,6,4,4,4), Y and Z two and two in a six and a four': ([1, 2, 2, 2, 3, 3, 4, 4], [1, 0], [1, 0]),
}
for name, (rx, ry, rz) in CASES.items():
    B = build(rx, ry, rz)
    res, parts = lib24.pieces(B, n, verbose=False)
    BB = [x for x in B for _ in (0, 1)]
    print('%s: %d bad signings; E %d + S\' outside N\' %d + III outside N\' %d + N\' %d; 3-split %s; classes modulo 5: %s; first bad at 15: %d, at 21: %d' % (
        name, res['total'], res['T'], res['S'], res['W0'], res['Np'], res['split'], lib24.classes(BB, 5), res['first'].get(15, 0), res['first'].get(21, 0)), flush=True)
