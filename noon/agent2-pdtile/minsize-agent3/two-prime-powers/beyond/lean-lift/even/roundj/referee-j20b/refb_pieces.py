# Referee b: the four pieces and the conditions of R16a's two remarks on the two multisets with 219190, by my own masks.
import json, re, math
import numpy as np
import refb_core as rc
EV = "/home/agent3/lean/lift-check/even/"
box = json.load(open("refb_box.json"))["B"]
f = " ".join(open(EV + "round20/r16a/result.final.md", encoding="utf-8").read().split())
br = [int(x) for x in re.findall(r"The brief's multiset \[(36, 36, 59(?:, \d+){17})\] on Z_2835", f)[0].split(", ")]
n = 2835
for name, B in (("the box's", box), ("the round's brief's (cut from R16a)", br)):
    out, masks, anybad, sum0 = rc.summary(B, n, floatcheck=False)
    m = len(B); N = 1 << m
    (split, j0) = out["first_split"]
    idx = np.arange(N, dtype=np.int64)
    cls = {}
    for t, b in enumerate(B):
        cls.setdefault(b % 3 ** j0, []).append(t)
    parts = sorted(cls.values(), key=len, reverse=True)
    sums = []
    for c in parts:
        s = np.zeros(N, dtype=np.int64)
        for t in c:
            s += 1 - 2 * ((idx >> t) & 1)
        sums.append(s)
    def v3(d):
        k = 0
        while d % 3 == 0:
            d //= 3; k += 1
        return k
    II = np.zeros(N, bool); III = np.zeros(N, bool); Nn = np.zeros(N, bool); low = np.zeros(N, bool)
    for d, mk in masks.items():
        k = v3(d)
        if k == 0: Nn |= mk
        elif k == j0: II |= mk
        elif k > j0: III |= mk
        else: low |= mk
    out0 = ~sum0
    eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
    T = II & out0 & eq
    Sp = II & out0 & ~eq
    Np = Nn & out0
    S = Sp & ~Np
    W = III & out0 & ~Np
    print("==", name, B)
    print("   first split %s at level %s; bad %d; outside sum 0 %d" % (split, j0, out["bad"], out["outside"]))
    print("   E (= T: II outside sum 0 with three equal class sums): %d; all signings outside sum 0 with three equal class sums: %d; S' = %d; III outside sum 0 = %d; N' = %d" %
          (int(T.sum()), int((eq & out0).sum()), int(Sp.sum()), int((III & out0).sum()), int(Np.sum())))
    print("   S = S' outside N': %d; W = III outside sum 0 and N': %d; T, S, W, N' pairwise disjoint: %s; their union: %d; bad outside sum 0 not in the union: %d" %
          (int(S.sum()), int(W.sum()), int((T & Np).sum()) == 0, int((T | S | W | Np).sum()), int((anybad & out0 & ~(T | S | W | Np)).sum())))
    print("   by least divisor (outside sum 0):", {d: c for d, c in out["least_divisor"].items() if c and d > 1})
    C = [B[t] for t in parts[0]]; P = [B[t] for t in parts[1]]; P2 = [B[t] for t in parts[2]]
    def sizes(X, q):
        c = {}
        for x in X: c[x % q] = c.get(x % q, 0) + 1
        return tuple(sorted(c.values(), reverse=True))
    # the 3-split of the class of sixteen in its own tree
    j = j0 + 1
    while len({x % 3 ** j for x in C}) == 1: j += 1
    print("   the class of sixteen parts as %s at level %d of 3; B modulo 5: %s; modulo 7: %s" % (sizes(C, 3 ** j), j, sizes(B, 5), sizes(B, 7)))
    PP = P + P2
    print("   the two classes of two together: residues modulo 5 %s, modulo 7 %s; that class of B modulo 7 has %d elements" %
          (sorted({x % 5 for x in PP}), sorted({x % 7 for x in PP}), sum(1 for b in B if b % 7 == PP[0] % 7)))
    A = C + P; A2 = C + P2
    print("   A = C + P modulo 7: %s; A' modulo 7: %s; modulo 5: %s, %s" % (sizes(A, 7), sizes(A2, 7), sizes(A, 5), sizes(A2, 5)))
    assert int(T.sum()) == 22880 and int(Sp.sum()) == 544 and int((III & out0).sum()) == 8832 and int(Np.sum()) == 2178
print("ASSERTED for both: the pieces 22880, 544, 8832, 2178")
