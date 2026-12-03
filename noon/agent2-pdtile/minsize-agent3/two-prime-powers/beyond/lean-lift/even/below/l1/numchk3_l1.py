# numchk3_l1.py : the look-up of the final text (parts 0 to 8), three ways: (A) in the .out files of this folder (not
# the look-ups' own), R's line of the U(m) and the planner's ulimit.out; (B) A and the referees' two first reports;
# (C) B and their two second reports.  Lists what (C) does not find, and what only the reports have.
import re, os
txt = open("result.md").read()
body = txt[:txt.find("## 9. Files")]
A = ""
for f in sorted(os.listdir(".")):
    if f.endswith(".out") and not f.startswith("numchk"):
        A += open(f).read() + "\n"
Bd = "/home/agent3/lean/lift-check/even/below/"
R = open(Bd + "r/result.final.md").read()
A += [l for l in R.split("\n") if l.startswith("U(m) for m = 5, 7")][0]
A += open(Bd + "plan-tail/ulimit.out").read()
r1a, r1b = open(Bd + "report-referee-l1a.md").read(), open(Bd + "report-referee-l1b.md").read()
r2 = open(Bd + "report-referee-l1a-2.md").read() + open(Bd + "report-referee-l1b-2.md").read()
toks = sorted(set(re.findall(r"\d+\.\d{3,}|\d{5,}", body)), key=lambda x: (len(x), x))
mA = [t for t in toks if t not in A]
mB = [t for t in toks if t not in A + r1a + r1b]
mC = [t for t in toks if t not in A + r1a + r1b + r2]
mAb = [t for t in toks if t not in A + r1a + r2]          # without referee l1b's first report
print("numbers looked up: %d; not found (A) %d, (B) %d, (C) %d; without referee l1b's first report (A, l1a's first, the second reports): %d" % (len(toks), len(mA), len(mB), len(mC), len(mAb)))
print("found only with the reports (in A not found, in C found): %s" % [t for t in mA if t not in mC])
print("found only with referee l1b's first report: %s" % [t for t in mAb if t not in mC])
for t in mC:
    i = body.find(t)
    print("  %s   ...%s..." % (t, body[max(0, i - 50):i + len(t) + 25].replace("\n", " ")))
