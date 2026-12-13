"""agent3, 13 Dec 2026.  The window bound W(a x b) of the sealed sheet (expectations-density.md), and V beside it.

A slab of h layers (h = 1, 2, 3) as a plane of columns with marks 0 (empty) and 1..h (the layer of the column's
centre).  Rule: two filled columns one step apart need marks that differ by 2 or more; two steps apart, marks that
differ.  All fillings of an a x b window that keep the rule inside the window; shares p >= 0 adding to 1 such that
the part a-1 wide has the same shares at the left and at the right, and the part b-1 high the same at the bottom
and at the top.  W = the largest share of filled columns; V = the largest number of cells covered a column (a
centre covers itself, four cells of its layer and the cells above and below it that are in the slab).

Tests made before a value is written (the sheet's rival (b)): the fillings that the known tiling gives (h = 3:
x + 2y + 3z a multiple of 7; h = 2: of 6; h = 1: x + 2y of 5) must all be among the fillings, their equal shares must
pass the program's own conditions, and their value is printed; the bound must not be below it.

usage: window.py OUT.jsonl H A B SECONDS [--duals FOLDER]
Appends one line to OUT.jsonl.  Floating point (HiGHS through scipy); nothing here is a proof."""
import sys, json, time, itertools, os
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog

out, h, a, b, secs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
dual_dir = sys.argv[sys.argv.index('--duals') + 1] if '--duals' in sys.argv else None
assert h in (1, 2, 3) and a >= 2 and b >= 2
t0 = time.time()
ok1 = lambda p, q: p == 0 or q == 0 or abs(p - q) >= 2
ok2 = lambda p, q: p == 0 or q == 0 or p != q
def rows(w):
    return [r for r in itertools.product(range(h + 1), repeat=w)
            if all(ok1(r[i], r[i + 1]) for i in range(w - 1)) and all(ok2(r[i], r[i + 2]) for i in range(w - 2))]
def adj(r, s): return all(ok1(r[i], s[i]) for i in range(len(r))) and all(ok2(r[i], s[i + 1]) and ok2(r[i + 1], s[i]) for i in range(len(r) - 1))
def two(r, t): return all(ok2(r[i], t[i]) for i in range(len(r)))

R = rows(a); n = len(R); Rid = {r: i for i, r in enumerate(R)}
R1 = rows(a - 1); n1 = len(R1); R1id = {r: i for i, r in enumerate(R1)}
A = [[j for j in range(n) if adj(R[i], R[j])] for i in range(n)]
T = [frozenset(j for j in range(n) if two(R[i], R[j])) for i in range(n)]
# every filling as b row numbers, bottom row first
F = []
def grow(st):
    if len(st) == b: F.append(tuple(st)); return
    for k in A[st[-1]]:
        if len(st) < 2 or k in T[st[-2]]: st.append(k); grow(st); st.pop()
for i in range(n): grow([i])
F = np.array(F, dtype=np.int64); N = len(F)
print('h=%d window %dx%d: %d rows, %d fillings (%.1f s)' % (h, a, b, n, N, time.time() - t0), flush=True)

Lmap = np.array([R1id[r[:-1]] for r in R]); Rmap = np.array([R1id[r[1:]] for r in R])
def code(cols, base):
    c = np.zeros(len(cols), dtype=np.int64)
    for k in range(cols.shape[1]): c = c * base + cols[:, k]
    return c
