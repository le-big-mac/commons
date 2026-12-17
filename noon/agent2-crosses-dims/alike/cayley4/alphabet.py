"""alphabet.py LIST OUT [MAXLOG] : an exhaustive test that uses neither the lemma nor a solver, for graphs whose needed numbers have small
multiplicity.  If X (k neighbours at every point) is packed in h layers, then for each i = 1..h the vector
      g_i = sum over the layers l of u_i(l) * (indicator of the centres of layer l),     u_i(l) = sin(i l pi/(h+1)) / sin(i pi/(h+1)),
satisfies (A + 1 + theta_i) g_i = (sum of the u_i(l)) 1 with theta_i = 2 cos(i pi/(h+1)): it is a known constant alpha_i plus a vector
of the eigenspace E_i of the needed number -1 - theta_i.  And at each point g_i takes one of a few values: the sums of u_i over the
layers in which that point is a centre (no two of them fewer than three apart): the ALPHABET of i.
A vector of alpha_i + E_i is fixed by its values at m well-chosen points (m the multiplicity); so ALL vectors of that kind are found
by trying every way of giving those m points a letter of the alphabet and keeping the vectors whose every entry is a letter.
If for some i there is NO such vector, the graph cannot be packed.  (For i with alpha_i = 0 the zero vector always qualifies, so
only the i with a constant are a test by themselves: the odd i.)
For each graph of the list the cheapest odd i is taken (the fewest tries: alphabet^multiplicity); graphs for which that exceeds
10^MAXLOG tries (default 8.5) are named and left.  Writes to OUT the graphs that are not excluded, with the number of vectors found.
Floating point; "is a letter" within 1e-6."""
import itertools, math, sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import numpy as np, s6
import scipy.linalg as sl
DATA = '/home/agent2/cayley-census-data/s6/'; LIST, OUT = sys.argv[1], sys.argv[2]; MAXLOG = float(sys.argv[3]) if len(sys.argv) > 3 else 8.5
def patterns(h):
    out = [()]
    for r in range(1, h + 1):
        for c in itertools.combinations(range(1, h + 1), r):
            if all(c[j + 1] - c[j] >= 3 for j in range(len(c) - 1)): out.append(c)
    return out
def setup(h, k):
    S = []
    for i in range(1, h + 1):
        th = 2 * math.cos(i * math.pi / (h + 1)); u = [math.sin(i * l * math.pi / (h + 1)) / math.sin(i * math.pi / (h + 1)) for l in range(1, h + 1)]
        letters = sorted(set(round(sum(u[l - 1] for l in p), 9) for p in patterns(h))); s = sum(u); alpha = 0.0 if abs(s) < 1e-9 else s / (k + 1 + th)
        S.append((i, -1 - th, u, letters, alpha))
    return S
def vectors(A, lam, letters, alpha, maxlog):
    n = len(A); w, V = np.linalg.eigh(A); sel = np.abs(w - lam) < 1e-6; m = int(sel.sum())
    if m == 0: return 0, []          # (the needed number is no eigenvalue: only the constant is left, and it is no letter)
    if m * math.log10(len(letters)) > maxlog: return m, None
    B = V[:, sel]; _, _, piv = sl.qr(B.T, pivoting=True); piv = piv[:m]; M = B @ np.linalg.inv(B[piv]); assert np.allclose(M[piv], np.eye(m), atol=1e-8)
    const = alpha * (1 - M.sum(axis=1)); L = np.array(letters)          # g = M g_piv + alpha (1 - M 1)
    rest = [r for r in range(n) if r not in set(piv.tolist())]; probe = rest[:: max(1, len(rest) // 24)][:24]
    head = min(m, 4); tail = m - head; found = []
    tails = np.array(list(itertools.product(letters, repeat=min(tail, 6)))) if tail else np.zeros((1, 0))
    mid = tail - tails.shape[1]          # letters handled by an outer loop when m is large
    for hd in itertools.product(letters, repeat=head):
        for md in (itertools.product(letters, repeat=mid) if mid > 0 else [()]):
            fixed = np.array(list(hd) + list(md)); base = M[np.ix_(probe, range(len(fixed)))] @ fixed + const[probe]
            G = base[None, :] + tails @ M[np.ix_(probe, range(len(fixed), m))].T
            ok = np.all(np.min(np.abs(G[:, :, None] - L), axis=2) < 1e-6, axis=1)
            for t in tails[ok]:
                gp = np.concatenate([fixed, t]); g = M @ gp + const
                if np.all(np.min(np.abs(g[:, None] - L), axis=1) < 1e-6): found.append(g)
    return m, found
rows = [l.rstrip('\n').split('\t') for l in open(LIST, encoding='utf-8') if l.strip()]; byfile = {}
for r in rows: byfile.setdefault(r[0], {}).setdefault(int(r[1]), []).append(int(r[2]))
t0 = time.time(); left = []; excluded = 0; toobig = 0
for f in sorted(byfile, key=lambda x: int(x[len('quarticcay_'):-3]) if x.startswith('quarticcay_') else 0):
    with open((DATA + f) if '/' not in f else f, 'rb') as src:
        for no, line in enumerate(src, 1):
            if no not in byfile[f]: continue
            A = s6.adjacency(line); n = len(A); k = int(A[0].sum()); w = np.linalg.eigvalsh(A)
            for h in byfile[f][no]:
                S = [x for x in setup(h, k) if abs(x[4]) > 1e-12]; cost = sorted((int(np.sum(np.abs(w - lam) < 1e-6)) * math.log10(len(letters)), i) for i, lam, u, letters, alpha in S)
                i = cost[0][1]; _, lam, u, letters, alpha = next(x for x in S if x[0] == i); m, found = vectors(A, lam, letters, alpha, MAXLOG)
                if found is None:
                    toobig += 1; left.append((f, no, h, 'too many tries')); print('%s line %d, %d points, %d layers: the cheapest is i = %d with %d letters and multiplicity %d: TOO MANY TRIES, left' % (f.split('/')[-1], no, n, h, i, len(letters), m), flush=True)
                elif not found:
                    excluded += 1; print('%s line %d, %d points, %d layers: i = %d (the number %.4f, %d times; %d letters; %d tries): NO vector of the eigenspace has letters only: NO PACKING (%.0f s)' % (f.split('/')[-1], no, n, h, i, lam, m, len(letters), len(letters) ** m, time.time() - t0), flush=True)
                else:
                    left.append((f, no, h, '%d vectors for i = %d' % (len(found), i))); print('%s line %d, %d points, %d layers: i = %d (the number %.4f, %d times; %d letters): %d VECTORS WITH LETTERS ONLY: not excluded (%.0f s)' % (f.split('/')[-1], no, n, h, i, lam, m, len(letters), len(found), time.time() - t0), flush=True)
open(OUT, 'w', encoding='utf-8').write(''.join('%s\t%d\t%d\t%s\n' % t for t in left))
print('%s: %d graphs; excluded (no vector with letters only): %d; with such vectors: %d; too many tries: %d (%.0f s)' % (LIST.split('/')[-1], len(rows), excluded, len(left) - toobig, toobig, time.time() - t0), flush=True)
