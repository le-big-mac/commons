"""Referee's named multisets (written out, and counted again): the four that the report names.
usage: named.py"""
import cntref
CP = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]; PP, PP2 = 45826, 65846; n = 467775
def crt(res, mods):
    x, m = 0, 1
    for r, q in zip(res, mods):
        t = ((r - x) * pow(m, -1, q)) % q; x += m * t; m *= q
    return x % m
def mk(r25):
    assert len(r25) == 24
    base = [CP[k // 2] for k in range(20)] + [PP, PP] + [PP2, PP2]
    B = [crt([b % 243, x, b % 7, b % 11], [243, 25, 7, 11]) for b, x in zip(base, r25)]
    return B[:20], B[20:22], B[22:]
cases = [
 ('N1 not heavy, the structure ((6,4,4,4,4); 2) at 5 (a pair of C outside the group; P u P\' a class of four of the group modulo 25)',
  [0] * 6 + [10] * 4 + [15] * 4 + [20] * 4 + [1, 1] + [5, 5] + [5, 5], {'S<=': 8206, 'N<=': 17440, 'out<=': 493054}, {'out': 484818, 'Np': 17440, 'S': 4354}),
 ('N2 (12,4,4,2,2), both pairs inside the class of twelve, the class of ten of A as (2,2,2,2,2) modulo 25',
  [5, 5, 10, 10, 15, 15, 20, 20] + [1] * 4 + [2] * 4 + [3] * 2 + [4] * 2 + [0, 0] + [0, 0], {'list': [12, 4, 4, 2, 2], 'S<=': 3938, 'N<=': 28552, 'out<=': 498122}, {'S': 3938, 'Np': 28552}),
 ('N3 (12,6,2,2,2), both pairs inside the class of twelve, the class of ten of A as (2,2,2,2,2) modulo 25',
  [5, 5, 10, 10, 15, 15, 20, 20] + [1] * 6 + [2] * 2 + [3] * 2 + [4] * 2 + [0, 0] + [0, 0], {'list': [12, 6, 2, 2, 2], 'S<=': 3774, 'N<=': 27096, 'out<=': 496502}, {'S': 3774}),
 ('N4 (10,4,4,4,2), P u P\' a class of four, the class of ten as (2,2,2,2,2) modulo 25',
  [0, 0, 5, 5, 10, 10, 15, 15, 20, 20] + [2] * 4 + [3] * 4 + [4] * 2 + [1, 1] + [1, 1], {'list': [10, 4, 4, 4, 2], 'S<=': 7522, 'N<=': 29800, 'out<=': 501954}, {'out': 500058, 'Np': 29800, 'S': 7234}),
]
for name, r25, exp, want in cases:
    Cl, P, P2 = mk(r25)
    print('%s on Z_%d: C = %s, P = %s, P\' = %s' % (name.split(' ')[0], n, Cl, P, P2))
    res, fails = cntref.count(name, n, Cl, P, P2, exp)
    assert not fails
    for k, v in want.items(): assert res[k] == v, (name, k, res[k], v)
print('the four named multisets are counted again and the numbers of the report are met (asserted)')
