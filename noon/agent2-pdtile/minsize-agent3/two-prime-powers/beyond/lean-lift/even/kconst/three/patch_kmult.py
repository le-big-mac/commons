# one-off edit of kmult.py: exact check through the tensor basis of Z[zeta_d] (rows only for the residues present),
# so that large moduli need no d x phi(d) matrix.  Run once through the cap; kept for the record.
p = '/home/agent3/lean/lift-check/even/kconst/three/kmult.py'
s = open(p).read()
new_fn = '''

def factor_pp(d):
    out = []
    q = 3
    while d > 1:
        if d % q == 0:
            e = 0
            while d % q == 0:
                d //= q; e += 1
            out.append((q, e))
        q += 2
    return out


def rows_tensor(d, residues):
    """rows of X^b in the basis {prod_p X_p^(x_p) : 0 <= x_p < phi(p^e)} of Z[zeta_d] = tensor of the Z[zeta_(p^e)]
    (X_p = zeta_d^(c_p), c_p = 1 mod p^e and 0 mod d/p^e); X_p^x for x >= phi(p^e) is reduced by
    X^((p-1)p^(e-1) + y) = -sum_(t < p-1) X^(t p^(e-1) + y).  Coordinate 0 belongs to the element 1."""
    rows = []
    for b in residues:
        v = np.ones(1, dtype=np.int64)
        for (q, e) in factor_pp(d):
            pe = q ** e; phi = (q - 1) * q ** (e - 1); x = b % pe
            w = np.zeros(phi, dtype=np.int64)
            if x < phi:
                w[x] = 1
            else:
                y = x - phi
                for t in range(q - 1):
                    w[y + t * q ** (e - 1)] = -1
            v = np.kron(v, w)
        rows.append(v)
    return np.array(rows, dtype=np.int64)


def selftest():
    """the tensor rows against the plain reduction modulo Phi_d, on random integer combinations"""
    import random
    rng = random.Random(5)
    n = 0
    for d in (3, 5, 9, 15, 21, 27, 35, 45, 63, 75, 105, 135, 225, 315):
        R = red(d)
        for _ in range(400):
            k = rng.randint(1, 8)
            res = [rng.randrange(d) for _ in range(k)]
            if rng.random() < 0.5:                        # make an integer on purpose: cosets of a prime with equal weights
                q = rng.choice([q for q, e in factor_pp(d)])
                x = rng.randrange(d); c = rng.randint(-2, 2)
                res = [(x + t * d // q) % d for t in range(q)] + [0]
                t = np.array([c] * q + [rng.randint(-3, 3)], dtype=np.int64)
            else:
                t = np.array([rng.randint(-3, 3) for _ in res], dtype=np.int64)
            a = t @ R[res]
            b = t @ rows_tensor(d, res)
            ia = not np.any(a[1:] != 0); ib = not np.any(b[1:] != 0)
            assert ia == ib and (not ia or a[0] == b[0]), (d, res, t)
            n += 1
    print(f"selftest: {n} combinations, the two reductions agree (integer or not, and the value)")
'''
i = s.index("\n\ndef divisors(L):")
s = s[:i] + new_fn + s[i:]
s = s.replace("    Rm = {d: red(d)[[b % d for b in res]] for d in ds}", "    Rm = {d: rows_tensor(d, res) for d in ds}")
s = s.replace("then checked exactly: sum_j t_j X^(b_j) is reduced modulo Phi_d with an integer matrix, and the state counts only if\nthe reduced polynomial is a constant; -constant is the value v_d.",
 "then checked exactly: sum_j t_j zeta_d^(b_j) is written in the tensor basis of Z[zeta_d] (rows_tensor; integers), and the\nstate counts only if every coordinate but that of 1 vanishes; -(that coordinate) is the value v_d.  (red(d), the plain\nreduction modulo Phi_d, is kept for the selftest.)")
s = s.replace("if __name__ == '__main__':\n    a = sys.argv[1:]\n", "if __name__ == '__main__':\n    a = sys.argv[1:]\n    if a and a[0] == '--selftest':\n        selftest(); a = []\n")
open(p, 'w').write(s)
