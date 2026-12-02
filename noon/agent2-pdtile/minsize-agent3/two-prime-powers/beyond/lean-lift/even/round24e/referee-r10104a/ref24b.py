# Referee (second look): a multiset of the row over all 16777216 signings, every divisor, from the definition, with the pieces
# E, S' (S_X, S_Y, S_ZD), III°, N', the overlaps, the lists of class sizes, and the weights of the two unions of fourteen.
import sys, time
import numpy as np
from math import comb
from refpi import factor, divisors, signs, v3, bad_at
from refcase import analyse, minus_count

def count24b(B, n, name=""):
    t0 = time.time()
    K = v3(n); es = divisors(n // 3**K)
    j0 = next(t for t in range(1, K + 1) if len(set(b % 3**t for b in B)) > 1)
    cl = {}
    for b in B: cl.setdefault(b % 3**j0, []).append(b)
    parts = sorted(cl.values(), key=lambda l: -len(l))
    assert [len(p) for p in parts] == [10, 10, 4]
    X, Y, Z = parts
    EX = signs(10); EZ = signs(4)
    sX = EX.sum(1).astype(np.int64); sZ = EZ.sum(1).astype(np.int64)
    shape = (16, 1024, 1024)
    ALL = np.zeros(shape, dtype=bool); N = ALL.copy(); III = ALL.copy(); II = ALL.copy(); F0 = None; low = ALL.copy()
    for v in range(K + 1):
        for e in es:
            d = 3**v * e
            if d == 1:
                bad = (sZ[:, None, None] + sX[None, :, None] + sX[None, None, :]) == 0
                F0 = bad.copy()
            else:
                shifts = [(0, 1)]
                for p in factor(d):
                    shifts = shifts + [((s + d // p) % d, -sg) for s, sg in shifts]
                pos = {}
                def mat(C):
                    return [(pos.setdefault((b + s) % d, len(pos)), i, sg) for i, b in enumerate(C) for s, sg in shifts]
                eX, eY, eZ = mat(X), mat(Y), mat(Z); U = len(pos)
                def dense(ent, k):
                    A = np.zeros((U, k), dtype=np.float32)
                    for j, i, sg in ent: A[j, i] += sg
                    return A
                RX = (EX @ dense(eX, 10).T).astype(np.int8); RY = (EX @ dense(eY, 10).T).astype(np.int8)
                RZ = (EZ @ dense(eZ, 4).T).astype(np.int8)
                T = (-(RY[None, :, :] + RZ[:, None, :])).reshape(16 * 1024, U)
                rows = np.ascontiguousarray(np.concatenate([RX, T], axis=0))
                view = rows.view(np.dtype((np.void, U)))[:, 0]
                _, inv = np.unique(view, return_inverse=True); inv = inv.ravel()
                bad = inv[:1024][None, :, None] == inv[1024:].reshape(16, 1024)[:, None, :]
            ALL |= bad
            if v == 0: N |= bad
            elif v < j0: low |= bad
            elif v == j0: II |= bad
            else: III |= bad
    out = F0.copy(); out = ~out
    Np = N & out
    assert not (low & ~N).any()                       # Lemma T below j_0: bad at e
    a = sZ[:, None, None]; b = sX[None, :, None]; c = sX[None, None, :]
    Eset = (a == b) & (b == c) & (a != 0)
    assert not (Eset & ~II).any()
    Sp = II & out & ~Eset
    S_X = Sp & (a == c) & (b != a); S_Y = Sp & (a == b) & (c != a); S_ZD = Sp & (a != b) & (a != c)
    assert int(S_X.sum()) + int(S_Y.sum()) + int(S_ZD.sum()) == int(Sp.sum())
    IIIo = III & out & ~Np
    cover = Eset | Sp | IIIo | Np
    assert not ((ALL & out) & ~cover).any() and not (cover & ~ALL).any()
    nE, nS, nI, nN = int(Eset.sum()), int(Sp.sum()), int(IIIo.sum()), int(Np.sum())
    tot = int(ALL.sum()); nF = int(F0.sum())
    disjoint = (nE + nS + nI + nN == tot - nF)
    r = analyse(X, Y, n); pm = minus_count(X, Y, n)[0]
    assert nI <= 6 * pm <= 6 * r["tot"]
    # weights of the two unions of fourteen, N' of each from the definition
    wt = []; n14 = []
    E14 = signs(14); s14 = E14.sum(1).astype(np.int64)
    for C in (X, Y):
        A = C + Z; Nb = np.zeros(1 << 14, dtype=bool)
        for e in es: Nb |= bad_at(A, e)
        Nb &= (s14 != 0)
        tau = -(E14[:, 10:].sum(1)).astype(np.int64)
        w = np.array([comb(10, (10 + int(t)) // 2) for t in tau])
        wt.append(int(w[Nb].sum())); n14.append(int(Nb.sum()))
    assert int(S_X.sum()) <= wt[0] and int(S_Y.sum()) <= wt[1]
    lists = {p: sorted([sum(1 for x in B if x % p == r) for r in range(p) if any(x % p == r for x in B)], reverse=True) for p in (5, 7, 11) if n % p == 0}
    if n % 25 == 0:
        g = {}
        for x in B: g.setdefault(x % 5, []).append(x % 25)
        lists["25, by class modulo 5"] = sorted([sorted([l.count(q) for q in set(l)], reverse=True) for l in g.values()], key=lambda l: -sum(l))
    def l5(C): return sorted([sum(1 for x in C if x % 5 == r) for r in range(5) if any(x % 5 == r for x in C)], reverse=True)
    print(f"{name}: Z_{n} (j_0 = {j0}): bad {tot} = F_0 {nF} + outside {tot - nF}; E {nE}, S' {nS} (S_X {int(S_X.sum())}, S_Y {int(S_Y.sum())}, S_ZD {int(S_ZD.sum())}; S' in N': {int((Sp & Np).sum())}), III° {nI} (III outside F_0 {int((III & out).sum())}), N' {nN}; E + S' + III° + N' = outside F_0: {disjoint}; |Pi| = {r['tot']}, |Pi^-| = {pm}, case {r['case']}; Wt of the two unions {wt}, |N'| of them {n14}; lists {lists}; modulo 5: X {l5(X)}, Y {l5(Y)}, Z {l5(Z)}, X u Z {l5(X + Z)}, Y u Z {l5(Y + Z)} [{time.time() - t0:.0f} s]", flush=True)

if __name__ == "__main__":
    M = {"n1": (8505, [1464, 1540, 2935, 3160, 3456, 4870, 5105, 6318, 6831, 7535, 8022, 8425]),
         "n2": (42525, [13610, 16040, 16527, 18550, 21880, 23328, 26979, 28450, 37180, 37476, 40851, 42445]),
         "n3": (467775, [101090, 103600, 112029, 122526, 141185, 186627, 193428, 207280, 382645, 404605, 411175, 466101]),
         "c3": (8505, [54, 731, 1468, 1540, 3322, 3404, 3429, 4620, 4636, 4861, 6318, 6567])}
    for w in sys.argv[1:]:
        n, pairs = M[w]
        count24b([x for x in pairs for _ in (0, 1)], n, w)
