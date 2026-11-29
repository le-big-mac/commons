# Referee, second look: the new (8.11) with 92 and the row (10,1,1) with 92 and 100, from the definition (engine rt.py).
#  r11c: eleven elements: |N| <= 92; under ((5,1^6); 0) at the live level l of 7 at most 20 signings are bad at some 7^l 5^k
#        (the step of the new proof); hill-climbing on |N|.
#  row:  twelve elements of split (10,1,1) built from eleven-element multisets with large N (ten of them at 0 modulo 3,
#        the eleventh at 1 and its copy at 2 modulo 3), then hill-climbing on Bad \ F0 inside the split; asserted 92 and 100.
import sys, time, random
import numpy as np
import rt
from rt import eng, signs, vp, live_levels, split3, propose, gen_multiset
from rs import built_eleven, crt

rt.TABLE[(10, 1, 1)] = (92, 0, 100)


def check11(A, e, st):
    E = eng(e)
    mk = E.masks(A)
    z = np.zeros(2 ** 10, dtype=bool)
    N = z.copy(); at7 = z.copy()
    l7 = live_levels(A, 7, e)
    heavy = False
    if l7:
        l = l7[0]
        if len({a % 7 ** (l - 1) for a in A}) == 1:
            cl = {}
            for a in A:
                cl[a % 7 ** l] = cl.get(a % 7 ** l, 0) + 1
            heavy = sorted(cl.values()) == [1, 1, 1, 1, 1, 1, 5]
    for d, m in mk.items():
        if d % 3:
            N |= m
            if l7 and vp(d, 7) == l7[0]:
                r = d // 7 ** l7[0]
                while r % 5 == 0:
                    r //= 5
                if r == 1:
                    at7 |= m
    cN = 2 * int(N.sum()); c7 = 2 * int(at7.sum())
    st["multisets"] = st.get("multisets", 0) + 1
    st["by modulus"][e] = st["by modulus"].get(e, 0) + 1
    if cN > 92:
        st["FAIL"].append(("N above 92", e, sorted(A), cN)); print("FAILURE N above 92", e, sorted(A), cN, flush=True)
    if heavy:
        st["with ((5,1^6);0) at 7"] = st.get("with ((5,1^6);0) at 7", 0) + 1
        st["largest at 7^l 5^k under the structure"] = max(st.get("largest at 7^l 5^k under the structure", 0), c7)
        if c7 > 20:
            st["FAIL"].append(("more than 20 at 7^l 5^k", e, sorted(A), c7)); print("FAILURE at 7", e, sorted(A), c7, flush=True)
    if cN == 92:
        st["with N = 92"] = st.get("with N = 92", 0) + 1
    st["largest N"] = max(st.get("largest N", 0), cN)
    return cN


def lift(A, e, rng, u=None):
    n = 3 * e
    idx = list(range(11))
    rng.shuffle(idx)
    if u is not None:
        idx.remove(u); idx = [u] + idx
    B = [crt(n, [(e, A[k] % e), (3, 0)]) for k in idx[1:]]
    B.append(crt(n, [(e, A[idx[0]] % e), (3, 1)]))
    B.append(crt(n, [(e, A[idx[0]] % e), (3, 2)]))
    return B, n


def main():
    mode = sys.argv[1]; seed = int(sys.argv[2]); budget = float(sys.argv[3])
    rng = random.Random(seed)
    t0 = time.time()
    if mode == "r11c":
        st = {"by modulus": {}, "FAIL": []}
        mods = [35, 77, 175, 245, 385, 385, 1925, 2695, 105, 1155]
        while time.time() - t0 < budget:
            e = rng.choice(mods)
            A = built_eleven(e, rng) if rng.random() < 0.6 else gen_multiset(e, 11, rng)
            cur = check11(A, e, st)
            stale = 0
            while stale < 40 and time.time() - t0 < budget:
                A2 = propose(A, e, rng)
                v = check11(A2, e, st)
                if v >= cur:
                    stale = 0 if v > cur else stale + 1
                    cur = v; A = A2
                else:
                    stale += 1
        print("== r11c, seed %d, %.0f s: built ((7,1,1,1,1) at 5, (5,1^6) at 7, eleven classes at 11) and tree-shaped random starts, hill-climbing on |N|" % (seed, time.time() - t0))
        for k in st:
            if k != "FAIL":
                print("  ", k, st[k] if k != "by modulus" else dict(sorted(st[k].items())))
        print("FAILURES:", len(st["FAIL"]), st["FAIL"][:10])
    else:
        rec = rt.Rec()
        A0 = [92, 149, 165, 168, 175, 266, 280, 320, 350, 360, 370]
        for u in range(11):
            B, n = lift(A0, 385, rng, u=u)
            print("the multiset on Z_385 with |N| = 92, element", A0[u], "as the single one:", n, sorted(B), rt.analyse(B, n))
            rec.see(B, n)
        mods = [385, 385, 175, 245, 55, 77, 35]
        st = {"by modulus": {}, "FAIL": []}
        while time.time() - t0 < budget:
            e = rng.choice(mods)
            A = built_eleven(e, rng)
            cur = check11(A, e, st)
            for _ in range(30):
                A2 = propose(A, e, rng)
                v = check11(A2, e, st)
                if v >= cur:
                    cur = v; A = A2
            B, n = lift(A, e, rng)
            r = rec.see(B, n)
            curb = r[4]
            stale = 0
            while stale < 60 and time.time() - t0 < budget:
                B2 = propose(B, n, rng)
                if split3(B2, n)[1] != (10, 1, 1):
                    continue
                r = rec.see(B2, n)
                if r[4] >= curb:
                    stale = 0 if r[4] > curb else stale + 1
                    curb = r[4]; B = B2
                else:
                    stale += 1
        rec.report("row (10,1,1) with 92 and 100 asserted, seed %d, %.0f s: lifted eleven-element multisets with large N, then hill-climbing on Bad\\F0 inside the split" % (seed, time.time() - t0))
        print("eleven-element multisets counted on the way:", st["multisets"], "largest N:", st["largest N"], "FAILURES:", len(st["FAIL"]))


if __name__ == "__main__":
    main()
