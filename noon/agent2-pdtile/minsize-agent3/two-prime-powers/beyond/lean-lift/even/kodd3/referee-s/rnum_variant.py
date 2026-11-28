"""Referee: the case lists again with the deficit of the type '3' taken ONLY from what Theorem 1 and the first sentence of Lemma 4 (a)
prove without Road B: for q of type 3 and x in S' (x has the single structure) the pattern {q,x} has the term 0
(A_e = 0: a value of D at e with T = {q,x} is = r mod 2 by Theorem 1 (c);  B_e = 0: e does not divide L'').
variant C: the same also for x outside S', smaller than q, of type 3 or good (single structure), at f_q f_x/4; nothing when x is ns.
variant A: that pattern at the text's amount f_q f_x/4, nothing for x outside S';   variant B: at f_q f_x/2, nothing for x outside S'.
usage: rnum_variant.py A|B  5,7,11,13 ...   and   rnum_variant.py A|B group2"""
import sys, itertools, time
from fractions import Fraction as Fr
import rnum
from rnum import f, kfam, SQset, G
class L2(rnum.Lister):
    amount = Fr(1, 4)
    def bound(self, types, edges):
        Sk = self.Sk; good = [q for q in Sk if types[q] == "good"]; best = None
        for k in range(len(good) + 1):
            for Sp in itertools.combinations(good, k):
                Sps = frozenset(Sp); ein = frozenset(e for e in edges if e <= Sps)
                tot = SQset(Sp) - self.U(Sps, ein)
                for q in Sk:
                    if q in Sps: continue
                    t = types[q]
                    if t == "ns": tot += f(q) / 4
                    elif t == "3":
                        if self.mode == "C":      # x in S', or x outside S', smaller, WITH the single structure (type 3 or good): term 0 by Theorem 1
                            tot += sum(f(q) * f(x) * self.amount for x in Sk if x != q and (x in Sps or (x < q and types[x] != "ns")))
                        else: tot += sum(f(q) * f(x) * self.amount for x in Sp)
                    else:
                        nb = set(x for x in Sp if frozenset((q, x)) in edges)
                        tot += sum(f(q) * f(x) / 2 for x in nb)
                        tot += sum(f(q) * f(x) * f(y) for x, y in itertools.combinations(Sp, 2) if x in nb or y in nb)
                if best is None or tot > best[0]: best = (tot, Sp)
        return best
var = sys.argv[1]; L2.amount = Fr(1, 2) if var == "B" else Fr(1, 4); L2.mode = var
if sys.argv[2] == "group2":
    S6 = (5, 7, 11, 13, 17, 19); S7 = S6 + (23,); L = L2(S7); g7 = G(S7)
    b = L.bound({**{p: "good" for p in S6}, 23: "3"}, frozenset())[0]
    print("variant", var, ": S_6 perfect, 23 of type 3: bound", float(b), "; minus G(S_7):", float(b - g7), "; >= G(S_7):", b >= g7)
else:
    for a in sys.argv[2:]:
        Sk = tuple(int(x) for x in a.split(",")); t0 = time.time()
        L = L2(Sk); nconf, least, lnp = L.run(); g = G(Sk)
        print("variant", var, "S_k =", Sk, ":", nconf, "configurations (%.0f s); least bound == G(S_k):" % (time.time() - t0), least[0] == g, "at", least[1], least[2])
        print("   least over the non-perfect configurations =", lnp[0], "=", float(lnp[0]), "at types", lnp[1], "edges", lnp[2], "S' =", lnp[3], flush=True)
