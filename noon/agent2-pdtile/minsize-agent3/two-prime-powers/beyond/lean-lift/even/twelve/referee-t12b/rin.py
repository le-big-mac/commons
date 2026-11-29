# Referee: the single steps inside the rows (the author's programs do not assert them):
# the consequences that the proof of Theorem A draws for a signing of II (equal slices -> (G) -> items of Lemma 8)
# and of III (every class restricted is bad), checked signing by signing from the definition.
import sys, time, random
import numpy as np
from rt import eng, signs, vp, split3, gen_multiset, propose, TABLE


def steps(B, n, st):
    E = eng(n)
    mk = E.masks(B)
    S, sums = signs(12)
    j0, sp = split3(B, n)
    st["multisets"] = st.get("multisets", 0) + 1
    if j0 is None:
        return 0
    q = 3 ** j0
    cl = {}
    for k, b in enumerate(B):
        cl.setdefault(b % q, []).append(k)
    classes = sorted(cl.values(), key=len, reverse=True)
    z = np.zeros(len(sums), dtype=bool)
    II = z.copy(); III = z.copy()
    for d, m in mk.items():
        a = vp(d, 3)
        if a == j0: II |= m
        elif a > j0: III |= m
    nz = sums != 0
    sig = [S[:, c].sum(axis=1).astype(np.int64) for c in classes]
    sizes = [len(c) for c in classes]
    bad = []
    if III.any():
        st["with III nonempty"] = st.get("with III nonempty", 0) + 1
        for s, r in zip(sig, sizes):
            a = np.abs(s[III])
            if r == 1: bad.append("III with a single element")
            elif r in (2, 4) and (a != 0).any(): bad.append("III: class of %d with sum not 0" % r)
            elif r == 3 and (a != 3).any(): bad.append("III: class of 3 without equal signs")
            elif r == 5 and (~((a == 3) | (a == 5))).any(): bad.append("III: class of 5 with sum not 3, 5")
    if II.any():
        st["with II nonempty"] = st.get("with II nonempty", 0) + 1
        if len(classes) == 2:
            for s, r in zip(sig, sizes):
                a = np.abs(s[II])
                if r in (1, 3): bad.append("II, two classes: a class of %d" % r)
                elif r in (2, 4, 6, 8) and (a != 0).any(): bad.append("II, two classes: class of %d with sum not 0" % r)
                elif r == 5 and (a != 5).any(): bad.append("II, two classes: class of 5 without equal signs")
        else:
            for i in range(3):
                for j in range(i + 1, 3):
                    r, r2 = sizes[i], sizes[j]
                    s, s2 = sig[i][II], sig[j][II]
                    t = r + r2
                    if t == 3: bad.append("II: classes of 2 and 1")
                    elif t in (2, 4, 6, 8) and (s != s2).any(): bad.append("II: classes %d, %d with different sums" % (r, r2))
                    elif t == 5 and ((np.abs(s) != r) | (np.abs(s2) != r2) | (s * s2 > 0)).any(): bad.append("II: classes %d, %d not five equal signs after negation" % (r, r2))
    if bad:
        st.setdefault("FAIL", []).append((sp, n, sorted(B), bad))
        print("FAILURE", sp, n, sorted(B), bad, flush=True)
    key = ("split", sp)
    st[key] = st.get(key, 0) + 1
    return 2 * int(((II | III) & nz).sum())


def main():
    seed = int(sys.argv[1]); budget = float(sys.argv[2])
    rng = random.Random(seed)
    st = {}
    mods = [45, 135, 225, 315, 405, 675, 945, 1575, 63, 105, 525, 75, 15, 495, 1155]
    splits = [sp for sp in TABLE if sp != (12,)]
    t0 = time.time()
    while time.time() - t0 < budget:
        n = rng.choice(mods)
        sp = rng.choice(splits)
        B = gen_multiset(n, 12, rng, top3=sp)
        cur = steps(B, n, st)
        stale = 0
        while stale < 25 and time.time() - t0 < budget:
            B2 = propose(B, n, rng)
            v = steps(B2, n, st)
            if v >= cur:
                stale = 0 if v > cur else stale + 1
                cur = v; B = B2
            else:
                stale += 1
    print("== steps inside the rows, seed %d, %.0f s" % (seed, time.time() - t0))
    for k in sorted((k for k in st if isinstance(k, str) and k != "FAIL")):
        print(" ", k, st[k])
    for sp in TABLE:
        if ("split", sp) in st:
            print("  split", sp, st[("split", sp)])
    print("FAILURES:", len(st.get("FAIL", [])), st.get("FAIL", [])[:10])


if __name__ == "__main__":
    main()
