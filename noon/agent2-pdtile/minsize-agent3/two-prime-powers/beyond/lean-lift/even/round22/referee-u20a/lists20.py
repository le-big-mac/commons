# referee: the case lists of Statement 2 (P) for the largest prime 11 and 13, from the per-size rules of its proof:
# subclasses of the full group G (q subclasses, at least one single element): size 1 or odd 3,5,7,9: sum v; size 6: -6v;
# size 8, 10: 8v or -6v; sizes 2 and 4 excluded; outside subclasses: q = 11: 2,4,6,8: sum 0; 7, 9: +-7; q = 13: 2,4,6: 0; 7: +-7.
# Also the constants of Statement 3 (II), Statement 4, and Tool 1's numbers for the five lists of H20.
from math import comb
def parts(n, k, lo, hi):   # partitions of n into exactly k parts, lo <= part <= hi, non-increasing
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(n, hi), lo - 1, -1):
        if a * k < n: break
        for rest in parts(n - a, k - 1, lo, a): yield (a,) + rest
def parts_any(n, allowed):
    out = set()
    def rec(n, mx, cur):
        if n == 0: out.add(tuple(cur)); return
        for a in allowed:
            if a <= mx and a <= n: rec(n - a, a, cur + [a])
    rec(n, 99, []); return out
for q, outside_ok, gmax in ((11, {2: (0,), 4: (0,), 6: (0,), 8: (0,), 7: (7, -7), 9: (7, -7)}, 10), (13, {2: (0,), 4: (0,), 6: (0,), 7: (7, -7)}, 8)):
    sums = set(); structs = []
    for G in range(q, 21):
        R = 20 - G
        for sizes in parts(G, q, 1, gmax):
            if 1 not in sizes: continue
            if any(s in (2, 4) for s in sizes): continue
            for outp in parts_any(R, sorted(outside_ok, reverse=True)):
                evens = [s for s in sizes if s % 2 == 0]
                # sums with v = 1
                opts = {0}
                for s in sizes:
                    ch = (1,) if s % 2 == 1 else ((-6,) if s == 6 else (8, -6))
                    opts = {o + c for o in opts for c in ch}
                for u in outp: opts = {o + c for o in opts for c in outside_ok[u]}
                structs.append((sizes, outp, len(evens), sorted(opts)))
                sums |= opts
    print("q =", q, ":", len(structs), "structures; sums (v = 1):", sorted(sums), "; numbers of even sizes met:", sorted({s[2] for s in structs}))
    for s in structs: print("    G =", s[0], "outside", s[1], "even sizes", s[2], "sums", s[3])
print("constants: 92 + 26 + 2 =", 92 + 26 + 2, "; 1906 + 120 =", 1906 + 120, "; 2050 + 26 - 2 =", 2050 + 26 - 2, "; 2074 + 2 =", 2074 + 2,
      "; 1904 + 120 =", 1904 + 120, "; 1842 + 120 =", 1842 + 120)
for L in [(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), (10,4,2,2,2), (12,2,2,2,2)]:
    t = sum(1 if False else __import__("functools").reduce(lambda a, b: a * b, [comb(r, (r + s) // 2) for r in L]) for s in range(-min(L), min(L) + 1, 2) if s != 0)
    print("Tool 1, one full group", L, ": five equal sums not 0:", t, "; + 128 =", t + 128)
