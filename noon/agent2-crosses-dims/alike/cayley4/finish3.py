"""finish3.py S6-FILE LINE H I [MAXVEC] : finish2.py with the listing of the vectors made faster (the rows of the probe points are cut out
of the matrix once, not at every step; the same tries in the same order).  finish2.py's head follows.
finish2.py S6-FILE LINE H I [MAXVEC] : AS finish.py, WITH TWO CHANGES (15 December 2026): (1) the search is by PATTERNS: at each point exactly
one set of layers is chosen among those that its letter allows (the empty set among them), so that a letter with several sets is
used in full (finish.py allowed every layer that any of the sets holds); (2) i may be even (then the constant alpha_i is 0 and the
zero vector is among the vectors; for it the search is long).  finish.py's head follows.
finish.py S6-FILE LINE H I [MAXVEC] : for a graph that the alphabet test (alphabet.py) does not exclude: every vector g_I of alpha_I + E_I
with letters only is found again, and for each the search for a packing is finished.  A letter says, at each point, in which layers
that point can be a centre (the sets of layers, no two fewer than three apart, whose sum of u_I is that letter); the exact cover
search (Algorithm X: every cell of the pile in exactly one cross) is run with only those centres allowed.  Every packing has a
vector g_I with letters only, and its centres are among those the vector allows; so if the search finds nothing for every vector,
the graph has NO packing, and what it finds is a packing, which is checked from the definition and written to found/.
The census file is DATA: read, never run."""
import itertools, json, math, sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import numpy as np, s6
import scipy.linalg as sl
sys.setrecursionlimit(1000000)
SRC, LINE, H, I = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); MAXVEC = int(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 9
def patterns(h):
    out = [()]
    for r in range(1, h + 1):
        for c in itertools.combinations(range(1, h + 1), r):
            if all(c[j + 1] - c[j] >= 3 for j in range(len(c) - 1)): out.append(c)
    return out
def vectors(A, lam, letters, alpha):
    n = len(A); w, V = np.linalg.eigh(A); sel = np.abs(w - lam) < 1e-6; m = int(sel.sum()); assert m >= 1
    B = V[:, sel]; _, _, piv = sl.qr(B.T, pivoting=True); piv = piv[:m]; M = B @ np.linalg.inv(B[piv]); const = alpha * (1 - M.sum(axis=1)); L = np.array(letters)
    rest = [r for r in range(n) if r not in set(piv.tolist())]; probe = rest[:: max(1, len(rest) // 24)][:24]; head = min(m, 4); tail = m - head; found = []
    tails = np.array(list(itertools.product(letters, repeat=min(tail, 6)))) if tail else np.zeros((1, 0)); mid = tail - tails.shape[1]
    Mp = M[probe]; nf = head + mid; TP = tails @ Mp[:, nf:].T; cp = const[probe]; Mh = Mp[:, :nf]
    for hd in itertools.product(letters, repeat=head):
        for md in (itertools.product(letters, repeat=mid) if mid > 0 else [()]):
            fixed = np.array(hd + md); G = (Mh @ fixed + cp)[None, :] + TP
            ok = np.all(np.min(np.abs(G[:, :, None] - L), axis=2) < 1e-6, axis=1)
            for t in tails[ok]:
                g = M @ np.concatenate([fixed, t]) + const
                if np.all(np.min(np.abs(g[:, None] - L), axis=1) < 1e-6): found.append(g)
    return m, found
def cover(nbr, h, allowed):
    n = len(nbr); cells = [(v, z) for v in range(n) for z in range(1, h + 1)] + [('P', v) for v in range(n)]
    star = lambda v, l: [(v, l)] + [(u, l) for u in nbr[v]] + [(v, z) for z in (l - 1, l + 1) if 1 <= z <= h]
    Y = {}
    for v in range(n):
        for p in allowed[v]:
            items = [('P', v)] + [c for l in p for c in star(v, l)]; assert len(set(items)) == len(items); Y[(v, p)] = items
    X = {c: set() for c in cells}
    for o, items in Y.items():
        for it in items: X[it].add(o)
    tried = [0]; sol = []
    def select(r):
        cols = []
        for j in Y[r]:
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].remove(i)
            cols.append(X.pop(j))
        return cols
    def deselect(r, cols):
        for j in reversed(Y[r]):
            X[j] = cols.pop()
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].add(i)
    def solve():
        if not X: return True
        c = min(X, key=lambda c: len(X[c]))
        for r in sorted(X[c]):
            tried[0] += 1; sol.append(r); cols = select(r)
            if solve(): return True
            deselect(r, cols); sol.pop()
        return False
    return solve(), tried[0], list(sol)
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
with open(SRC, 'rb') as f:
    for no, line in enumerate(f, 1):
        if no == LINE: break
    else: raise SystemExit('the file has no line %d' % LINE)
A = s6.adjacency(line); nbr = s6.neighbours(line); n = len(A); k = int(A[0].sum()); t0 = time.time()
th = 2 * math.cos(I * math.pi / (H + 1)); u = [math.sin(I * l * math.pi / (H + 1)) / math.sin(I * math.pi / (H + 1)) for l in range(1, H + 1)]; s = sum(u); alpha = 0.0 if abs(s) < 1e-9 else s / (k + 1 + th)
by_letter = {}
for p in patterns(H): by_letter.setdefault(round(sum(u[l - 1] for l in p), 9), []).append(p)
letters = sorted(by_letter); m, found = vectors(A, -1 - th, letters, alpha); name = '%s line %d' % (SRC.split('/')[-1], LINE)
print('%s, %d points, %d layers, i = %d: the number %.4f occurs %d times; vectors with letters only: %d (%.0f s)' % (name, n, H, I, -1 - th, m, len(found), time.time() - t0), flush=True)
packs = 0; most = 0; first = None
for g in found[:MAXVEC]:
    allowed = [by_letter[min(letters, key=lambda y: abs(y - g[v]))] for v in range(n)]
    ans, tried, sol = cover(nbr, H, allowed); most = max(most, tried)
    if ans:
        sol = [(v, l) for v, p in sol for l in p]; assert check(nbr, H, sol); packs += 1
        if first is None: first = sol
if first is not None:
    out = SRC.split('/')[-1].replace('.s6', '') + '.line-%d.h-%d.packing.json' % (LINE, H)
    json.dump({'file': SRC.split('/')[-1], 'line': LINE, 'layers': H, 'points': n, 'neighbours': nbr, 'centres': sorted(first)}, open('/home/agent2/cayley-census/found/' + out, 'w'))
print('%s: of %d vectors, %d lead to A PERFECT PACKING (each checked from the definition)%s; the most choices tried for one vector: %d (%.0f s)' % (name, min(len(found), MAXVEC), packs, '; the first is written to found/' if packs else ': NO PACKING', most, time.time() - t0), flush=True)
