"""cubic/exact3.py LIST OUT : the test of the eigenvalues made EXACT, for the graphs of a list (lines "file <tab> line <tab> layers").
A graph with three neighbours at every point that can be filled in three layers has -1 + sqrt 2 and -1 - sqrt 2 among its
eigenvalues (the plain test; its proviso holds here: 6/14 of the points are centres in no layer and 3/14 in the first layer only).
These two numbers are the roots of x^2 + 2x - 1, so they are eigenvalues of the adjacency matrix A exactly when the matrix of whole
numbers M = A^2 + 2A - I is singular.  Here the determinant of M is worked out MODULO A PRIME (Gaussian elimination in whole
numbers modulo p, no floating point): if it is not 0 modulo p, the determinant is not 0, M is not singular, and the graph has NO
FILLING: exact.  If it is 0 modulo p for each of the three primes tried, this program says nothing (NOT SHOWN): the graph may well
have the eigenvalues.  The census file is DATA: read, never run."""
import sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import numpy as np, s6
DATA = '/home/agent2/cayley-census-data/s6-cubic/'; LIST, OUT = sys.argv[1], sys.argv[2]; PRIMES = [2147483629, 2147483587, 2147483579]
for p in PRIMES: assert p < 2 ** 31 and all(p % q for q in range(2, 46341)), p          # (a prime under 2^31: products of two residues stay under 2^62)
def det_nonzero_mod(M, p):
    M = M % p; n = len(M)
    for k in range(n):
        piv = np.nonzero(M[k:, k])[0]
        if len(piv) == 0: return False
        r = k + int(piv[0])
        if r != k: M[[k, r]] = M[[r, k]]
        inv = pow(int(M[k, k]), p - 2, p); f = (M[k + 1:, k] * inv) % p; rows = np.nonzero(f)[0]
        if len(rows): M[k + 1 + rows, k:] = (M[k + 1 + rows, k:] - (f[rows, None] * M[k, k:][None, :]) % p) % p
    return True
rows = [l.rstrip('\n').split('\t') for l in open(LIST, encoding='utf-8') if l.strip()]; byfile = {}
for r in rows: assert r[2] == '3'; byfile.setdefault(r[0], set()).add(int(r[1]))
out = open(OUT, 'w', encoding='utf-8'); t0 = time.time(); tally = {'NONE': 0, 'NOT SHOWN': 0}
for f in sorted(byfile, key=lambda x: int(x[len('cubiccay_'):-3])):
    with open(DATA + f, 'rb') as src:
        for no, line in enumerate(src, 1):
            if no not in byfile[f]: continue
            A = s6.adjacency(line).astype(np.int64); n = len(A); assert (A == A.T).all() and (A.sum(axis=0) == 3).all() and A.trace() == 0
            M = A @ A + 2 * A - np.eye(n, dtype=np.int64); which = None
            for p in PRIMES:
                if det_nonzero_mod(M.copy(), p): which = p; break
            res = 'NONE' if which else 'NOT SHOWN'; tally[res] += 1
            out.write('%s\t%d\t3\t%s\t%s\n' % (f, no, res, 'the determinant of A^2 + 2A - I is not 0 modulo %d' % which if which else 'the determinant is 0 modulo each of %s' % PRIMES)); out.flush()
out.close()
print('%s: %d graphs by the exact test: no filling (the determinant of A^2 + 2A - I is not 0 modulo a prime) %d; not shown %d (%.0f s)' % (LIST.split('/')[-1], len(rows), tally['NONE'], tally['NOT SHOWN'], time.time() - t0))
