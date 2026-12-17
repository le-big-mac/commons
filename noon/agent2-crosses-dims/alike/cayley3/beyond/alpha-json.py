"""cubic/beyond/alpha-json.py FILE OUT [MAXLOG] : high/alpha3b.py's search by letters on the graph of a json file (written by make-alpha-json.py;
the functions are alpha3b.py's own, letter for letter; see its head for what the search is and why it is exhaustive)."""
import itertools, json, math, os, sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import numpy as np, s6
import scipy.linalg as sl
H = '/home/agent2/cayley-census/cubic/'; DATA = '/home/agent2/cayley-census-data/s6-cubic/'; LIST, OUT = sys.argv[1], sys.argv[2]; MAXLOG = float(sys.argv[3]) if len(sys.argv) > 3 else 13.5
PART, OF = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
R2 = math.sqrt(2); LAM = -1 - R2; ALPHA = (2 + R2) / (4 + R2); LETTERS = [0.0, 1.0, R2]; L = np.array(LETTERS); TOL = 1e-6
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
def finish(nbr, g):
    """the vector's B, A-or-C and other points; None if the hand's rules fail, else the centres of a filling"""
    n = len(nbr); kind = [int(np.argmin(np.abs(L - x))) for x in g]          # 0 neither, 1 A or C, 2 B
    differ = [[] for _ in range(n)]
    for v in range(n):
        ac = [u for u in nbr[v] if kind[u] == 1]; b = [u for u in nbr[v] if kind[u] == 2]
        if kind[v] == 2:
            if ac or b: return None
        elif kind[v] == 1:
            if len(ac) != 1 or b: return None
            differ[v].append(ac[0])
        else:
            if len(ac) != 2 or len(b) != 1: return None
            differ[ac[0]].append(ac[1]); differ[ac[1]].append(ac[0])
    col = [-1] * n
    for s in range(n):
        if kind[s] != 1 or col[s] >= 0: continue
        col[s] = 0; q = [s]
        for v in q:
            for u in differ[v]:
                if col[u] < 0: col[u] = 1 - col[v]; q.append(u)
                elif col[u] == col[v]: return None
    code = sorted([(v, 1) for v in range(n) if kind[v] == 1 and col[v] == 0] + [(v, 2) for v in range(n) if kind[v] == 2] + [(v, 3) for v in range(n) if kind[v] == 1 and col[v] == 1])
    return code if check(nbr, 3, code) else None
def vectors(A, maxlog):
    n = len(A); w, V = sl.eigh(A.astype(float), subset_by_value=(LAM - 1e-6, LAM + 1e-6), driver='evr'); m = len(w)
    if m == 0: return 0, []          # (the needed number is no eigenvalue: only the constant is left, and it is no letter)
    if m * math.log10(3) > maxlog: return m, None
    assert np.allclose(A @ V, LAM * V, atol=1e-7), 'the vectors are not eigenvectors'
    _, _, piv = sl.qr(V.T, pivoting=True); piv = piv[:m]; M = V @ np.linalg.inv(V[piv]); assert np.allclose(M[piv], np.eye(m), atol=1e-8)
    const = ALPHA * (1 - M.sum(axis=1)); pset = set(piv.tolist()); rest = [r for r in range(n) if r not in pset]
    # the points tried first: those whose row of M is largest (they refuse most tries)
    order = sorted(rest, key=lambda r: -float(np.abs(M[r]).sum())); probe = order[:32]
    if m > 10:
        kappa = float(np.linalg.cond(V[piv])); return m, middle(M, const, m, order, 1e-7 if kappa < 1e4 else TOL)          # (the narrow look-up only where the reckoning's error is far below it)
    head = min(m, 4); tail = m - head; found = []
    tails = np.array(list(itertools.product(LETTERS, repeat=min(tail, 6)))) if tail else np.zeros((1, 0)); mid = tail - tails.shape[1]
    Mp = M[probe]; cp = const[probe]; nf = head + max(mid, 0)
    for hd in itertools.product(LETTERS, repeat=head):
        for md in (itertools.product(LETTERS, repeat=mid) if mid > 0 else [()]):
            fixed = np.array(list(hd) + list(md)); base = Mp[:, :nf] @ fixed + cp
            G = base[None, :] + tails @ Mp[:, nf:].T
            ok = np.all(np.min(np.abs(G[:, :, None] - L), axis=2) < TOL, axis=1)
            for t in tails[ok]:
                g = M @ np.concatenate([fixed, t]) + const
                if np.all(np.min(np.abs(g[:, None] - L), axis=1) < TOL): found.append(g)
    return m, found
