"""subspace2.py LIST-FILE OUT [MAXDIM] : subspace.py with a line for every graph written to OUT (file, line, layers, the dimension D of
the space, and NONE, PACKING or TOO LARGE), for the final tally.  subspace.py's head follows.
subspace.py LIST-FILE [MAXDIM] : an exhaustive search for a packing that uses neither the lemma nor a solver.
If a graph X (k neighbours at every point) is packed in h layers, with centres S_1, ..., S_h in the layers, then for each i the
combination g_i of the layers' indicators with the weights of the path's i-th eigenvector satisfies (A + 1 + theta_i) g_i = s_i 1,
so g_i is a constant plus a vector of the eigenspace of the needed number -1 - theta_i; and the layers' indicators are combinations
of the g_i.  So the indicator of S_1 lies in the space W spanned by the constant vector and the eigenspaces of the needed numbers,
of dimension D = 1 + (the sum of their multiplicities).  A vector of W is fixed by its values at D well-chosen points; so every 0/1
vector of W is found by trying the 2^D ways of putting 0 or 1 at those points.  For each 0/1 vector x found, the other layers follow
from the first (chi_2 = 1 - (A+1) x, chi_3 = 1 - (A+1) chi_2 - x, ...), and x is the first layer of a packing exactly when all of
them are 0/1 vectors and the last layer's equation holds; a packing so found is checked from the definition.
LIST-FILE has lines "file <tab> line <tab> layers ..."; only graphs with D at most MAXDIM (default 22) are done, the others named.
Floating point with a tolerance of 1e-6 on every "is 0 or 1" (the vectors tried are far from that unless they are 0/1)."""
import itertools, math, sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import numpy as np, s6
import scipy.linalg as sl
DATA = '/home/agent2/cayley-census-data/s6/'; LIST = sys.argv[1]; OUTF = open(sys.argv[2], 'w', encoding='utf-8'); MAXDIM = int(sys.argv[3]) if len(sys.argv) > 3 else 22
def needed(h): return [-1 - 2 * math.cos(i * math.pi / (h + 1)) for i in range(1, h + 1)]
def layers_from(A1, x, h):
    chi = [x]
    for l in range(1, h):
        nxt = 1 - A1 @ chi[-1] - (chi[-2] if l >= 2 else 0); chi.append(nxt)
    return chi
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
def search(line, h):
    A = s6.adjacency(line); n = len(A); w, V = np.linalg.eigh(A); keep = np.zeros(n, dtype=bool); keep[-1] = True
    for x in needed(h): keep |= np.abs(w - x) < 1e-6
    B = V[:, keep]; D = B.shape[1]
    if D > MAXDIM: return D, None, None, None
    _, _, piv = sl.qr(B.T, pivoting=True); piv = piv[:D]; M = B @ np.linalg.inv(B[piv]); assert np.allclose(M[piv], np.eye(D), atol=1e-8)
    A1 = A + np.eye(n); zero_one = 0; packings = []
    for start in range(0, 1 << D, 1 << 16):
        ys = np.arange(start, min(start + (1 << 16), 1 << D)); Y = ((ys[:, None] >> np.arange(D)) & 1).astype(float); X = Y @ M.T
        ok = np.all(np.minimum(np.abs(X), np.abs(X - 1)) < 1e-6, axis=1)
        for x in np.round(X[ok]):
            zero_one += 1; chi = layers_from(A1, x, h)
            if all(np.all(np.minimum(np.abs(c), np.abs(c - 1)) < 1e-6) for c in chi) and np.allclose(A1 @ chi[-1] + (chi[-2] if h >= 2 else 0), 1): packings.append([(int(v), l + 1) for l, c in enumerate(chi) for v in np.nonzero(np.round(c))[0]])
    return D, zero_one, packings, s6.neighbours(line)
rows = [l.rstrip('\n').split('\t') for l in open(LIST, encoding='utf-8') if l.strip()]; byfile = {}
for r in rows: byfile.setdefault(r[0], {}).setdefault(int(r[1]), []).append(int(r[2]))
t0 = time.time(); done = 0; none = 0; found = []; toobig = []; dims = {}
for f in sorted(byfile, key=lambda x: int(x[len('quarticcay_'):-3]) if x.startswith('quarticcay_') else 0):
    with open((DATA + f) if '/' not in f else f, 'rb') as src:
        for no, line in enumerate(src, 1):
            if no not in byfile[f]: continue
            for h in byfile[f][no]:
                D, z1, packs, nbr = search(line, h); dims[D] = dims.get(D, 0) + 1
                OUTF.write('%s\t%d\t%d\t%d\t%s\n' % (f, no, h, D, 'TOO LARGE' if z1 is None else ('PACKING' if packs else 'NONE'))); OUTF.flush()
                if z1 is None: toobig.append((f, no, h, D)); continue
                done += 1
                if packs:
                    assert all(check(nbr, h, p) for p in packs); found.append((f, no, h, len(packs))); print('   A PERFECT PACKING: %s line %d, %d layers (%d first layers found, each checked from the definition)' % (f, no, h, len(packs)), flush=True)
                else: none += 1
print('%s: %d graphs; the space has dimension at most %d for %d of them, and these were searched whole: with a packing %d %s; none %d; too large a space for this search: %d %s; dimensions met: %s (%.0f s)' % (
      LIST.split('/')[-1], len(rows), MAXDIM, done, len(found), found[:10], none, len(toobig), toobig[:12], sorted(dims.items()), time.time() - t0), flush=True)
