# Reader, twelfth look: the lines of the proof of Lemma 6 tried one by one on single boxes (at the eleventh look the
# reader's test held only the box's total against the polynomial):
#   (1) the largest value of every long window against T(a, w) of its class;
#   (2) the largest rest R(q) of every block against T0(t) of its type;
#   (3) the number of windows of every class and of blocks of every type against the lemma's products n_i and m_i.
# usage: python -I -B rdr12_lines.py FILE.json m,n,h [m,n,h ...]
import sys, os, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L
import rdr11_box as B

path = sys.argv[1]
D, K, U = L.read(path); I = D + 1; C = D + 2
assert not L.test_M(D, U)
T = L.all_T(D, U); T0 = L.all_T0(D, K, U)
print("%s: D = %d; (M) holds; %d values T, %d values T0" % (os.path.basename(path), D, len(T), len(T0)), flush=True)
for arg in sys.argv[2:]:
    N = tuple(int(v) for v in arg.split(",")); t0 = time.time()
    assert all(v >= 2 * D + 6 for v in N)
    acc = {}; nwin = {}; badw = 0; nw = 0
    for a in range(3):
        e = [L.side(a, i) for i in range(3)]
        for p in itertools.product(*[range(N[i] - e[i] + 1) for i in range(3)]):
            w = []; S = []
            for i in range(3):
                if p[i] <= D: w.append(p[i])
                elif N[i] - e[i] - p[i] <= D: w.append(N[i] - e[i] - p[i]); S.append(i)
                else: w.append(I)
            w = tuple(w); S = tuple(S)
            g, best = B.numbers_of(D, U, a, w, S)
            nw += 1; nwin[(a, w)] = nwin.get((a, w), 0) + 1
            if best != T[(a, w)]: badw += 1
            for j in range(4):
                o = L.corner_of(a, j); q = (p[0] + o[0], p[1] + o[1], p[2] + o[2])
                if q not in acc: acc[q] = [0] * L.NA
                A = acc[q]; gj = g[j]
                for k in range(L.NA): A[k] += gj[k]
    bcount = [[sum(1 for q in range(N[i] - 2) if q <= x <= q + 2) for x in range(N[i])] for i in range(3)]
    badb = 0; nblk = {}
    for q in itertools.product(*[range(N[i] - 2) for i in range(3)]):
        sh = {c: K // (bcount[0][q[0] + c[0]] * bcount[1][q[1] + c[1]] * bcount[2][q[2] + c[2]]) for c in L.CELLS}
        ch = [sum(sh[c] for c in L.CELLS if m >> (9 * c[0] + 3 * c[1] + c[2]) & 1) for m in L.ARR]
        A = acc[q]; r = max(ch[k] - A[k] for k in range(L.NA))
        t = tuple(q[i] if q[i] <= D + 1 else (N[i] - 3 - q[i] if N[i] - 3 - q[i] <= D + 1 else C) for i in range(3))
        nblk[t] = nblk.get(t, 0) + 1
        if r != T0[t]: badb += 1
    badc = sum(1 for (a, w) in T if nwin.get((a, w), 0) != (2 if w[0] <= D else N[0] - L.side(a, 0) - 2 * D - 1) * (2 if w[1] <= D else N[1] - L.side(a, 1) - 2 * D - 1) * (2 if w[2] <= D else N[2] - L.side(a, 2) - 2 * D - 1))
    badt = sum(1 for t in T0 if nblk.get(t, 0) != (2 if t[0] <= D + 1 else N[0] - 2 * D - 6) * (2 if t[1] <= D + 1 else N[1] - 2 * D - 6) * (2 if t[2] <= D + 1 else N[2] - 2 * D - 6))
    print("box %s: long windows %d, with a largest value other than T of their class: %d; blocks %d, with a largest rest other than T0 of their type: %d; classes whose number of windows is not the lemma's product: %d of %d; types whose number of blocks is not: %d of %d; %.0f s" % (
        "x".join(map(str, N)), nw, badw, len(acc), badb, badc, len(T), badt, len(T0), time.time() - t0), flush=True)