def middle(M, const, m, order, keytol):
    """meeting in the middle: the pivots 0..h1-1 and h1..m-1; four rows joined by fixed weights into one number (the look-up), and by other weights into a second (the first sieve of the pairs)"""
    h1 = m // 2; h2 = m - h1; rows4 = order[:4]; wt = np.array([1.0, 1.7320508, 2.2360680, 3.3166248]); wt2 = np.array([2.6457513, 1.0, 3.6055513, 1.4142136]); found = []
    def table(cols, w):          # every try of some pivots: its part at the four rows, joined by the weights w (the last pivot varies fastest)
        vals = np.zeros(1)
        for j in cols: vals = (vals[:, None] + (L * float(w @ M[rows4, j]))[None, :]).reshape(-1)
        return vals
    T2 = table(range(h1, m), wt); o2 = np.argsort(T2, kind='stable'); S2 = T2[o2]; U2 = table(range(h1, m), wt2)[o2]; c0 = float(wt @ const[rows4]); c0b = float(wt2 @ const[rows4])
    quad = list(itertools.product(LETTERS, repeat=4)); combos = np.array([float(wt @ np.array(c)) for c in quad]); combos2 = np.array([float(wt2 @ np.array(c)) for c in quad]); NQ = len(quad)
    T1 = table(range(0, h1), wt); T1b = table(range(0, h1), wt2); tol = keytol * float(wt.sum()) * 2; tol2 = keytol * float(wt2.sum()) * 2; probe = order[:32]; Mp = M[probe]; cp = const[probe]; BLOCK = 20000
    def digits(idx, k):          # the letters of the tries numbered idx (an array), as an array of len(idx) by k (the last pivot varies fastest)
        out = np.zeros((len(idx), k)); idx = idx.copy()
        for jj in range(k - 1, -1, -1): out[:, jj] = L[idx % 3]; idx //= 3
        return out
    for start in range(0, len(T1), BLOCK):
        blk = T1[start:start + BLOCK]; want = (combos[None, :] - c0 - blk[:, None]).reshape(-1)          # the second half's part, for every try of the block and every choice of letters at the four rows
        lo = np.searchsorted(S2, want - tol, side='left'); hi = np.searchsorted(S2, want + tol, side='right'); cnt = hi - lo; hit = np.nonzero(cnt > 0)[0]
        if len(hit) == 0: continue
        rep = cnt[hit]; tot = int(rep.sum()); i1 = np.repeat(start + hit // NQ, rep); ci = np.repeat(hit % NQ, rep); pos = np.repeat(lo[hit], rep) + (np.arange(tot) - np.repeat(np.cumsum(rep) - rep, rep))          # every pair that the look-up names, with its choice of letters
        keep = np.abs(T1b[i1] + U2[pos] + c0b - combos2[ci]) < tol2          # the same four rows and letters, joined by the second weights
        i1 = i1[keep]; i2 = o2[pos[keep]]
        for a in range(0, len(i1), 200000):          # the pairs that stay, held against 32 rows, all at once; the few that pass, against all rows
            X = digits(i1[a:a + 200000], h1); Y = digits(i2[a:a + 200000], h2); G = X @ Mp[:, :h1].T + Y @ Mp[:, h1:].T + cp[None, :]
            ok = np.nonzero(np.all(np.min(np.abs(G[:, :, None] - L), axis=2) < TOL, axis=1))[0]
            for q in ok:
                g = M @ np.concatenate([X[q], Y[q]]) + const
                if np.all(np.min(np.abs(g[:, None] - L), axis=1) < TOL): found.append(g)
    uniq = []
    for g in found:
        if not any(np.max(np.abs(g - u)) < 1e-5 for u in uniq): uniq.append(g)
    return uniq
g_ = json.load(open(LIST)); nbr = g_['neighbours']; n = len(nbr); A = np.zeros((n, n))
for v_, r_ in enumerate(nbr): A[v_, r_] = 1.0
assert (A.sum(axis=0) == 3).all() and (A == A.T).all() and A.trace() == 0
t0 = time.time(); m, found = vectors(A, MAXLOG)
if found is None: verdict = 'NOT DECIDED'; info = 'multiplicity %d: 3^%d tries are too many' % (m, m)
else:
    code = None
    for g in found:
        code = finish(nbr, g)
        if code: break
    if code:
        verdict = 'A PERFECT PACKING'; assert check(nbr, 3, code) and not check(nbr, 3, code[1:])
        json.dump({'file': LIST.split('/')[-1], 'layers': 3, 'points': n, 'neighbours': nbr, 'centres': code, 'found by': 'the search by letters'}, open(LIST.replace('.json', '.by-letters.h-3.packing.json'), 'w'))
    else: verdict = 'NONE'
    info = 'multiplicity %d: 3^%d tries; vectors with letters only: %d' % (m, m, len(found))
line = '%s\t%d points\t3\t%s\t%s\t%.0f s' % (LIST.split('/')[-1], n, verdict, info, time.time() - t0)
open(OUT, 'w', encoding='utf-8').write(line + '\n'); print(line)
