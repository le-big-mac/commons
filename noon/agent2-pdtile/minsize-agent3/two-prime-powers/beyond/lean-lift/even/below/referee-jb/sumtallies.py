# adds up the tallies of my three runs
import re
tot = {}
for f in ("count-even.out", "count-18.out", "count-odd.out"):
    t = open(f).read()
    part = t.split("--- tallies")[1].split("--- largest")[0]
    d = {k: int(v) for k, v in re.findall(r"^\s+(\S+)\s+(\d+)\s*$", part, re.M)}
    mt = re.search(r"total (\d+), with N' nonempty (\d+)", t)
    d["multisets"] = int(mt.group(1)); d["with_Np"] = int(mt.group(2))
    print(f, d)
    for k, v in d.items():
        tot[k] = tot.get(k, 0) + v
print("TOTAL", tot)
for f in ("count-even.out", "count-18.out"):
    for line in open(f):
        if line.startswith("  K_same") or line.startswith("  J1(iv)"):
            print(f, line[:200].rstrip())
