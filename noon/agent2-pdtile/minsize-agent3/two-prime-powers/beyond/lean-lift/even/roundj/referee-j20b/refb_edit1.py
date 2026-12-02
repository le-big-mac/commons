# one-off edit of my own refb_core.py: adapt the chunk to the number of rows kept
p = "refb_core.py"
s = open(p, encoding="utf-8").read()
old = "        for a in range(0, N, chunk):\n            Ec = E[a:a + chunk].astype(np.float64)\n            Pm = Ec @ Mf\n            bad[a:a + chunk] = ~np.any(Pm != 0.0, axis=1)\n"
new = "        ch = max(256, min(chunk, (1 << 24) // max(1, M.shape[0])))\n        for a in range(0, N, ch):\n            Ec = E[a:a + ch].astype(np.float64)\n            Pm = Ec @ Mf\n            bad[a:a + ch] = ~np.any(Pm != 0.0, axis=1)\n"
assert s.count(old) == 1
open(p, "w", encoding="utf-8").write(s.replace(old, new))
print("edited")
