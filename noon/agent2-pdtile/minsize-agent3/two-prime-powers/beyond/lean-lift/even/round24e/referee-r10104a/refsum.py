import ast, re
for f in ("rand-7.out",):
    for line in open(f):
        if line.startswith("pairs by (family, mode):"):
            d = ast.literal_eval(line.split(":", 1)[1].strip()); fam = {}
            for (a, b), v in d.items(): fam[a] = fam.get(a, 0) + v
            print(f, fam, "sum", sum(fam.values()))
            md = {}
            for (a, b), v in d.items(): md[b] = md.get(b, 0) + v
            print("by mode", md)
        if line.startswith("largest number of partners"): print(line.strip())
tot = 0
for line in open("walk.out"):
    m = re.search(r": (\d+) pairs counted", line); tot += int(m.group(1))
print("walk pairs", tot)
import glob
print("error files:", {g: len(open(g).read()) for g in sorted(glob.glob("*.err"))})
