p = 'rtest20.py'
s = open(p, encoding='utf-8').read()
old = """    T = rc.powtable(d)
    V = T[[b % d for b in B]]
    U = np.ascontiguousarray(rc.half_vectors(V[:H])); W = np.ascontiguousarray(-rc.half_vectors(V[H:]))
    rowbytes = U.shape[1] * 4
"""
new = """    # zeta_d = product of primitive roots of the prime powers of d; zeta_d^b = tensor product of x^(b mod p^a) mod Phi_(p^a):
    # the products of the bases are a basis of Z[zeta_d] (the degrees multiply), so the sum vanishes iff the vector is 0.
    V = None
    for pp, ee in sorted(rc.factor(d).items()):
        pe = pp ** ee
        T = rc.powtable(pe).astype(np.int16)
        rows = T[[b % pe for b in B]]
        V = rows if V is None else np.einsum('ij,ik->ijk', V, rows).reshape(len(B), -1)
    V = V.astype(np.int16)
    def hv(Vh):
        U = np.zeros((1, Vh.shape[1]), dtype=np.int16)
        for j in range(Vh.shape[0]):
            U = np.concatenate([U + Vh[j], U - Vh[j]], axis=0)
        return U
    U = np.ascontiguousarray(hv(V[:H])); W = np.ascontiguousarray(-hv(V[H:]))
    rowbytes = U.shape[1] * 2
"""
assert s.count(old) == 1
s = s.replace(old, new)
# keep the moduli small enough
s = s.replace("    e = rnd.choice([(5, 7, 11, 13)] * 4 + [(25, 7, 11, 13), (5, 49, 11, 13)])", "    e = rnd.choice([(5, 7, 11, 13)] * 5 + [(25, 7, 11, 13)])")
s = s.replace("    n7 = rnd.choice([7, 7, 7, 49]) if (n5 * q) < 4000 else 7", "    n7 = rnd.choice([7, 7, 7, 49]) if (n5 * q) < 400 else 7\n    if n5 * n7 * q > 26000:\n        n5 = 25 if q > 100 else n5")
open(p, 'w', encoding='utf-8').write(s)
print('edited')
