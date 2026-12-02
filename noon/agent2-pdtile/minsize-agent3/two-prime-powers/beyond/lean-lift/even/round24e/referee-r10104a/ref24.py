# Referee: a multiset of twenty-four elements with first split (10,10,4), all 16777216 signings, every divisor, from the definition:
# bad at d  iff  R_X(eta) + R_Y(kappa) + R_Z(zeta) = 0, R the integer vectors of f(x) * prod_{p | d}(1 - x^(d/p)) mod x^d - 1;
# equal rows are found by np.unique over whole rows (exact).
import sys, time
import numpy as np
from refpi import factor, divisors, signs, v3
from refcase import analyse, minus_count

def count24(B, n, name=""):
    t0 = time.time()
    K = v3(n); es = divisors(n // 3**K)
    j0 = next(t for t in range(1, K + 1) if len(set(b % 3**t for b in B)) > 1)
    cl = {}
    for b in B: cl.setdefault(b % 3**j0, []).append(b)
    parts = sorted(cl.values(), key=lambda l: -len(l))
    assert [len(p) for p in parts] == [10, 10, 4], [len(p) for p in parts]
    X, Y, Z = parts
    EX = signs(10); EZ = signs(4)
    sX = EX.sum(1).astype(np.int64); sZ = EZ.sum(1).astype(np.int64)
    shape = (16, 1024, 1024)
    ALL = np.zeros(shape, dtype=bool); N = ALL.copy(); III = ALL.copy(); II = ALL.copy(); F0 = None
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
                    ent = []
                    for i, b in enumerate(C):
                        for s, sg in shifts:
                            ent.append((pos.setdefault((b + s) % d, len(pos)), i, sg))
                    return ent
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
                _, inv = np.unique(view, return_inverse=True)
                inv = inv.ravel()
                idX = inv[:1024]; idT = inv[1024:].reshape(16, 1024)
                bad = idX[None, :, None] == idT[:, None, :]
            ALL |= bad
            if v == 0: N |= bad
            if v == j0: II |= bad
            if v > j0: III |= bad
    out = {}
    out["bad"] = int(ALL.sum()); out["F0"] = int(F0.sum())
    Np = N & ~F0; out["N'"] = int(Np.sum())
    out["III outside F0"] = int((III & ~F0).sum())
    IIIo = III & ~F0 & ~Np; out["III°"] = int(IIIo.sum())
    # every signing of III° has a part of sum 0 on Z
    assert not IIIo[sZ != 0].any()
    out["II outside F0, N'"] = int((II & ~F0 & ~Np).sum())
    r = analyse(X, Y, n)
    out["Pi"] = r["tot"]; out["case"] = r["case"]; out["minus"] = minus_count(X, Y, n)[0]; assert out["III°"] <= 6 * out["minus"]
    assert out["III°"] <= 6 * r["tot"]
    print(f"{name}: Z_{n} (j_0 = {j0}): bad {out['bad']}; F_0 {out['F0']}; outside F_0 {out['bad'] - out['F0']}; N' {out['N\'']}; III outside F_0 {out['III outside F0']}; III° {out['III°']}; |Pi(X, Y)| = {out['Pi']}, 6 times it {6 * out["Pi"]}; |Pi^-| = {out["minus"]}, 6 times it {6 * out["minus"]}; case {out['case']}; list of B at 5: {sorted([sum(1 for b in B if b % 5 == r) for r in range(5)], reverse=True) if n % 5 == 0 else None} [{time.time() - t0:.0f} s]", flush=True)
    return out

if __name__ == "__main__":
    from refbuilt_tools import crt
    which = sys.argv[1:]
    if "c1" in which:
        count24([0,0,1,1,23,23,23,23,298,298,495,495,735,735,892,892,975,975,990,990,1000,1000,1054,1054], 1215, "c1 (author's)")
    if "c5" in which:
        count24([0,0,1,1,10,10,23,23,23,23,735,735,748,748,1215,1215,2190,2190,2242,2242,2430,2430,2944,2944], 3645, "c5 (author's)")
    if "c7" in which:
        count24([0,0,1,1,3,10,10,23,23,23,23,735,748,748,1215,2190,2193,2242,2242,2430,2430,2673,2944,2944], 3645, "c7 (author's)")
    X243 = [0,0,81,81,162,162,1,1,2,2]; Y243 = [0,0,9,9,18,18,3,3,6,6]; Y5 = [0,0,1,1,2,2,3,3,4,4]; Z0 = [0]*10
    def xres(single, swap):
        r = [0]*6; r[single] = 1
        return r + [0, 1] + ([1, 0] if swap else [0, 1])
    plan = [(7, 5, False), (11, 0, True), (13, 4, False), (17, 1, True)]
    for w in which:
        if w[0] != "r": continue
        k = int(w[1:]); pl = plan[:k]
        mods = [243, 5] + [p for p, _, _ in pl]; n = 1
        for m in mods: n *= m
        X = [crt([c[i] for c in [X243, Z0] + [xres(s, sw) for _, s, sw in pl]], mods) for i in range(10)]
        Y = [crt([c[i] for c in [Y243, Y5] + [Z0 for _ in pl]], mods) for i in range(10)]
        N3 = 3 * n
        B = [(3 * x) % N3 for x in X] + [(3 * y + 1) % N3 for y in Y] + [2, 2, 2, 2]
        print("   lift of r%d: B =" % k, sorted(B))
        count24(B, N3, f"lift of r{k} (referee's)")
