# Second look.  (A) my slot counter against my first counter on one multiset; (B) the two named multisets of the row
# (16,4,2) (Remark R1642'), counted with their pieces; (C) Remark X: the three exact rows and the five first splits.
import time, sys
from refcount import *
from slotcount import *
T0 = time.time()
def P2(L): return [x for x in L for _ in range(2)]
X16 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]
X14 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
A20 = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
A18 = [191, 191, 408, 408, 574, 574, 614, 614, 1411, 1411, 1438, 1438, 2022, 2022, 2115, 2115, 2252, 2252]
# (A)
B = [(9 * a) % 8505 for a in X16] + [1, 1, 1, 1, 2, 2]
s = pieces_slots(B, 8505)
p = pieces(B, 8505)
f = dict(bad=int(p["bad"].sum()), F0=int(p["F0"].sum()), Np=int((p["N"] & ~p["F0"]).sum()), III_out=int((p["III"] & ~p["F0"]).sum()), II_out=int((p["II"] & ~p["F0"]).sum()))
same = all(s[k] == f[k] for k in f)
print("(A) 9*X16 with [1,1,1,1,2,2] on Z_8505: slot counter", {k: s[k] for k in f}, "; first counter (all 4194304 signings)", f, "; EQUAL" if same else "; DIFFERENT", "; seconds", round(time.time() - T0), flush=True)
assert same
print("    first split", s["sizes"], ": III outside F_0", s["III_out"], "(column 28176); bad in all", s["bad"], "; E", s["E"], "; rest of II", s["Sp"], "; N'", s["Np"], flush=True)
# (B)
B1 = P2([65097, 79519, 81479, 111996, 130549, 139806, 191430, 217512, 239463, 240543, 264465])
s = pieces_slots(B1, 280665)
print("(B) the eleven pairs on Z_280665: first split", s["sizes"], "at level", s["j0"], ": bad in all", s["bad"], "= 705432 +", s["bad_out"], "; equal sums", s["E"], "; the rest of II", s["Sp"],
      "; III outside F_0", s["III_out"], "; N'", s["Np"], "; the four pieces add up to the whole less", -s["overlap"] if s["overlap"] < 0 else s["overlap"], "(0: disjoint); Lemma T", s["lemT"], s["R0"], "; E in II", s["E_in_II"], "; seconds", round(time.time() - T0), flush=True)
B2 = [4941, 4941, 4968, 4968, 6399, 6399, 8964, 8964, 10207, 10207, 10207, 10207, 10962, 10962, 14582, 14582, 16740, 16740, 18900, 18900, 24516, 24516]
s = pieces_slots(B2, 25515)
print("(B) the multiset on Z_25515: first split", s["sizes"], "at level", s["j0"], ": bad in all", s["bad"], "= 705432 +", s["bad_out"], "; equal sums", s["E"], "; the rest of II", s["Sp"],
      "; III outside F_0", s["III_out"], "; N'", s["Np"], "; overlap of the four pieces", s["overlap"], "; Lemma T", s["lemT"], s["R0"], "; seconds", round(time.time() - T0), flush=True)
j0, sizes, parts = split(B2, 25515)
print("    its classes:", [sorted(set(B2[t] for t in pp)) for pp in parts], "; the class of two modulo 35:", [B2[t] % 35 for t in parts[2]])
# (C) Remark X
REC = P2([19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]); R385 = [x % 385 for x in REC]
def simple(B, n):
    S = Slots(B, n); F0 = S.total == 0
    anyb = np.zeros(F0.shape, bool); N = anyb.copy()
    for d in divisors(n):
        g = S.bad(d); anyb |= g
        if d % 3: N |= g
    return S.count(anyb & ~F0), S.count(N & ~F0), split(B, n)[1]
print("(C) the record modulo 385 on Z_385: (bad outside F_0, N', 3-split)", simple(R385, 385), flush=True)
for res in ([0] * 21 + [1], [0] * 19 + [1, 1, 2], [0] * 20 + [1, 2], [0] * 20 + [1, 1], [0] * 18 + [1, 1, 1, 2]):
    Bl = [next(x for x in range(b, 1155, 385) if x % 3 == c) for c, b in zip(res, R385)]
    print("    lifted to Z_1155 with the residues modulo 3", sorted(set(res)), ": (bad outside F_0, N', 3-split)", simple(Bl, 1155), flush=True)
for name, A, small, n in (("(20,2)", A20, [1, 1], 25515), ("(18,4)", A18, [1, 1, 1, 1], 25515), ("(18,2,2)", A18, [1, 1, 2, 2], 25515), ("(14,4,4)", X14, [1] * 4 + [2] * 4, 8505)):
    B = [(9 * a) % n for a in A] + small
    S = Slots(B, n); F0 = S.total == 0; III = np.zeros(F0.shape, bool); anyb = III.copy(); j0, sizes, parts = split(B, n)
    for d in divisors(n):
        g = S.bad(d); anyb |= g
        if v3(d) > j0: III |= g
    print("    nine times the multiset of", len(A), "with", small, "on Z_%d:" % n, "3-split", sizes, "; III outside F_0", S.count(III & ~F0), "; bad in all", S.count(anyb), "; seconds", round(time.time() - T0), flush=True)
