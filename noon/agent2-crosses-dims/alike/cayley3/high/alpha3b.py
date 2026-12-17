"""cubic/high/alpha3b.py LIST OUT [MAXLOG] [PART OF] : alpha3.py with a faster meeting in the middle (a narrower look-up where the pivots' matrix is well
conditioned, and a second number that sieves the pairs: see make-alpha3b.py); what it decides is the same.  alpha3.py's head follows.
cubic/high/alpha3.py LIST OUT [MAXLOG] [PART OF] : the alphabet search of the first list (../../alphabet.py), made for graphs with THREE
neighbours and three layers and finished here to the end: an exhaustive test that uses neither a solver nor my search by colours.
If the graph is filled, with A, B, C the points that are centres in the first, the middle and the third layer, then the vector
      g = (1 on A and on C, sqrt 2 on B, 0 elsewhere)
satisfies (Adj + 1 + sqrt 2) g = (2 + sqrt 2) 1 (read off the three equations of a filling); so g is the constant
alpha = (2 + sqrt 2)/(4 + sqrt 2) plus a vector of the eigenspace E of the needed number -1 - sqrt 2, and every entry of g is one
of the three LETTERS 0, 1, sqrt 2.  A vector of alpha + E is fixed by its values at m well-chosen points (m the multiplicity of
-1 - sqrt 2); so ALL such vectors with letters only are found by trying every way of giving those m points a letter (3^m tries)
and keeping the vectors whose every entry is a letter.  Each vector kept says which points are B, which are A or C, which neither;
it is finished by hand's rules: every A-or-C point must have exactly one A-or-C neighbour (they are one A and one C), and every
other point that is not B exactly two, one A and one C; that is a colouring with two colours of a graph of "must differ", done by
going round it.  Every filling so found is CHECKED FROM THE DEFINITION.  If no vector leads to a filling, the graph has none.
For m above 10 the tries are not made one by one: the m points are cut into two halves; for a few rows of the reckoning the
first half's part and the second half's part must add up to a letter, so for every try of the first half and every choice of
letters at those rows the second half's part is KNOWN, and is looked up in a sorted table of the second half's tries (meeting in
the middle); every pair so found is then held against ALL rows.  Nothing is lost by it: a vector with letters only passes the
look-up at its own letters.  Graphs with more than 10^MAXLOG tries (default 13.5: m up to 28) are left NOT DECIDED.
The eigenspace is worked out in floating point (LAPACK's routine for the eigenvectors in a narrow span round the needed number);
"is a letter" means within 1e-6.  OUT gets a line a graph: file, line, 3, the verdict, and m, the tries and the vectors kept.
With PART and OF only the lines of the list whose number leaves PART modulo OF.  The census file is DATA: read, never run."""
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
rows = [l.rstrip('\n').split('\t') for l in open(LIST, encoding='utf-8') if l.strip()]; rows = [r for k, r in enumerate(rows) if k % OF == PART]; byfile = {}
for r in rows: assert r[2] == '3'; byfile.setdefault(r[0], set()).add(int(r[1]))
os.makedirs(H + 'found-alpha', exist_ok=True)
out = open(OUT, 'w', encoding='utf-8'); t0 = time.time(); tally = {'A PERFECT PACKING': 0, 'NONE': 0, 'NOT DECIDED': 0}
for f in sorted(byfile, key=lambda x: int(x[len('cubiccay_'):-3])):
    with open(DATA + f, 'rb') as src:
        for no, line in enumerate(src, 1):
            if no not in byfile[f]: continue
            A = s6.adjacency(line); nbr = s6.neighbours(line); n = len(A); assert (A.sum(axis=0) == 3).all() and (A == A.T).all()
            m, found = vectors(A, MAXLOG)
            if found is None: verdict = 'NOT DECIDED'; info = 'multiplicity %d: 3^%d tries are too many' % (m, m)
            else:
                code = None
                for g in found:
                    code = finish(nbr, g)
                    if code: break
                if code:
                    verdict = 'A PERFECT PACKING'; json.dump({'file': f, 'line': no, 'layers': 3, 'points': n, 'neighbours': nbr, 'centres': code}, open(H + 'found-alpha/%s.line-%d.h-3.packing.json' % (f.replace('.s6', ''), no), 'w'))
                else: verdict = 'NONE'
                info = 'multiplicity %d: 3^%d tries; vectors with letters only: %d' % (m, m, len(found))
            tally[verdict] += 1; out.write('%s\t%d\t3\t%s\t%s\n' % (f, no, verdict, info)); out.flush()
out.close()
print('%s%s: %d graphs by the alphabet search: with a packing %d (each checked from the definition); none %d; not decided (too many tries) %d (%.0f s)' % (LIST.split('/')[-1], ' (part %d of %d)' % (PART, OF) if OF > 1 else '', len(rows), tally['A PERFECT PACKING'], tally['NONE'], tally['NOT DECIDED'], time.time() - t0))
