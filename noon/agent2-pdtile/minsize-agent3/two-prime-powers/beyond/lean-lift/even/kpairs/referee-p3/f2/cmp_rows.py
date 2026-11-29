import re, sys
ref = {}
for line in open('/home/agent3/lean/lift-check/even/kwall/mine/combine_all.rows.out'):
    m = re.match(r"\s*\(([^)]*)\)\s+t1 (\S+) U (\S+) c1c2 (\S+) g (\S+) Phi (\S+)\s+R (\S+)\s+P (\S+)", line)
    if m:
        lab = tuple(x.strip().strip("'") for x in m.group(1).split(','))
        ref[lab] = tuple(float(m.group(i)) for i in (2, 3, 4, 5, 7, 8))
mine = {}
for line in open(sys.argv[1]):
    m = re.match(r"\(([^)]*)\) t1 (\S+) U (\S+) c1c2 (\S+) g (\S+) R (\S+) P (\S+)", line)
    lab = tuple(x.strip().strip("'") for x in m.group(1).split(','))
    mine[lab] = tuple(float(m.group(i)) for i in range(2, 8))
print("rows ref", len(ref), "mine", len(mine), "labels equal", set(ref) == set(mine))
if set(ref) != set(mine):
    print(sorted(set(ref) - set(mine))[:5], sorted(set(mine) - set(ref))[:5])
worst = [0.0] * 6
nd = 0
for lab in ref:
    if lab in mine:
        d = [abs(a - b) for a, b in zip(ref[lab], mine[lab])]
        if max(d) > 0: nd += 1
        worst = [max(a, b) for a, b in zip(worst, d)]
print("rows with any printed entry different:", nd, " largest differences (t1,U,c1c2,g,R,P):", worst)
