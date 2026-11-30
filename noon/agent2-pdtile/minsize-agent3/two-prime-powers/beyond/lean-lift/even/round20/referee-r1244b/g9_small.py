# Second look at the (12,4,4) text: (1) the seven classes of twelve of Remark C146, (2) the multiset of sixteen of
# Remark A16'' on Z_135.  From the definition, every divisor, the exact zero test of f8_t.bad_at.
import numpy as np
from f8_t import bad_at, divisors, v_p, signs, split3
def pieces(el, n, h1, j0):
    m = len(el); S1 = signs(h1); S2 = signs(m - h1)
    tot = S1.sum(1)[:, None] + S2.sum(1)[None, :]
    F0 = tot == 0
    N = F0.copy(); II = np.zeros_like(F0); III = np.zeros_like(F0); LOW = np.zeros_like(F0)
    for d in divisors(n):
        if d == 1: continue
        b = bad_at(el, d, h1); v = v_p(d, 3)
        if v == 0: N |= b
        elif j0 is None or v < j0: LOW |= b
        elif v == j0: II |= b
        else: III |= b
    return F0, N, II, III, LOW, S1, S2
CL = [("T12's", 45, [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]),
      ("the first referee's, (3,3,2,2,2) at 5", 45, [2, 5, 5, 13, 18, 22, 26, 26, 27, 29, 29, 38]),
      ("S4", 225, [65, 95, 110, 121, 155, 161, 166, 171, 176, 200, 206, 216]),
      ("S5", 225, [45, 65, 110, 116, 121, 131, 155, 161, 171, 176, 200, 220]),
      ("S1", 315, [5, 49, 63, 65, 155, 161, 189, 200, 230, 238, 287, 290]),
      ("S2", 315, [5, 49, 65, 90, 98, 155, 189, 200, 265, 266, 287, 290]),
      ("S3", 315, [40, 65, 77, 90, 98, 155, 180, 200, 224, 265, 266, 290])]
for name, n, X in CL:
    j, cls = split3(X, n)
    el = [x for c in cls for x in c]
    F0, N, II, III, LOW, S1, S2 = pieces(el, n, 6, j)
    bad = N | II | III | LOW
    ostar = (II | III) & ~F0
    c8 = cls[0]
    def lev5(M):
        out = []
        a = v_p(n, 5)
        for i in range(1, a + 1):
            groups = {}
            for b in M: groups.setdefault(b % 5 ** (i - 1), []).append(b % 5 ** i)
            st = []
            for g in groups.values():
                cl = {}
                for r in g: cl[r] = cl.get(r, 0) + 1
                st.append(tuple(sorted(cl.values(), reverse=True)))
            out.append((i, sorted(st, reverse=True)))
        return out
    print(name, "Z_%d" % n, X, ": 3-split", tuple(len(c) for c in cls), "; bad", int(bad.sum()), "; II outside F_0", int((II & ~F0).sum()),
          "; III outside F_0", int((III & ~F0).sum()), "; both", int((II & III & ~F0).sum()), "; |O*|", int(ostar.sum()), "; |N'|", int((N & ~F0).sum()),
          "; classes modulo 5:", tuple(sorted({r: sum(1 for x in X if x % 5 == r) for r in set(x % 5 for x in X)}.values(), reverse=True)),
          "; groups of 5 by level of C_8 u P:", lev5(cls[0] + cls[1]), "; of C_8 u P':", lev5(cls[0] + cls[2]), flush=True)
n = 135; B = [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133]
j0, cls = split3(B, n); el = [x for c in cls for x in c]
F0, N, II, III, LOW, S1, S2 = pieces(el, n, 8, j0)
sC = S1.sum(1)[:, None] + S2[:, :4].sum(1)[None, :]; sP = 0 * sC + S2[:, 4:6].sum(1)[None, :]; sQ = 0 * sC + S2[:, 6:8].sum(1)[None, :]
EQ = (sC == sP) & (sP == sQ)
bad = N | II | III | LOW; NP = N & ~F0
E = EQ & ~F0; S = II & ~F0 & ~EQ; IIIo = III & ~F0 & ~NP
print("sixteen on Z_135", B, ": 3-split", tuple(len(c) for c in cls), "at level", j0, "; bad", int(bad.sum()), "= 12870 +", int((bad & ~F0).sum()),
      "; E (three equal sums, not 0)", int(E.sum()), "; S'", int(S.sum()), "; S' outside N'", int((S & ~NP).sum()), "; III outside F_0", int((III & ~F0).sum()),
      "; III outside F_0 and N'", int(IIIo.sum()), "; N'", int(NP.sum()), "; E inside II:", not (E & ~II).any(),
      "; union of E, S' outside N', III outside F_0 and N', N':", int((E | (S & ~NP) | IIIo | NP).sum()), "; R0:", int((LOW & ~N).sum()))
