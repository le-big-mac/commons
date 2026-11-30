# Referee, second look: Remark F (F3) of the revised text: a multiset of twenty elements with first split (8,8,4) on Z_105
# in which N_5(A) is empty for A = X u X' and yet signings of S' fall into case 2 of Lemma S884 (1).
# Everything from the definition (rf_lib): all signings, every divisor.
import numpy as np
import rf_lib as L
S12 = L.signs(12); S8 = L.signs(8)
def count(B, n):
    j0, sizes, parts = L.split3(B, n)
    assert sizes == (8, 8, 4), sizes
    X = [B[i] for i in parts[0]]; Xp = [B[i] for i in parts[1]]; Z = [B[i] for i in parts[2]]
    els = X + Xp + Z
    sX = S12[:, :8].sum(axis=1).astype(int)[:, None] + np.zeros(256, dtype=int)[None, :]
    sXp = S12[:, 8:].sum(axis=1).astype(int)[:, None] + S8[:, :4].sum(axis=1).astype(int)[None, :]
    sZ = np.zeros(4096, dtype=int)[:, None] + S8[:, 4:].sum(axis=1).astype(int)[None, :]
    f0 = (sX + sXp + sZ) == 0
    II = np.zeros((4096, 256), dtype=bool); N = np.zeros((4096, 256), dtype=bool); III = np.zeros((4096, 256), dtype=bool)
    for d in L.divisors(n):
        if d == 1:
            continue
        M = L.vecs(els, d).astype(np.float64)
        VC = np.ascontiguousarray((S12 @ M[:12]).astype(np.int32)); VW = np.ascontiguousarray((-(S8 @ M[12:])).astype(np.int32))
        dic = {}
        for w in range(256):
            dic.setdefault(VW[w].tobytes(), []).append(w)
        v = L.v3(d)
        tgt = N if v == 0 else (II if v == j0 else III)
        assert v == 0 or v >= j0
        for i in range(4096):
            ws = dic.get(VC[i].tobytes())
            if ws is not None:
                tgt[i, ws] = True
    eq = (sX == sXp) & (sXp == sZ)
    Sp = II & ~f0 & ~eq
    c1 = Sp & (sX == sXp)
    c2 = Sp & (sX != sXp) & (sX != sZ)
    c3 = Sp & ~c1 & ~c2
    A = X + Xp
    pa = L.pieces(A, n)
    S16 = L.signs(16)
    n5 = int((L.bad_at(A, 5) & (S16.sum(axis=1) != 0)).sum()) if n % 5 == 0 else 0
    out = int((f0 | N | II | III).sum()) - int(f0.sum())
    return dict(split=sizes, out=out, S=int(Sp.sum()), case1=int(c1.sum()), case2=int(c2.sum()), case3=int(c3.sum()),
                N=int((N & ~f0).sum()), NA=pa['Np'], N5A_at_5=n5, X=X, Xp=Xp, Z=Z)
for name, n, B in [("the revised text's multiset for (F3)", 105, [5, 15, 20, 20, 20, 21, 30, 40, 42, 45, 55, 60, 63, 70, 70, 70, 70, 70, 70, 84])]:
    r = count(B, n)
    print(name, "on Z_%d" % n, B, ":", {k: r[k] for k in ['split', 'out', 'S', 'case1', 'case2', 'case3', 'N', 'NA', 'N5A_at_5']},
          "; A modulo 5:", sorted((sum(1 for x in r['X'] + r['Xp'] if x % 5 == t) for t in range(5)), reverse=True))
