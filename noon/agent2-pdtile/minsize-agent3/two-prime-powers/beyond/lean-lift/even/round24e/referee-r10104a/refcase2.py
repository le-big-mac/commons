# Referee (second look): the steps of Statement 1R as the author wrote them, asserted on pairs of sub-case (iii)
# (and the two sharpenings of Lemma A1010+ through refcase.analyse, which asserts them already).
import sys, time
import numpy as np
from refpi import Cls, OST, M10
from refcase import analyse, pi_parts
INF = 10**9
def level_of_O(c6):
    lv = set()
    for s, l in c6.levels_of(c6.O).items(): lv |= set(l)
    assert len(lv) == 1
    return lv.pop()
def steps(X, Y, n, st):
    r = analyse(X, Y, n)
    if "(iii)" not in r["case"]: return r
    X, Y = r["X"], r["Y"]; cx = Cls(X, n); cy = Cls(Y, n); jx, jy = cx.j, cy.j
    lo, hi = pi_parts(cx, cy, jy); sx = cx.sig != 0; sy = cy.sig != 0
    # (R1): a signing of X bad at d and not at e with j_X <= v < j_Y has v = j_X (formed from the definition, with or without a partner)
    for v in range(jx + 1, jy):
        for e in cx.es:
            assert not (cx.bad[(v, e)] & ~cx.bad[(0, e)]).any(), "(R1)"
    for s in np.nonzero(cy.Np)[0]: assert int(lo[:, s].sum()) <= 110
    assert int(lo[:, sy].sum()) <= 110 * r["npY"]
    # (R2): at most 80 signings of X are bad at each level above j_X; the pairs (kappa, level)
    for v in range(jx + 1, cx.K + 1): assert int(cx.L[v].sum()) <= 80, "(R2) alpha"
    I = sum(int((cy.L[v] & cy.Ostar).sum()) for v in range(jy, cy.K + 1))
    assert int(hi[:, sy].sum()) <= 80 * I, "(R2) step (a)"
    sp = cy.split
    if sp in ((4, 4, 2), (7, 3), (4, 3, 3)):
        assert I <= {(4, 4, 2): 32, (7, 3): 36, (4, 3, 3): 36}[sp], ("(R2) I", sp, I)
        if sp == (4, 4, 2): assert not (cy.III & sy).any()
        if sp == (4, 3, 3):
            assert int(cy.L[jy].sum()) <= 24 and int((cy.III & sy).sum()) <= 12
            assert sum(1 for v in range(jy + 1, cy.K + 1) if (cy.L[v] & sy).any()) <= 1
        assert r["tot"] <= 7560 + 8 * M10[sp] + 80 * OST[sp] + 110 * r["npY"]
        st[str(sp)] = st.get(str(sp), 0) + 1
    elif sp != (6, 2, 2):
        assert r["tot"] <= 7560 + 8 * M10[sp] + 88 * OST[sp] + 110 * r["npY"] <= 10868
        st["other Y"] = st.get("other Y", 0) + 1
    else:
        c6x = Cls([X[i] for i in cx.classes[0]], n); v6x = level_of_O(c6x)
        c6y = Cls([Y[i] for i in cy.classes[0]], n)
        R8x = cx.III & sx; R8y = cy.III & sy
        if not c6y.O.any():
            assert not R8y.any() and r["tot"] <= 10600 + 110 * r["npY"]; k = "(6,2,2), O(Y_6) empty"
        else:
            v6y = level_of_O(c6y); j6y = c6y.j
            if v6x < j6y:
                for s in np.nonzero(R8y)[0]: assert int(hi[:, s].sum()) <= 32, "(R3) second sub-case"
                k = "(6,2,2), v_6(X) < j_6(Y)"
            else:
                P = lo | hi
                for s in np.nonzero(R8x)[0]: assert int(P[s][~sy].sum()) <= 32, "(R3) third sub-case"
                k = "(6,2,2), v_6(X) >= j_6(Y)"
            assert r["tot"] <= 10856 + 110 * r["npY"]
        assert r["tot"] <= 11240 + 110 * r["npY"]
        st[k] = st.get(k, 0) + 1; st[k + ", largest"] = max(st.get(k + ", largest", 0), r["tot"])
    return r
if __name__ == "__main__":
    from refrand import make, FAMS, TOPY
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); st = {}; cnt = 0; c73 = 0
    for fam in sys.argv[3].split(","):
        for md in ("top", "first"):
            rng = np.random.default_rng(seed); t1 = time.time()
            while time.time() - t1 < secs:
                K, qs = FAMS[fam][int(rng.integers(0, len(FAMS[fam])))]
                if K < 3: continue
                if md == "top":
                    X, Y, n = make(rng, K, qs, forceX=(6,2,2), forceY=[(6,2,2), (4,3,3), (4,4,2), (7,3), (6,2,2), (5,5)][int(rng.integers(0, 6))], later=True)
                else:
                    X, Y, n = make(rng, K, qs, forceX=(7,3), forceY=None, later=True)
                r = steps(X, Y, n, st); cnt += 1
                if "(7, 3) j3>=jY" in r["case"]: c73 += 1
    print(f"seed {seed}: {cnt} pairs, every assertion held; pairs of sub-case (iii) by the 3-split of Y (and the largest |Pi| met for (6,2,2) twice): {st}; pairs with (7,3) first and j_3 >= j_Y (step (b) empty, at most 36 M + 56 o*: asserted): {c73}")
