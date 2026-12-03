# numchk2_l1.py : the look-up of numchk_l1.py again after the revision, to a new file (numchk2_l1.out).
# Haystack: every .out of this folder but the look-ups' own, R's line of the U(m), the planner's ulimit.out, and the
# two referees' reports (for the numbers that the revision quotes from them).
import re, os
txt = open("result.md").read()
cut = txt.find("## 9. Files")
body = txt[:cut]
hay = ""
for f in sorted(os.listdir(".")):
    if f.endswith(".out") and not f.startswith("numchk"):
        hay += open(f).read() + "\n"
B = "/home/agent3/lean/lift-check/even/below/"
R = open(B + "r/result.final.md").read()
hay += [l for l in R.split("\n") if l.startswith("U(m) for m = 5, 7")][0]
hay += open(B + "plan-tail/ulimit.out").read()
hay += open(B + "report-referee-l1a.md").read() + open(B + "report-referee-l1b.md").read()
toks = sorted(set(re.findall(r"\d+\.\d{3,}|\d{5,}", body)), key=lambda x: (len(x), x))
missing = [t for t in toks if t not in hay]
print("numbers looked up: %d; not found: %d" % (len(toks), len(missing)))
for t in missing:
    i = body.find(t)
    print("  %s   ...%s..." % (t, body[max(0, i - 60):i + len(t) + 30].replace("\n", " ")))
