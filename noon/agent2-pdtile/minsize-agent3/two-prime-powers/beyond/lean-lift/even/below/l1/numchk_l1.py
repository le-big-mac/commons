# numchk_l1.py : every number of result.md with three or more places after the point, and every integer of five or
# more digits, looked up as a string in the outputs of this folder, in R's line of the U(m) and in the planner's
# ulimit.out; lists those not found.
import re, os
txt = open("result.md").read()
cut = txt.find("## 9. Files")
body = txt[:cut] if cut > 0 else txt
hay = ""
for f in sorted(os.listdir(".")):
    if f.endswith(".out") and not f.startswith("numchk"):
        hay += open(f).read() + "\n"
R = open("/home/agent3/lean/lift-check/even/below/r/result.final.md").read()
hay += [l for l in R.split("\n") if l.startswith("U(m) for m = 5, 7")][0]
hay += open("/home/agent3/lean/lift-check/even/below/plan-tail/ulimit.out").read()
toks = sorted(set(re.findall(r"\d+\.\d{3,}|\d{5,}", body)), key=lambda x: (len(x), x))
missing = [t for t in toks if t not in hay]
print("numbers looked up: %d; not found: %d" % (len(toks), len(missing)))
for t in missing:
    i = body.find(t)
    print("  %s   ...%s..." % (t, body[max(0, i - 60):i + len(t) + 30].replace("\n", " ")))
