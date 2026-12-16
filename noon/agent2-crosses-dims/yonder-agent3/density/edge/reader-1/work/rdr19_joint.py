# Reader, nineteenth look: the figures of the eleventh's sentences on the two joint steps against their print-outs.
# usage: python -I -B rdr19_joint.py JOINT-FOLDER ELEVENTH-TEXT EIGHTEENTH-LONG
import sys, os, re
from fractions import Fraction as Fr
J, note, E = sys.argv[1], open(sys.argv[2], encoding="utf-8").read(), sys.argv[3]
b21 = open(os.path.join(J, "d3-box-21.out")).read(); b1 = open(os.path.join(J, "d3-box-1.out")).read(); log = open(os.path.join(J, "d3-box-21.highs.log")).read()
par = note[note.index("**Where the road was left.**"):note.index("## 4. What is not shown")]
st = re.search(r"the start \(([^)]+)\): the cube's ceiling ([0-9.]+) centres over a seventh, the beams' excess ([0-9.e+-]+)", b21)
bx = re.search(r"the box: rho = ([0-9.]+) centres for the corner windows' numbers \((\d+) of them\), ([0-9.]+) for the others' \((\d+)\)", b21)
cp = re.search(r"columns that can become the largest inside the box: (\d+) of (\d+) \(corner windows (\d+), windows with a label I (\d+), blocks (\d+)", b21)
tg = re.search(r"columns that are the largest of their class to 1e-9 \(times 216\): (\d+) of (\d+) \(corner windows (\d+), windows with a label I (\d+), blocks (\d+)\)", b21)
print("the joint step: start %s, worth %s; box %s and %s; in play %s (corner windows %s, windows with a label I %s, blocks %s); exactly the largest at its start: %s (corner windows %s, windows with a label I %s, blocks %s)" % (st.group(1), st.group(2), bx.group(1), bx.group(3), cp.group(1), cp.group(3), cp.group(4), cp.group(5), tg.group(1), tg.group(3), tg.group(4), tg.group(5)))
for q in ("ρ = 0.000385", "580,853 columns in play", "413,345 of them of windows with a label I", "After 113 iterations and 1,754 seconds", "from the numbers after step 9", "With room for 600,000 columns", "I stopped it", "no numbers were saved", "nothing is claimed from it", "stopped after half an hour", "never came to the solver"):
    print("   the text has %r: %d time(s)" % (q, par.count(q)))
print("   0.0012 * 0.85^7 = %.6f; 0.85^6: %.6f" % (0.0012 * 0.85 ** 7, 0.0012 * 0.85 ** 6))
its = re.findall(r"^ +(\d+)\*? +(-?[0-9.e+]+) +(-?[0-9.e+]+) +[0-9.e+-]+ +[0-9.e+-]+ +([0-9.e+-]+) +(\d+)s$", log, re.M); last = its[-1]
tgt = Fr(474552, 7); p, d = Fr(last[1]), Fr(last[2])
print("the solver's log: last iteration %s at %s s; its two objectives %s and %s; relative gap %s; over a seventh, in centres: the shares' %.6f and the numbers' %.6f; the start %s; so the best in that box lay between them, %.3f to %.3f below the start, if both points kept their rows (the log's residuals: 1e-14 and 3e-16)" % (
    last[0], last[4], last[1], last[2], last[3], float((-p - tgt) / 216), float((-d - tgt) / 216), st.group(2), float(Fr(st.group(2)) - (-d - tgt) / 216), float(Fr(st.group(2)) - (-p - tgt) / 216)))
print("   seconds for the last ten iterations: %s" % [int(its[i][4]) - int(its[i - 1][4]) for i in range(len(its) - 10, len(its))])
print("   what the print-out says of a limit: %s" % re.search(r"STOPPED BY ME[^\n]*", b21).group(0)[:330])
c1 = open(os.path.join(E, "d3-cbox-1.out")).read(); t1 = re.search(r"columns that are the largest of their class to 1e-9 \(times 216\): (\d+) of (\d+) \(corner windows (\d+), blocks (\d+)\)", c1)
print("the first try: %s" % re.search(r"STOPPED BY ME[^\n]*", b1).group(0)[:400])
print("   exactly the largest under the lifted numbers: corner windows %s (d3-cbox-1.out) and windows with a label I %s (d3-box-21.out; those classes' numbers never moved): together %d, more than the 420,000 that the loop allowed: %s" % (t1.group(3), tg.group(4), int(t1.group(3)) + int(tg.group(4)), int(t1.group(3)) + int(tg.group(4)) > 420000))
