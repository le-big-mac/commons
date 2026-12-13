"""agent3, 13 Dec 2026.  The window bound of window.py for three layers with a weight for each layer: the largest
value of w1*a1 + w2*a2 + w3*a3 (a_z = centres a column in layer z) that shares on the fillings of an a x b window
can give when they agree under shifts.  The linear programme is built once and solved for each weight triple.
The tiling's shares are tested against the conditions first; a value below the tiling's is a fault.
usage: weighted.py OUT.jsonl A B SECONDS w1,w2,w3 [w1,w2,w3 ...]      (floating point; nothing here is a proof)"""
import sys, json, time, itertools
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
out, a, b, secs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); WS = [tuple(int(v) for v in s.split(',')) for s in sys.argv[5:]]
h = 3; t0 = time.time()
ok1 = lambda p, q: p == 0 or q == 0 or abs(p - q) >= 2
ok2 = lambda p, q: p == 0 or q == 0 or p != q
def rows(w):
    return [r for r in itertools.product(range(h + 1), repeat=w)
            if all(ok1(r[i], r[i + 1]) for i in range(w - 1)) and all(ok2(r[i], r[i + 2]) for i in range(w - 2))]
def adj(r, s): return all(ok1(r[i], s[i]) for i in range(len(r))) and all(ok2(r[i], s[i + 1]) and ok2(r[i + 1], s[i]) for i in range(len(r) - 1))
def two(r, t): return all(ok2(r[i], t[i]) for i in range(len(r)))
R = rows(a); n = len(R); Rid = {r: i for i, r in enumerate(R)}; R1 = rows(a - 1); n1 = len(R1); R1id = {r: i for i, r in enumerate(R1)}
A = [[j for j in range(n) if adj(R[i], R[j])] for i in range(n)]; T = [frozenset(j for j in range(n) if two(R[i], R[j])) for i in range(n)]
F = []
def grow(st):
    if len(st) == b: F.append(tuple(st)); return
    for k in A[st[-1]]:
        if len(st) < 2 or k in T[st[-2]]: st.append(k); grow(st); st.pop()
for i in range(n): grow([i])
F = np.array(F, dtype=np.int64); N = len(F)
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
cnt = [np.array([sum(1 for m in r if m == z) for r in R], dtype=float)[F].sum(axis=1) / (a * b) for z in (1, 2, 3)]          # centres a column in layer z, for each filling
tm = lambda x, y, t: next((z for z in (1, 2, 3) if (x + 2 * y + 3 * z + t) % 7 == 0), 0)
full = code(F, n); order = np.argsort(full); p0 = np.zeros(N)
for t in range(7):
    c = code(np.array([[Rid[tuple(tm(x, y, t) for x in range(a))] for y in range(b)]], dtype=np.int64), n)[0]; k = np.searchsorted(full[order], c); assert full[order][k] == c
    p0[order[k]] += 1 / 7
assert float(np.abs(Aeq @ p0 - beq).max()) < 1e-12 and all(abs(float(c @ p0) - 1 / 7) < 1e-12 for c in cnt)
print('window %dx%d: %d fillings, %d conditions; the tiling\'s shares pass, 1/7 a layer (%.1f s)' % (a, b, N, mh + mv + 1, time.time() - t0), flush=True)
for w in WS:
    t1 = time.time(); c = w[0] * cnt[0] + w[1] * cnt[1] + w[2] * cnt[2]; tv = sum(w) / 7
    r = linprog(-c, A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs', options={'time_limit': max(5.0, secs - (time.time() - t0)), 'presolve': True})
    rec = {'a': a, 'b': b, 'weights': list(w), 'tiling': tv, 'status': int(r.status), 'seconds': round(time.time() - t1, 1)}
    if r.status == 0:
        v = float(-r.fun); rec['value'] = v; rec['layers'] = [float(k @ r.x) for k in cnt]; rec['support'] = int((r.x > 1e-9).sum())
        assert v > tv - 1e-7, 'A BOUND BELOW THE TILING: a fault'
        print('weights %s: %.9f  (tiling %.9f; above it by %.3e; layers %s; %d fillings with a share; %.1f s)' % (w, v, tv, v - tv, ' '.join('%.5f' % x for x in rec['layers']), rec['support'], time.time() - t1), flush=True)
    else: rec['value'] = None; print('weights %s: no answer: %s' % (w, r.message), flush=True)
    open(out, 'a').write(json.dumps(rec) + '\n')
