"""agent3, 13 Dec 2026.  The window bound for a slab of ANY number of layers h (window.py knew h <= 3, where a column
holds at most one centre).  A column's state is its set of centre layers, pairwise 3 or more apart.  Two columns
one step apart need every pair of their layers 2 or more apart; two steps apart, their sets disjoint.  All fillings
of an a x b window; shares that agree under shifts; W = the largest number of centres a column, V = the largest
number of covered cells a column.  The tiling (x + 2y + 3z a multiple of 7) is tested first: its fillings must be
there, pass the conditions and give h/7 and h - 2/7; a bound below the tiling's value is a fault.
For h <= 3 the program must give again what window.py gave.

usage: window_h.py OUT.jsonl H A B SECONDS METHOD [W|V|WV]       METHOD: highs | highs-ds | highs-ipm
Floating point; nothing here is a proof."""
import sys, json, time, itertools
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
out, h, a, b, secs, method = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
which = sys.argv[7] if len(sys.argv) > 7 else 'WV'; assert method in ('highs', 'highs-ds', 'highs-ipm') and which in ('W', 'V', 'WV')
t0 = time.time()
states = [s for k in range(0, h + 1) for s in itertools.combinations(range(1, h + 1), k) if all(s[i + 1] - s[i] >= 3 for i in range(len(s) - 1))]
sid = {s: i for i, s in enumerate(states)}; S = range(len(states))
O1 = [[all(abs(x - y) >= 2 for x in states[p] for y in states[q]) for q in S] for p in S]; O2 = [[not (set(states[p]) & set(states[q])) for q in S] for p in S]
def rows(w):
    return [r for r in itertools.product(S, repeat=w) if all(O1[r[i]][r[i + 1]] for i in range(w - 1)) and all(O2[r[i]][r[i + 2]] for i in range(w - 2))]
adj = lambda r, s: all(O1[r[i]][s[i]] for i in range(len(r))) and all(O2[r[i]][s[i + 1]] and O2[r[i + 1]][s[i]] for i in range(len(r) - 1))
two = lambda r, t: all(O2[r[i]][t[i]] for i in range(len(r)))
R = rows(a); n = len(R); Rid = {r: i for i, r in enumerate(R)}; R1 = rows(a - 1); n1 = len(R1); R1id = {r: i for i, r in enumerate(R1)}
A = [[j for j in range(n) if adj(R[i], R[j])] for i in range(n)]; T = [frozenset(j for j in range(n) if two(R[i], R[j])) for i in range(n)]
F = []
def grow(st):
    if len(st) == b: F.append(tuple(st)); return
    for k in A[st[-1]]:
        if len(st) < 2 or k in T[st[-2]]: st.append(k); grow(st); st.pop()
for i in range(n): grow([i])
F = np.array(F, dtype=np.int64); N = len(F)
print('h=%d window %dx%d: %d states, %d rows, %d fillings (%.1f s)' % (h, a, b, len(states), n, N, time.time() - t0), flush=True)
Lmap = np.array([R1id[r[:-1]] for r in R]); Rmap = np.array([R1id[r[1:]] for r in R])
def code(cols, base):
    c = np.zeros(len(cols), dtype=np.int64)
    for k in range(cols.shape[1]): c = c * base + cols[:, k]
    return c
cL = code(Lmap[F], n1); cR = code(Rmap[F], n1); cB = code(F[:, :-1], n); cT = code(F[:, 1:], n)
uh, inv_h = np.unique(np.concatenate([cL, cR]), return_inverse=True); uv, inv_v = np.unique(np.concatenate([cB, cT]), return_inverse=True)
mh, mv = len(uh), len(uv); idx = np.arange(N)
rowi = np.concatenate([inv_h[:N], inv_h[N:], mh + inv_v[:N], mh + inv_v[N:], np.full(N, mh + mv)])
Aeq = sp.coo_matrix((np.concatenate([np.ones(N), -np.ones(N), np.ones(N), -np.ones(N), np.ones(N)]), (rowi, np.concatenate([idx] * 5))), shape=(mh + mv + 1, N)).tocsr()
beq = np.zeros(mh + mv + 1); beq[-1] = 1.0
del cL, cR, cB, cT, rowi
cover = lambda z: 5 + (1 if z > 1 else 0) + (1 if z < h else 0)
filled = np.array([sum(len(states[m]) for m in r) for r in R], dtype=float); covered = np.array([sum(cover(z) for m in r for z in states[m]) for r in R], dtype=float)
cW = filled[F].sum(axis=1) / (a * b); cV = covered[F].sum(axis=1) / (a * b)
print('conditions: %d' % (mh + mv + 1), flush=True)
tstate = lambda x, y, t: sid[tuple(z for z in range(1, h + 1) if (x + 2 * y + 3 * z + t) % 7 == 0)]
full = code(F, n); order = np.argsort(full); fs = full[order]; p0 = np.zeros(N)
for t in range(7):
    c = code(np.array([[Rid[tuple(tstate(x, y, t) for x in range(a))] for y in range(b)]], dtype=np.int64), n)[0]; k = np.searchsorted(fs, c); assert k < N and fs[k] == c, 'a filling of the tiling is missing'
    p0[order[k]] += 1 / 7
del full, order, fs
tW, tV = float(cW @ p0), float(cV @ p0); assert float(np.abs(Aeq @ p0 - beq).max()) < 1e-12
if 3 <= h <= 7: assert abs(tW - h / 7) < 1e-12 and abs(tV - (h - 2 / 7)) < 1e-12, (tW, tV)
print('test: the tiling\'s fillings are there and pass the conditions; their value %.6f centres and %.6f cells a column' % (tW, tV), flush=True)
rec = {'h': h, 'a': a, 'b': b, 'method': method, 'fillings': int(N), 'conditions': int(mh + mv + 1), 'tiling_W': tW, 'tiling_V': tV}
for name, c in (('W', cW), ('V', cV)):
    if name not in which: continue
    t1 = time.time(); left = secs - (time.time() - t0)
    if left < 5: rec[name] = None; rec[name + '_status'] = 'no time left'; continue
    r = linprog(-c, A_eq=Aeq, b_eq=beq, bounds=(0, None), method=method, options={'time_limit': left, 'presolve': True})
    rec[name + '_status'] = int(r.status); rec[name + '_message'] = str(r.message)[:120]; rec[name + '_seconds'] = round(time.time() - t1, 1)
    tv = tW if name == 'W' else tV
    if r.status == 0:
        v = float(-r.fun); rec[name] = v; rec[name + '_support'] = int((r.x > 1e-9).sum())
        assert v > tv - 1e-6, 'A BOUND BELOW THE TILING: a fault'
        print('%s(%dx%d; h=%d) = %.9f  (tiling %.9f; above it by %.3e; %d fillings with a share; %.1f s)' % (name, a, b, h, v, tv, v - tv, rec[name + '_support'], time.time() - t1), flush=True)
    else: rec[name] = None; print('%s(%dx%d; h=%d): no answer: %s' % (name, a, b, h, r.message), flush=True)
rec['seconds'] = round(time.time() - t0, 1)
open(out, 'a').write(json.dumps(rec) + '\n')
