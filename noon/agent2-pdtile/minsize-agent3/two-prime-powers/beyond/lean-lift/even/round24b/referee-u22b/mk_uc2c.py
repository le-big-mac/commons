# uc2: the matrix products in float64 (all entries are small integers, so every product and sum is exact: the largest
# key is below 704 * 2^11 * 2^30 < 2^53); candidates are still compared as whole vectors.
src = open("uc2.py").read()
old1 = "        U = S1 @ M[:h1]\n        W = -(S2 @ M[h1:])\n"
new1 = "        Mf = M.astype(np.float64)\n        U = S1f @ Mf[:h1]\n        W = -(S2f @ Mf[h1:])\n"
assert old1 in src
src = src.replace(old1, new1)
old2 = "    s1 = S1.sum(axis=1).astype(np.int64)\n"
new2 = "    S1f = S1.astype(np.float64); S2f = S2.astype(np.float64)\n    s1 = S1.sum(axis=1).astype(np.int64)\n"
assert old2 in src
src = src.replace(old2, new2)
old3 = "        w = _RNG.integers(-(1 << 30), 1 << 30, size=K, dtype=np.int64)\n        ku = U.astype(np.int64) @ w\n        kw = W.astype(np.int64) @ w\n"
new3 = "        w = _RNG.integers(-(1 << 30), 1 << 30, size=K, dtype=np.int64).astype(np.float64)\n        ku = U @ w\n        kw = W @ w\n"
assert old3 in src
src = src.replace(old3, new3)
open("uc2.py", "w").write(src)
