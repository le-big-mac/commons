"""R1066: built multisets of the row (10,6,6): the 3-adic residues of the planner's best multiset (pairs at
543, 1140, 1577, 3836, 5029, 5447, 5677, 5784, 5913, 7540, 7836 modulo 243), with chosen classes modulo 5, 7 (and 11).
usage: build66.py show | fam NAME"""
import sys, itertools
from pieces66 import pieces
P0 = [543, 1140, 1577, 3836, 5029, 5447, 5677, 5784, 5913, 7540, 7836]
R3 = [b % 243 for b in P0]
def crt(res):
    """res: dict modulus -> residue (pairwise coprime moduli); the least b >= 0"""
    n = 1; b = 0
    for q, r in res.items():
        while b % q != r % q: b += n
        n *= q
    return b, n
cls3 = {}
for i, r in enumerate(R3): cls3.setdefault(r % 3, []).append(i)
order = sorted(cls3.values(), key=lambda v: -len(v))
Xi, Yi, Zi = order
if sys.argv[1] == 'show':
    print('residues modulo 243 of the eleven pairs:', R3)
    print('X (pairs %s): %s; Y (%s): %s; Z (%s): %s' % (Xi, [R3[i] for i in Xi], Yi, [R3[i] for i in Yi], Zi, [R3[i] for i in Zi]))
    for name, idx in (('X', Xi), ('Y', Yi), ('Z', Zi)):
        for k in range(1, 6): print('   %s modulo 3^%d: %s' % (name, k, sorted(R3[i] % 3 ** k for i in idx)))
    print('modulo 5: %s; modulo 7: %s' % ([b % 5 for b in P0], [b % 7 for b in P0]))
    raise SystemExit
def make(r5, r7, r11=None, r25=None):
    """r5, r7 (r11, r25): dicts pair index -> residue"""
    B = []; n = None
    for i in range(11):
        res = {243: R3[i]}
        if r25 is not None: res[25] = r25[i]
        else: res[5] = r5[i]
        res[7] = r7[i]
        if r11 is not None: res[11] = r11[i]
        b, n = crt(res); B += [b, b]
    return n, sorted(B)
fam = sys.argv[2]
# pair indices: X has five pairs, Y three, Z three
x, y, z = Xi, Yi, Zi
def r7_44442():
    # (4,4,4,4,2,2,2) modulo 7: classes of two pairs: four of them; three single pairs
    # choose so that X union Y and X union Z are as in the planner's multiset is not needed: any assignment
    r = {}
    allp = x + y + z
    lay = [0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 6]
    for i, c in zip(allp, lay): r[i] = c
    return r
if fam == 'orig':
    print('the planner\'s multiset again, and with 11 (every class modulo 11 one pair):')
    pieces(8505, sorted(b for b in P0 for _ in (0, 1)))
    n, B = make({i: P0[i] % 5 for i in range(11)}, {i: P0[i] % 7 for i in range(11)}, {i: i for i in range(11)})
    pieces(n, B)
elif fam == 's12':
    print('one full group (12,4,2,2,2) at 5: Y and Z in the class of twelve, X = (0,2,2,2,4); modulo 7 as the planner\'s multiset, and (4,4,4,4,2,2,2) laid out anew')
    r5 = {}
    for i in y + z: r5[i] = 0
    for i, c in zip(x, [1, 2, 3, 4, 4]): r5[i] = c
    n, B = make(r5, {i: P0[i] % 7 for i in range(11)}); pieces(n, B)
    for perm in ([1, 2, 3, 4, 4], [4, 4, 1, 2, 3], [1, 4, 4, 2, 3], [4, 1, 2, 4, 3]):
        for i, c in zip(x, perm): r5[i] = c
        n, B = make(r5, r7_44442()); pieces(n, B)
elif fam == 's14':
    print('one full group (14,2,2,2,2) at 5: Y and Z and one pair of X in the class of fourteen')
    for k in range(5):
        r5 = {}
        for i in y + z: r5[i] = 0
        cs = [1, 2, 3, 4]; cs.insert(k, 0)
        for i, c in zip(x, cs): r5[i] = c
        n, B = make(r5, {i: P0[i] % 7 for i in range(11)}); pieces(n, B)
elif fam == 's12b':
    print('one full group (12,4,2,2,2) at 5 and the class of twelve (4,2,2,2,2) at 25; modulo 7 as the planner\'s multiset; then with 11')
    r25 = {}
    for i, c in zip(x, [1, 2, 3, 4, 4]): r25[i] = c
    for lay in ([0, 0, 5, 10, 15, 20], [0, 5, 10, 0, 15, 20], [0, 5, 0, 10, 15, 20]):
        for i, c in zip(y + z, lay): r25[i] = c
        n, B = make(None, {i: P0[i] % 7 for i in range(11)}, None, r25); pieces(n, B)
    n, B = make(None, {i: P0[i] % 7 for i in range(11)}, {i: i for i in range(11)}, r25); pieces(n, B)
