# Reader, fifteenth look: the closing paragraph of note-tenth-3.md against the saved report and the two print-outs.
# usage: python -I -B rdr15_closing.py FIFTEENTH-FOLDER
import sys, os, re
F = sys.argv[1]
rep = open(os.path.join(F, "report-reader-n.md"), encoding="utf-8").read(); body = rep[rep.index("## Report of the hard reader of the edge addendum, fourteenth look"):]
note = open(os.path.join(F, "note-tenth-3.md"), encoding="utf-8").read(); ninth_old = "so numbers for the corners that were found together with all the others might come near 4."
blocks = re.split(r"\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )", body)[1:]
tot = 0; order = []
for b in blocks:
    num, kind = re.match(r"\*\*(\d+)\. (\w+)\.", b).groups(); olds = [l.strip()[len("- **Old:** "):].strip()[1:-1] for l in b.split("\n") if l.strip().startswith("- **Old:** ")]
    tot += len(olds); order += [(int(num), kind, o) for o in olds]
    print("finding %2s %-9s pairs %d  %s" % (num, kind, len(olds), b.split("\n")[0][:110]))
print("findings: %d (required: %s); pairs: %d; pairs of the required findings: %d" % (len(blocks), [n for n in sorted({n for n, k, o in order if k == "REQUIRED"})], tot, sum(1 for n, k, o in order if k == "REQUIRED")))
pos = [i + 1 for i, (n, k, o) in enumerate(order) if o == ninth_old]
print("the pair for the ninth addendum: number %s of the %d in the report's order, in finding %s; the report's thirty-second pair has the Old %r" % (pos, tot, [n for n, k, o in order if o == ninth_old], order[31][2][:40]))
print("what my finding 8 says of the second test: %s" % re.search(r"- A second test you can make and I cannot:[^\n]*", body).group(0))
fd = open(os.path.join(F, "long/floor-d1-test.out")).read(); ip = open(os.path.join(F, "long/test-j1-ipm.out")).read()
m = re.search(r"columns that can become the largest inside the box: (\d+) of (\d+) \(corner windows (\d+), windows with a label I (\d+), blocks (\d+): all of them\)", fd)
kept, allc, cw, iw, bl = map(int, m.groups()); print("the test: kept %d of %d = corner windows %d + windows with a label I %d + blocks %d (sum %d); %.1f in 100" % (kept, allc, cw, iw, bl, cw + iw + bl, 100 * kept / allc))
print("   seed: %s; start: %s" % (re.search(r"the start \(([^)]+)\)", fd).group(1), re.search(r"the start \([^)]+\): (.*?); MU", fd).group(1)))
print("   box: %s; MU and rho as given: %s" % (re.search(r"the box: (rho = [\d.]+)", fd).group(1), re.search(r"(MU = \d+, rho = [\d.e-]+ centres[^;]*)", fd).group(1)))
print("   %s" % re.search(r"A FLOOR.*", fd).group(0))
fl = float(re.search(r"less a seventh of the cells: ([\d.]+) centres", fd).group(1)); pr = float(re.search(r"so ([\d.]+) centres a cube over a seventh of the cells; the largest row error", ip).group(1)); du = float(re.search(r"A CEILING for the cubes of ([\d.]+) centres", ip).group(1))
print("   the floor %.6f; the interior point's shares %.6f (row error %s); its numbers %.6f; floor - shares = %+.6f; numbers - floor = %+.6f" % (fl, pr, re.search(r"the largest row error ([\d.e+-]+)", ip).group(1), du, fl - pr, du - fl))
clo = note[note.index("*After the reading"):]
for q in ("31 of 32", "four were required", "The thirty-second pair", "59,389 of the 718,148", "within 8 times 0.001", "150.666704", "150.666703 (its shares) and 150.666705 (its numbers)", "from the numbers that the interior point gives for the whole programme there"):
    print("   in the closing paragraph: %r %d time(s)" % (q, clo.count(q)))
print("718,149 in the text: %d time(s); 718,148: %d time(s)" % (note.count("718,149"), note.count("718,148")))
