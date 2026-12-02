# makes uc2.py from uc.py: the same counter with a faster meeting of the two halves (an integer functional to find
# candidate pairs, then the WHOLE integer vectors compared for every candidate: still exact, no pair is lost).
src = open("uc.py").read()
a = src.index("        Uc = np.ascontiguousarray(U)")
b = src.index("        out[d] = np.sort(np.concatenate(res)) if res else np.zeros(0, dtype=np.int64)")
new = '''        w = _RNG.integers(-(1 << 30), 1 << 30, size=K, dtype=np.int64)
        ku = U.astype(np.int64) @ w
        kw = W.astype(np.int64) @ w
        order = np.argsort(kw, kind="stable")
        kws = kw[order]
        lo = np.searchsorted(kws, ku, side="left")
        hi = np.searchsorted(kws, ku, side="right")
        res = []
        for a in np.nonzero(hi > lo)[0]:
            La = order[lo[a]:hi[a]]
            La = La[(W[La] == U[a]).all(axis=1)]
            keep = La[(s2[La] + s1[a]) != 0]
            if keep.size:
                res.append(idx1[a] + (keep.astype(np.int64) << h1))
'''
out = src[:a] + new + src[b:]
out = out.replace("_SIGNS = {}", "_SIGNS = {}\n_RNG = np.random.default_rng(12345)")
out = out.replace("# Referee u22b: an exact counter of my own, from the definition.", "# Referee u22b: an exact counter of my own, from the definition (uc2: uc.py with a faster meeting of the halves).")
open("uc2.py", "w").write(out)