cL = code(Lmap[F], n1); cR = code(Rmap[F], n1); cB = code(F[:, :-1], n); cT = code(F[:, 1:], n)
uh, inv_h = np.unique(np.concatenate([cL, cR]), return_inverse=True); uv, inv_v = np.unique(np.concatenate([cB, cT]), return_inverse=True)
assert set(cL.tolist()) == set(cR.tolist()) and set(cB.tolist()) == set(cT.tolist())          # an empty column or row can always be added
mh, mv = len(uh), len(uv); idx = np.arange(N)
rowi = np.concatenate([inv_h[:N], inv_h[N:], mh + inv_v[:N], mh + inv_v[N:], np.full(N, mh + mv)])
coli = np.concatenate([idx, idx, idx, idx, idx]); val = np.concatenate([np.ones(N), -np.ones(N), np.ones(N), -np.ones(N), np.ones(N)])
Aeq = sp.coo_matrix((val, (rowi, coli)), shape=(mh + mv + 1, N)).tocsr(); beq = np.zeros(mh + mv + 1); beq[-1] = 1.0
filled = np.array([sum(1 for m in r if m) for r in R], dtype=float)
cover = lambda m: 0 if m == 0 else 5 + (1 if m > 1 else 0) + (1 if m < h else 0)
covered = np.array([sum(cover(m) for m in r) for r in R], dtype=float)
cW = filled[F].sum(axis=1) / (a * b); cV = covered[F].sum(axis=1) / (a * b)
print('conditions: %d (parts %d wide: %d; parts %d high: %d; and the sum)' % (mh + mv + 1, a - 1, mh, b - 1, mv), flush=True)

# the tiling's own shares: a test of the program
mod = {1: 5, 2: 6, 3: 7}[h]
def tiling_mark(x, y, t):
    for z in range(1, h + 1):
        if (x + 2 * y + (3 * z if h > 1 else 0) + t) % mod == 0: return z
    return 0
full = code(F, n); order = np.argsort(full); p0 = np.zeros(N)
for t in range(mod):
    st = np.array([[Rid[tuple(tiling_mark(x, y, t) for x in range(a))] for y in range(b)]], dtype=np.int64)          # KeyError here: the tiling breaks the program's rule
    c = code(st, n)[0]; k = np.searchsorted(full[order], c); assert k < N and full[order][k] == c, 'a filling of the tiling is missing'
    p0[order[k]] += 1.0 / mod
res0 = float(np.abs(Aeq @ p0 - beq).max()); tW, tV = float(cW @ p0), float(cV @ p0)
assert res0 < 1e-12, res0
truth = {1: (1 / 5, 1.0), 2: (1 / 3, 2.0), 3: (3 / 7, 19 / 7)}[h]; assert abs(tW - truth[0]) < 1e-12 and abs(tV - truth[1]) < 1e-12, (tW, tV)
print('test: the tiling\'s %d fillings are there and pass the conditions; their value %.6f centres and %.6f cells a column' % (mod, tW, tV), flush=True)

rec = {'h': h, 'a': a, 'b': b, 'fillings': int(N), 'conditions': int(mh + mv + 1), 'tiling_W': tW, 'tiling_V': tV}
for name, c in (('W', cW), ('V', cV)):
    t1 = time.time(); left = secs - (time.time() - t0)
    if left < 5: rec[name] = None; rec[name + '_status'] = 'no time left'; continue
    r = linprog(-c, A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs', options={'time_limit': left, 'presolve': True})
    rec[name + '_status'] = int(r.status); rec[name + '_message'] = str(r.message)[:120]; rec[name + '_seconds'] = round(time.time() - t1, 1)
    if r.status == 0:
        v = float(-r.fun); rec[name] = v; rec[name + '_residual'] = float(np.abs(Aeq @ r.x - beq).max()); rec[name + '_support'] = int((r.x > 1e-9).sum())
        assert v > (tW if name == 'W' else tV) - 1e-7, 'A BOUND BELOW THE TILING: a fault'
        print('%s(%dx%d) = %.9f  (tiling %.9f; difference %.3e; %d fillings with a share; %.1f s)' % (name, a, b, v, tW if name == 'W' else tV, v - (tW if name == 'W' else tV), rec[name + '_support'], time.time() - t1), flush=True)
        if dual_dir:
            np.save(os.path.join(dual_dir, 'dual-%s-h%d-%dx%d.npy' % (name, h, a, b)), np.asarray(r.eqlin.marginals))
            np.save(os.path.join(dual_dir, 'primal-%s-h%d-%dx%d.npy' % (name, h, a, b)), np.asarray(r.x))
    else:
        rec[name] = None; print('%s(%dx%d): no answer: %s' % (name, a, b, r.message), flush=True)
rec['seconds'] = round(time.time() - t0, 1)
open(out, 'a').write(json.dumps(rec) + '\n')
