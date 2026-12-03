"""Referee ea, second look: the formula counts of part 3 (c) on the FINAL texts (blanks taken out), and some sentences looked up."""
import re
EV = "/home/agent3/lean/lift-check/even/below/"
def raw(p):
    with open(EV + p, encoding="utf-8") as f: return f.read()
def nb(s): return re.sub(r"\s+", "", s)
def flat(s): return re.sub(r"\s+", " ", s)
L1, A, B_ = raw("l1/result.final.md"), raw("l2a/result.final.md"), raw("l2b/result.final.md")
AR, BR = raw("l2a/result.as-returned.md"), raw("l2b/result.as-returned.md")
forms = [("1 (a)", "c_(2k−1) = c_(2k)", (3, 1, 1)), ("1 (b)", "c_(r+2)/c_r = 1 − 1/(2⌈r/2⌉ + 2)", (2, 1, 0)), ("1 (c)", "c_(r+1) ≤ c_r", (1, 1, 1)),
         ("1 (d)", "R(m+2, t) ≤ R(m, t)", (4, 2, 1)), ("2 (b)", "c_m·√m < √(2/π)", (2, 1, 2)), ("2 (c)", "R(m, t)² ≤ ⌈m/2⌉/⌈(m−t)/2⌉ ≤ (m+1)/(m−t)", (2, 1, 1)),
         ("3 (b)", "|E| ≤ Z(x)·(Z(y+z) − Z(y)Z(z)) for three even classes", (1, 0, 1)), ("3 (c)", "|E| ≤ M(x)·Z(y+z) for three odd classes", (1, 0, 1)),
         ("4", "c_a·c_b/c_(a+b) < √(2(a+b+1)/(π·a·b))", (2, 1, 1))]
for name, f, told in forms:
    mine = (nb(L1).count(nb(f)), nb(A).count(nb(f)), nb(B_).count(nb(f)))
    old = (nb(L1).count(nb(f)), nb(AR).count(nb(f)), nb(BR).count(nb(f)))
    print(f"RESULT L1 {name}: the text has {told}; on the final texts {mine} {'EQUAL' if mine == told else 'DIFFERENT'}; on the texts as returned {old}")
for key, t in (("text a final", A), ("text a as returned", AR), ("text b final", B_), ("text b as returned", BR)):
    ft = flat(t)
    for s in ("(U1) O(r) ≤ Z(r)/4 (r even), so b(r) ≤ (5/4)·Z(r)", "(U2) b(r) ≤ (4/5)·M(r) (r odd)", "For every size r ≥ 1, table and hypothesis numbers alike", "θ\\* = 5/4", "w\\* = 0.8", "held", "wrote from", "written from"):
        print(f"RESULT {key}: places of {s!r}: {ft.count(s)}")
ft = flat(B_)
for s in ("I wrote from", "held against"):
    for m in re.finditer(re.escape(s), ft):
        print("   ctx text b final:", ft[max(0, m.start() - 160): m.end() + 200])
        break
