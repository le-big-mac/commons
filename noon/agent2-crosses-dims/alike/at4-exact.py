# at4-exact.py ZIP : the eigenvalue test of at4-eigen.py made EXACT (the referee's suggestion at its tenth look).  The numbers that a graph must
# have among its eigenvalues to be packed in h layers are the roots of: h = 3: x + 1, x^2 + 2x - 1; h = 4: x^2 + 3x + 1, x^2 + x - 1;
# h = 5: x + 2, x + 1, x, x^2 + 2x - 2.  If the determinant of such a polynomial in the adjacency matrix is not 0 modulo a prime, no
# root of it is an eigenvalue, and the graph cannot be packed in h layers.  Whole numbers only.
import sys, zipfile
import numpy as np
P = 1000003
POLY = {3: [(1, 1), (1, 2, -1)], 4: [(1, 3, 1), (1, 1, -1)], 5: [(1, 2), (1, 1), (1, 0), (1, 2, -2)]}       # coefficients from the highest power down
def sparse6(s):
    s = s.strip(); b = [ord(c) - 63 for c in s[1:]]
    if b[0] <= 62: n = b[0]; data = b[1:]
    else: n = (b[1] << 12) | (b[2] << 6) | b[3]; data = b[4:]
    k = max(1, (n - 1).bit_length()); bits = [(x >> i) & 1 for x in data for i in (5, 4, 3, 2, 1, 0)]; v = 0; nbr = [[] for _ in range(n)]; i = 0
    while i + 1 + k <= len(bits):
        bb = bits[i]; x = 0
        for t in bits[i + 1:i + 1 + k]: x = (x << 1) | t
        i += 1 + k
        if bb: v += 1
        if v >= n: break
        if x > v: v = x
        else: nbr[x].append(v); nbr[v].append(x)
    return nbr
def det_mod(M):
    M = M.copy() % P; n = M.shape[0]; det = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r, c]), None)
        if piv is None: return 0
        if piv != c: M[[c, piv]] = M[[piv, c]]; det = -det
        det = (det * int(M[c, c])) % P; inv = pow(int(M[c, c]), P - 2, P); M[c] = (M[c] * inv) % P
        rows = np.nonzero(M[c + 1:, c])[0] + c + 1
        if len(rows): M[rows] = (M[rows] - np.outer(M[rows, c], M[c])) % P
    return det % P
def excluded(nbr, h):
    n = len(nbr); A = np.zeros((n, n), dtype=np.int64)
    for v, r in enumerate(nbr): A[v, r] = 1
    I = np.eye(n, dtype=np.int64); A2 = A @ A
    for q in POLY[h]:
        M = (q[0] * A + q[1] * I) if len(q) == 2 else (q[0] * A2 + q[1] * A + q[2] * I)
        if det_mod(M) != 0: return True
    return False
z = zipfile.ZipFile(sys.argv[1]); G = {name: sparse6(z.read(name).decode('ascii')) for name in z.namelist()}
for h, d in ((3, 23), (4, 29), (5, 110)):
    cand = sorted((len(g), name) for name, g in G.items() if len(g) % d == 0); left = [(n, name) for n, name in cand if not excluded(G[name], h)]
    print('%d layers: %d graphs with a number of points that is a multiple of %d; ruled out exactly (a needed number is no eigenvalue, by a determinant that is not 0 modulo %d): %d; not ruled out by this test: %d %s' % (h, len(cand), d, P, len(cand) - len(left), len(left), left), flush=True)
