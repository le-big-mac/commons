# all multisets of twenty-two elements that my runs counted: totals over the output files
import sys, ast, glob
files = ["named22.out", "extra22.out", "built22-a.out", "built22-b.out", "built22-c.out", "grid-T14.out", "grid-v500-870.out",
         "grid-v97-127.out", "grid-v298-469.out"]
tot = 0; rows = []
for f in files:
    r = [ast.literal_eval(l) for l in open(f) if l.startswith("{")]
    print(f, len(r), "multisets; failures", sum(1 for x in r if x["fails"]), "; moduli", sorted(set(x["n"] for x in r)), "; split levels", sorted(set(x["j0"] for x in r)))
    rows += r
print("TOTAL (without the climb anneal22):", len(rows), "; failures:", sum(1 for x in rows if x["fails"]))
print("largest number of bad signings:", max(x["bad"] for x in rows), "; largest row:", max(x["outsideF0"] for x in rows))
print("column III outside F_0 and N'(B): not empty in", sum(1 for x in rows if x["III_outside_F0_N"] > 0), "; = 36|Z(C)| > 0 in",
      sum(1 for x in rows if x["III_outside_F0_N"] == x["thirtysix"] > 0), "; < 36|Z(C)| in", sum(1 for x in rows if x["III_outside_F0_N"] < x["thirtysix"]),
      "; = 20880 in", sum(1 for x in rows if x["III_outside_F0_N"] == 20880), "; largest", max(x["III_outside_F0_N"] for x in rows))
print("signings of the column checked one by one:", sum(x["III_outside_F0_N"] for x in rows))
by = {}
for x in rows:
    by.setdefault(x["splitC"], []).append(x)
print("by the 3-split of C: multisets | largest |Z(C)| / cap | largest column | with the column not empty")
for s in sorted(by, key=lambda s: -max(x["ZC"] for x in by[s])):
    v = by[s]
    print("  ", s, len(v), "|", max(x["ZC"] for x in v), "/", v[0]["cap"], "|", max(x["III_outside_F0_N"] for x in v), "|", sum(1 for x in v if x["III_outside_F0_N"] > 0))
print("Z_j0(C) = Z_0(C) in all:", all(x["ZC"] == x["ZC_level0"] for x in rows), "; E = 100100 and inside II in all:", all(x["E"] == 100100 == x["E_in_II"] for x in rows))
print("with a class of fourteen with |Z| = 580: ", sum(1 for x in rows if x["ZC"] == 580), "; largest row among them:", max(x["outsideF0"] for x in rows if x["ZC"] == 580))
