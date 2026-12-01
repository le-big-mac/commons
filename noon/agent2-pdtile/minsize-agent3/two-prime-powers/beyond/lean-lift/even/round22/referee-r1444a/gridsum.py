# summary of the grid outputs and of any output of row22chk-style lines: usage gridsum.py FILE...
import sys, ast
tot = 0; totfail = 0
allrows = []
for f in sys.argv[1:]:
    rows = [ast.literal_eval(l) for l in open(f) if l.startswith("{")]
    done = [l.strip() for l in open(f) if l.startswith("DONE") or l.startswith("STOPPED")]
    tot += len(rows); totfail += sum(1 for r in rows if r["fails"])
    allrows += rows
    if not rows:
        print(f, ": no rows"); continue
    b = max(rows, key=lambda r: r["outsideF0"])
    print(f, ":", len(rows), "multisets;", done, "; failures:", sum(1 for r in rows if r["fails"]),
          "; |Z(C)| values:", sorted(set(r["ZC"] for r in rows)), "; column values:", sorted(set(r["III_outside_F0_N"] for r in rows)))
    print("   largest row (outside F_0):", b["outsideF0"], "=", b["E"], "+", b["III_outside_F0_N"], "+", b["Sprime_outside_N"], "(S' outside N'(B); |S'| =", b["Sprime"], ") +", b["Nprime"],
          "| bad", b["bad"], "|", b["label"], "| n", b["n"])
    print("   largest |S'| + |N'(B)| less the overlap:", max(r["Sprime_outside_N"] + r["Nprime"] for r in rows), "; largest |N'(B)|:", max(r["Nprime"] for r in rows),
          "; largest |S'|:", max(r["Sprime"] for r in rows), "; largest |S' outside N'(B)|:", max(r["Sprime_outside_N"] for r in rows))
for r in allrows:
    if r["fails"]:
        print("FAIL", r)
print("TOTAL", tot, "multisets; failures", totfail, "; largest number of bad signings", max(r["bad"] for r in allrows), "; largest row", max(r["outsideF0"] for r in allrows))
print("column equal to 36|Z(C)| > 0:", sum(1 for r in allrows if r["III_outside_F0_N"] == r["thirtysix"] > 0), "; column = 20880:", sum(1 for r in allrows if r["III_outside_F0_N"] == 20880),
      "; column not empty:", sum(1 for r in allrows if r["III_outside_F0_N"] > 0))
