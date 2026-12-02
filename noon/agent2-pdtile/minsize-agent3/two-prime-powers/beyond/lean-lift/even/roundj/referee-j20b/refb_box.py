# Referee b: the box's multiset, cut from the common brief, counted by refb_core (my own counter).
import re, sys, json, math
from fractions import Fraction
import numpy as np
import refb_core as rc

BRIEF = "/home/agent3/lean/lift-check/even/roundj/brief-j-COMMON.md"
txt = open(BRIEF, encoding="utf-8").read()
paras = [p for p in txt.split("\n") if p.startswith("> **Twenty elements")]
assert len(paras) == 1
para = paras[0]
lm = re.findall(r"\[([0-9, ]+)\] on Z_(\d+)", para)
assert len(lm) == 1
B = [int(x) for x in lm[0][0].split(",")]
n = int(lm[0][1])
print("the box's multiset, cut from the brief:", B, "on Z_%d" % n, "elements:", len(B))
assert len(B) == 20 and n == 2835

# tiny self-tests of the counter, against cases that are known by hand
o, *_ = rc.summary([0, 1, 2], 3)
assert (o["bad"], o["sum0"], o["outside"]) == (2, 0, 2), o
o, *_ = rc.summary([0, 0], 9)
assert (o["bad"], o["sum0"], o["outside"]) == (2, 2, 0), o
o, *_ = rc.summary([0, 1, 2, 3, 4], 5)
assert (o["bad"], o["sum0"], o["outside"]) == (2, 0, 2), o
# six elements 0,5,10 (a full group at 3) and 0,3,6,9,12 would be eight; take [0,5,10,0,5,10] on Z_15:
# bad: sum 0 (20 signings) or f divisible by Phi_3-type: the three pairs have equal pair sums s: s in {2,0,-2}:
# pair sums equal: all (2,2,2):1, (-2,-2,-2):1, (0,0,0): 8 (these have sum 0).  So bad = 20 + 2 = 22.
o, *_ = rc.summary([0, 5, 10, 0, 5, 10], 15)
assert (o["bad"], o["sum0"], o["outside"]) == (22, 20, 2), o
print("self-tests by hand: 4 passed")

out, masks, anybad, sum0 = rc.summary(B, n)
print("divisors of %d:" % n, len(out["bad_at"]), sorted(out["bad_at"]))
print("signings:", out["signings"])
print("BAD signings:", out["bad"])
print("of sum 0:", out["sum0"], " (binomial(20,10) =", math.comb(20, 10), ")")
print("outside sum 0:", out["outside"])
print("first split (sizes, level j):", out["first_split"])
print("share:", Fraction(out["bad"], out["signings"]), "=", "%d/%d" % (out["bad"], out["signings"]))
print("bad at d (all signings):", out["bad_at"])
print("by least divisor:", out["least_divisor"])
print("per divisor: (rows kept, largest row 1-norm, signings where the floating test differs from the exact one, least nonzero |sum|):")
for d, v in out["info"].items():
    print("  ", d, v)
assert all(v[2] == 0 for v in out["info"].values())
# N' as I understand it from the setting (bad at some divisor prime to 3, outside sum 0): printed, not asserted against a definition
pr3 = np.zeros(out["signings"], dtype=bool)
for d in masks:
    if d % 3 != 0 and d > 1:
        pr3 |= masks[d]
print("bad at some divisor > 1 prime to 3, outside sum 0:", int((pr3 & ~sum0).sum()))
p5 = masks[5] & ~sum0
p7 = masks[7] & ~sum0
p35 = masks[35] & ~sum0
print("  outside sum 0: bad at 5:", int(p5.sum()), " bad at 7:", int(p7.sum()), " bad at 35:", int(p35.sum()),
      " at 7 or 35 and not at 5:", int(((p7 | p35) & ~p5).sum()))
# classes
for q in (3, 9, 27, 81, 5, 7):
    cl = {}
    for b in B:
        cl[b % q] = cl.get(b % q, 0) + 1
    print("classes modulo", q, ":", sorted(cl.items()))
json.dump({"B": B, "n": n, "bad": out["bad"], "sum0": out["sum0"], "outside": out["outside"],
           "first_split": out["first_split"][0], "bad_at": out["bad_at"], "least": out["least_divisor"]},
          open("refb_box.json", "w"))
assert out["bad"] == 219190 and out["sum0"] == 184756 and out["outside"] == 34434, "DIFFERS from the text"
print("ASSERTED: 219190 bad, 184756 of sum 0, 34434 outside")
