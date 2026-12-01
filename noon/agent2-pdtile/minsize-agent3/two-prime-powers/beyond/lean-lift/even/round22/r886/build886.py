"""R886: built multisets of the row (8,8,6): eleven pairs given by residues modulo the prime powers of the modulus (CRT), counted exactly
with all clauses asserted (lib886.analyse).  The 3-tree is the one that gives III = 16192: X = (4,2,2) at level 2, X' = (4,2,2) at level 3,
Y = (2,2,2) at level 4 (modulus 81).  usage: build886.py NAME ...   (the names are the keys of FAM below)"""
import sys, time, itertools
import lib886
def crt(res):
    """res: list of (residue, modulus), moduli pairwise coprime"""
    n = 1
    for _, q in res: n *= q
    b = 0
    for a, q in res: M = n // q; b += a * M * pow(M, -1, q)
    return b % n, n
R81 = [0, 0, 3, 6, 1, 1, 10, 19, 2, 29, 56]          # pairs 0-3: X, 4-7: X', 8-10: Y
FAM = {
 # (name): (q5, residues modulo q5 of the eleven pairs, q7, residues modulo q7, q11 or 1, residues)
 # the planner's shape: (6,4,4,4,4) at 5 with k_X = (0,2,2,2,2), k_X' = (2,0,2,2,2), k_Y = (4,2,0,0,0) (the census's best under that list)
 'h5a': (5, [1, 2, 3, 4, 0, 2, 3, 4, 0, 0, 1], 7, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6], 1, None),
 'h5b': (5, [1, 2, 3, 4, 0, 2, 3, 4, 0, 0, 1], 7, [0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 6], 1, None),
 'h5c': (5, [1, 2, 3, 4, 0, 2, 3, 4, 0, 0, 1], 7, [0, 1, 2, 4, 0, 1, 3, 5, 2, 3, 6], 1, None),
 'h5a11': (5, [1, 2, 3, 4, 0, 2, 3, 4, 0, 0, 1], 7, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6], 11, list(range(11))),
 # (14,2,2,2,2) at 5: X the four classes of two, X' u Y the class of fourteen; modulo 25 the class of fourteen is (6,2,2,2,2) in several ways
 'f14a': (25, [1, 2, 3, 4, 0, 0, 0, 5, 10, 15, 20], 7, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6], 1, None),
 'f14b': (25, [1, 2, 3, 4, 0, 5, 10, 15, 0, 0, 20], 7, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6], 1, None),
 'f14c': (25, [1, 2, 3, 4, 0, 5, 10, 15, 20, 20, 20], 7, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6], 1, None),
 'f14d': (25, [1, 2, 3, 4, 0, 0, 5, 10, 0, 15, 20], 7, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6], 1, None),
 'f14e': (5, [1, 2, 3, 4, 0, 0, 0, 0, 0, 0, 0], 7, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6], 1, None),
 'f14f': (25, [1, 2, 3, 4, 0, 0, 0, 5, 10, 15, 20], 7, [0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 6], 1, None),
 'f14g': (25, [1, 2, 3, 4, 0, 0, 0, 5, 10, 15, 20], 7, [0, 1, 2, 4, 0, 1, 3, 5, 2, 3, 6], 1, None),
 # (12,4,2,2,2): the census's best there: k_X = (0,2,2,2,2), k_X' = (6,0,0,0,2), k_Y = (6,0,0,0,0)
 'g12a': (25, [1, 2, 3, 4, 0, 5, 10, 4, 0, 15, 20], 7, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6], 1, None),
 'g12b': (5, [1, 2, 3, 4, 0, 0, 0, 4, 0, 0, 0], 7, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6], 1, None),
 # (8,6,4,2,2), (10,6,2,2,2), (8,8,2,2,2): the census's best
 'e86': (5, [3, 4, 4, 2, 0, 0, 1, 1, 0, 0, 1], 7, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6], 1, None),
 'e106': (5, [1, 2, 3, 4, 0, 0, 0, 1, 0, 0, 1], 7, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6], 1, None),
 'e88': (5, [1, 2, 3, 4, 0, 0, 1, 1, 0, 0, 1], 7, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6], 1, None),
}
def build(name):
    q5, r5, q7, r7, q11, r11 = FAM[name]; P = []
    for i in range(11):
        res = [(R81[i], 81), (r5[i], q5), (r7[i], q7)] + ([(r11[i], q11)] if q11 > 1 else [])
        b, n = crt(res); P.append(b)
    return n, sorted(P + P)
if __name__ == '__main__':
    for name in sys.argv[1:]:
        t0 = time.time(); n, B = build(name); r = lib886.analyse(B, n)
        print('%s: Z_%d %s' % (name, n, B)); print('   ' + lib886.line(r)); print('   every clause asserted; %.0f s' % (time.time() - t0), flush=True)
