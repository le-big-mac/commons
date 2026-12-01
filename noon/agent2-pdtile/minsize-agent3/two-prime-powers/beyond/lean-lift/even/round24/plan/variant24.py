"""Plan for twenty-four elements: the trades of part 3, counted on built multisets of pairs (exact, lib24.py).
The record's pairs keep their residues modulo 243, 7 and 11; modulo 5 the two small pairs P, P' are moved
 (beta)  into a class of six (two of its three pairs of C take the old place of P u P'), six ways;
 (gamma) into two different classes of four (one pair of each old class of six takes the old place of P u P'), one way.
B stays one full group (6,6,4,4,4) at 5 in every variant.
usage: variant24.py"""
import lib24
from full24 import crt
REC = [17205, 31809, 36183, 41358, 42759, 45270, 45826, 55557, 60195, 65846, 66912, 79602]
P, P2 = 45826, 65846
n = 93555
def build(r5):
    return [crt([p % 243, r5.get(p, p % 5), p % 7, p % 11], [243, 5, 7, 11]) for p in REC]
def show(name, r5):
    B = build(r5)
    res, parts = lib24.pieces(B, n, verbose=False)
    BB = [x for x in B for _ in (0, 1)]
    Cc = [B[i] for i in parts[0]]
    print('%s: %d bad signings (%+d against 3205822): T %d + S %d + W %d + N\' %d; 3-split %s; classes modulo 5: all %s, C %s' % (
        name, res['total'], res['total'] - 3205822, res['T'], res['S'], res['W0'], res['Np'], res['split'], lib24.classes(BB, 5), lib24.classes([x for x in Cc for _ in (0, 1)], 5)), flush=True)
show('the record, rebuilt by the same routine', {})
for six in ([45270, 60195, 17205], [55557, 66912, 79602]):
    r = six[0] % 5
    for stay in six:
        r5 = {P: r, P2: r}
        for p in six:
            if p != stay: r5[p] = 1
        show('(beta) P, P\' into the class %d modulo 5, the pair at %d stays there' % (r, stay), r5)
show('(gamma) P to the class 3, P\' to the class 4; the pairs at 45270 and 55557 to the class 1', {P: 3, P2: 4, 45270: 1, 55557: 1})
