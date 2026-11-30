# Second look at the (8,8,4) text, Remark O2: two multisets of other rows on Z_14175, counted from the definition
# (all 1048576 signings, every divisor; the exact zero test of f8_t.bad_at: integer coordinates in Z[zeta_d], two halves,
# keys compared exactly).  Pieces: E (three equal class sums, not 0), S' (II outside F_0, sums not all equal),
# III outside F_0, N' (bad at a divisor prime to 3, sum not 0).
import sys, time
import numpy as np
from math import comb
from f8_t import bad_at, divisors, v_p, signs, split3
S10 = signs(10)
def class_sum(lo, hi):
    a = S10[:, lo:min(hi, 10)].sum(1) if lo < 10 else np.zeros(1024, dtype=np.int64)
    b = S10[:, max(lo, 10) - 10:hi - 10].sum(1) if hi > 10 else np.zeros(1024, dtype=np.int64)
    return a[:, None] + b[None, :]
for name, n, B, claim in [
    ("(10,6,4)", 14175, [656, 656, 777, 777, 1061, 1061, 7321, 7321, 7503, 7503, 7779, 7779, 8100, 8100, 9076, 9076, 9327, 9327, 9616, 9616], (218728, 33972, 26640, 484, 4944, 1904)),
    ("(8,6,6)", 14175, [1435, 1435, 1940, 1940, 5004, 5004, 5125, 5125, 7070, 7070, 8150, 8150, 8151, 8151, 9678, 9678, 10705, 10705, 11877, 11877], (218824, 34068, 27232, 452, 4544, 1840))]:
    t0 = time.time()
    j0, cls = split3(B, n)
    sizes = [len(c) for c in cls]
    el = [x for c in cls for x in c]
    pos = [0]
    for s in sizes: pos.append(pos[-1] + s)
    SIG = [class_sum(pos[k], pos[k + 1]) for k in range(len(sizes))]
    TOT = sum(SIG)
    F0 = TOT == 0
    EQ = np.ones_like(F0)
    for k in range(1, len(SIG)): EQ &= SIG[k] == SIG[0]
    N = F0.copy(); II = np.zeros_like(F0); III = np.zeros_like(F0); LOW = np.zeros_like(F0)
    first = {}
    seen = F0.copy(); first[1] = int(F0.sum())
    for d in divisors(n):
        if d == 1: continue
        b = bad_at(el, d, 10)
        v = v_p(d, 3)
        if v == 0: N |= b
        elif v < j0: LOW |= b
        elif v == j0: II |= b
        else: III |= b
        new = b & ~seen
        if new.any(): first[d] = int(new.sum())
        seen |= b
    bad = N | II | III | LOW
    E = EQ & ~F0
    Eform = sum(np.prod([comb(s, (s + q) // 2) for s in sizes]) for q in range(-min(sizes), min(sizes) + 1) if q != 0 and all((s + q) % 2 == 0 for s in sizes))
    S = II & ~F0 & ~EQ
    IIIo = III & ~F0
    NP = N & ~F0
    out = bad & ~F0
    res = (int(bad.sum()), int(out.sum()), int(E.sum()), int(S.sum()), int(IIIo.sum()), int(NP.sum()))
    print(name, "Z_%d" % n, "first split", tuple(sizes), "at level", j0, ": bad, outside F_0, E, S', III outside F_0, N' =", res,
          "; the text has", claim, "; equal:", res == claim)
    print("   E by the formula:", int(Eform), "; E inside II:", not (E & ~II).any(), "; R0 (bad at a lower level of 3 only):", int((LOW & ~N).sum()),
          "; out = union of the four:", not (out & ~(E | S | IIIo | NP)).any(),
          "; intersections S'&N', S'&III, III&N', E&N', E&III:", int((S & NP).sum()), int((S & IIIo).sum()), int((IIIo & NP).sum()), int((E & NP).sum()), int((E & IIIo).sum()),
          "; sum of the four pieces:", res[2] + res[3] + res[4] + res[5])
    print("   by least divisor:", first, "; below 219190 by", 219190 - res[0], "; classes modulo 5, 25, 7:",
          [tuple(sorted({r: sum(1 for x in B if x % m == r) for r in set(x % m for x in B)}.values(), reverse=True)) for m in (5, 25, 7)],
          "; seconds", int(time.time() - t0), flush=True)
