# Referee's test of Lemmas 5 and 6 (and through them Lemma 4), signing by signing, exact.
import sys, time, random, itertools
import numpy as np
from collections import Counter
from rk import powtable, divisors
def v3(n):
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
SG = {n: np.array(list(itertools.product([1, -1], repeat=n)), dtype=np.int64) for n in (2, 3, 4, 5)}
def vanish_table(T, L):
    """dict d -> boolean array over the 2^n signings: the signed sum vanishes at the primitive d-th roots (d>1)"""
    n = len(T); S = SG[n]; out = {}
    for d in divisors(L):
        if d == 1: continue
        rows = powtable(d)[[b % d for b in T], :]
        out[d] = ~((S @ rows).any(axis=1))
    return out
def check(T, L, st):
    n = len(T); S = SG[n]; vt = vanish_table(T, L)
    const = (np.abs(S.sum(axis=1)) == n)
    anyv = np.zeros(len(S), dtype=bool)
    levels_nonconst = set(); levels3 = set(); perlevel = {}
    for d, van in vt.items():
        if not van.any(): continue
        anyv |= van
        res = [b % d for b in T]
        for idx in np.nonzero(van)[0]:
            sg = S[idx]; sums = Counter()
            for b, e in zip(res, sg): sums[b] += int(e)
            nz = {x: s for x, s in sums.items() if s != 0}
            if n in (2, 4):
                if nz: st["FAIL"].append(("L5(0)", T, L, d, sg.tolist()))
            elif n == 3:
                ok = const[idx] and d % 3 == 0 and len(set(res)) == 3 and set((x - res[0]) % d for x in res) == {0, d//3, 2*d//3}
                if not ok: st["FAIL"].append(("L5(a)", T, L, d, sg.tolist()))
                levels3.add(v3(d))
            else:
                if const[idx]:
                    ok = d % 5 == 0 and len(set(res)) == 5 and set((x - res[0]) % d for x in res) == {j*d//5 for j in range(5)}
                    if not ok: st["FAIL"].append(("L5(b)I", T, L, d, sg.tolist()))
                else:
                    ok = d % 3 == 0 and len(nz) == 3
                    if ok:
                        xs = sorted(nz); u = set(nz.values())
                        ok = len(u) == 1 and abs(next(iter(u))) == 1 and set((x - xs[0]) % d for x in xs) == {0, d//3, 2*d//3}
                    if not ok: st["FAIL"].append(("L5(b)II", T, L, d, sg.tolist()))
                    levels_nonconst.add(v3(d))
                perlevel.setdefault(v3(d), np.zeros(len(S), dtype=bool))
                perlevel[v3(d)] |= van
    st["n%d" % n] += 1
    if anyv.any(): st["n%d_van" % n] += 1
    if n == 3:
        if len(levels3) > 1 or (levels3 and min(levels3) < 1): st["FAIL"].append(("L6(a)", T, L))
        if anyv.sum() > 2: st["FAIL"].append(("L6(a)count", T, L))
    if n == 5:
        nc = int((anyv & ~const).sum()); cc = int((anyv & const).sum())
        st["nonconst_counts"][nc] += 1
        if nc: st["n5_nonconst"] += 1
        if cc: st["n5_const"] += 1
        if nc and cc: st["n5_both"] += 1
        if nc > 6: st["FAIL"].append(("L6(b)count", T, L, nc))
        if len(levels_nonconst) > 1 or (levels_nonconst and min(levels_nonconst) < 1): st["FAIL"].append(("L6(b)level", T, L))
        for i, arr in perlevel.items():
            if i >= 1 and arr.sum() > 6: st["FAIL"].append(("L6(c)", T, L, i, int(arr.sum())))
            if i >= 1: st["max_level_share"] = max(st["max_level_share"], int(arr.sum()))
if __name__ == "__main__":
    seed = int(sys.argv[1]); budget = float(sys.argv[2]); rng = random.Random(seed)
    st = Counter(); st = {"FAIL": [], "nonconst_counts": Counter(), "max_level_share": 0, **{k: 0 for k in ["n2","n3","n4","n5","n2_van","n3_van","n4_van","n5_van","n5_nonconst","n5_const","n5_both"]}}
    t0 = time.time(); kinds = Counter()
    # exhaustive: multisets containing 0
    for L, ns in ((9, (2,3,4,5)), (15, (2,3,4,5)), (27, (2,3,4,5)), (45, (2,3,4)), (21, (2,3,4,5)), (63, (2,3)), (75, (2,3)), (105, (2,3))):
        for n in ns:
            for rest in itertools.combinations_with_replacement(range(L), n-1):
                check([0] + list(rest), L, st); kinds["exhaustive (containing 0) on Z_%d, n=%d" % (L, n)] += 1
    print("exhaustive part done in %.0f s" % (time.time()-t0), flush=True)
    mods = [45, 135, 225, 315, 405, 675, 945, 1215, 105, 525, 63, 189]
    while time.time() - t0 < budget:
        L = rng.choice(mods); k = rng.random()
        ds = [d for d in divisors(L) if d % 3 == 0]
        d = rng.choice(ds); x = rng.randrange(L)
        tri = [(x + j*(d//3) + d*rng.randrange(L//d)) % L for j in range(3)]
        if k < 0.25:
            y = rng.randrange(L); T = tri + [y, (y + d*rng.randrange(L//d)) % L]; kind = "planted: triple and a pair (n=5)"
        elif k < 0.45:
            T = tri + [(rng.choice(tri) + d*rng.randrange(L//d)) % L for _ in range(2)]; kind = "planted: triple with two more at its residues (n=5)"
        elif k < 0.6 and L % 5 == 0:
            d5 = rng.choice([e for e in divisors(L) if e % 5 == 0]); T = [(x + j*(d5//5) + d5*rng.randrange(L//d5)) % L for j in range(5)]; kind = "planted: five in a coset of order 5 (n=5)"
        elif k < 0.7:
            T = [rng.randrange(L) for _ in range(5)]; kind = "uniform (n=5)"
        elif k < 0.8:
            T = tri; kind = "planted: triple (n=3)"
        elif k < 0.9:
            y = rng.randrange(L); T = tri + [rng.choice(tri + [y])]; kind = "planted: triple and one more (n=4)"
        else:
            y = rng.randrange(L); z = rng.randrange(L); T = [y, (y + d*rng.randrange(L//d)) % L, z, (z + d*rng.randrange(L//d)) % L]; kind = "planted: two pairs (n=4)"
        check(T, L, st); kinds[kind] += 1
    print("multisets by kind:")
    for k, v in sorted(kinds.items()): print("  %-60s %d" % (k, v))
    print({k: v for k, v in st.items() if k != "FAIL"})
    print("FAILURES:", len(st["FAIL"])); 
    for f in st["FAIL"][:20]: print("  ", f)
