# summary of an output file of row22chk.py
import sys, ast
rows = [ast.literal_eval(l) for l in open(sys.argv[1]) if l.startswith("{")]
print(sys.argv[1], ":", len(rows), "multisets of twenty-two elements; with a failure:", sum(1 for r in rows if r["fails"]))
for r in rows:
    if r["fails"]:
        print("FAIL", r)
print("III outside F_0 and N'(B) not empty in", sum(1 for r in rows if r["III_outside_F0_N"] > 0), "; equal to 36|Z(C)| with Z(C) not empty in",
      sum(1 for r in rows if r["III_outside_F0_N"] == r["thirtysix"] > 0), "; below 36|Z(C)| in", sum(1 for r in rows if r["III_outside_F0_N"] < r["thirtysix"]))
print("largest: bad", max(r["bad"] for r in rows), "; outside F_0", max(r["outsideF0"] for r in rows), "; III outside F_0 and N'", max(r["III_outside_F0_N"] for r in rows),
      "; |Z(C)|", max(r["ZC"] for r in rows), "; |N'(B)|", max(r["Nprime"] for r in rows), "; |S'|", max(r["Sprime"] for r in rows))
by = {}
for r in rows:
    by.setdefault(r["splitC"], []).append(r)
print("by the 3-split of C: number; largest |Z(C)| / cap; largest III outside F_0 and N'; number with the column not empty")
for s in sorted(by, key=lambda s: -max(r["ZC"] for r in by[s])):
    rs = by[s]
    print(s, len(rs), "|", max(r["ZC"] for r in rs), "/", rs[0]["cap"], "|", max(r["III_outside_F0_N"] for r in rs), "|", sum(1 for r in rs if r["III_outside_F0_N"] > 0))
print("moduli:", sorted(set(r["n"] for r in rows)), "; split levels:", sorted(set(r["j0"] for r in rows)))
print("with |Z(C)| = 580:", sum(1 for r in rows if r["ZC"] == 580), "; with the column = 20880:", sum(1 for r in rows if r["III_outside_F0_N"] == 20880),
      "; largest row (outside F_0) among those with |Z(C)| = 580:", max([r["outsideF0"] for r in rows if r["ZC"] == 580] or [0]),
      "; largest |S'| + |N'(B)| - |S' in N'| among them:", max([r["Sprime_outside_N"] + r["Nprime"] for r in rows if r["ZC"] == 580] or [0]))
