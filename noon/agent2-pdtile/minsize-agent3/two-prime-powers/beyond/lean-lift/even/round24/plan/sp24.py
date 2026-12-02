"""Second map: the part of S at the multiples of 5 by the placement of the two pairs, counted on built multisets of
pairs (exact, lib24.pieces).  The record's pairs keep their residues modulo 243, 7 and 11 (so P u P' stays one class
of four modulo 7 and modulo 11) and get new residues modulo 5.  EXPECTATIONS, written before the run (row24.py's
formula by hand for the part at 5, plus the record's 514 at divisors prime to 15; N' = five equal sums + 2056):
 A1 (8,4,4,4,4), P u P' a class of four:        S = 7168 + 514 = 7682, N' = 30784
 A2 (8,4,4,4,4), both pairs inside the eight:   S = 3592 + 514 = 4106, N' = 30784
 A3 (10,4,4,4,2), P u P' a class of four:       S = 6720 + 514 = 7234, N' = 28936 (no 25 in the modulus)
 A4 (10,4,4,4,2), both pairs inside the ten:    S = 3328 + 514 = 3842, N' = 28936
 A5 (6,6,6,4,2), both pairs inside one six:     S = 3600 + 514 = 4114, N' = 29056
 A6 (6,6,4,4,4), P in a six, P' in a four:      S = 0 + (what is left at 7 and 11), N' = 30928
usage: sp24.py"""
import lib24
from full24 import crt
C = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]; P, P2 = 45826, 65846; n = 93555
CASES = {
 'A1 (8,4,4,4,4), P u P\' a class of four': ({P: 1, P2: 1}, [4, 0, 2, 2, 2]),
 'A2 (8,4,4,4,4), both pairs inside the eight': ({P: 0, P2: 0}, [2, 2, 2, 2, 2]),
 'A3 (10,4,4,4,2), P u P\' a class of four': ({P: 1, P2: 1}, [5, 0, 2, 2, 1]),
 'A4 (10,4,4,4,2), both pairs inside the ten': ({P: 0, P2: 0}, [3, 2, 2, 2, 1]),
 'A5 (6,6,6,4,2), both pairs inside one six': ({P: 0, P2: 0}, [1, 3, 3, 2, 1]),
 'A6 (6,6,4,4,4), P in a six, P\' in a four': ({P: 0, P2: 2}, [2, 3, 1, 2, 2]),
}
for name, (r5, counts) in CASES.items():
    r5 = dict(r5); k = 0
    for cls, cnt in enumerate(counts):
        for _ in range(cnt): r5[C[k]] = cls; k += 1
    assert k == 10
    B = [crt([p % 243, r5[p], p % 7, p % 11], [243, 5, 7, 11]) for p in C + [P, P2]]
    res, parts = lib24.pieces(B, n, verbose=False)
    BB = [x for x in B for _ in (0, 1)]
    print('%s: %d bad signings; T %d + S %d + W %d + N\' %d = %d; 3-split %s; classes modulo 5: %s; first bad at 15: %d' % (
        name, res['total'], res['T'], res['S'], res['W0'], res['Np'], res['T'] + res['S'] + res['W0'] + res['Np'], res['split'], lib24.classes(BB, 5), res['first'].get(15, 0)), flush=True)
