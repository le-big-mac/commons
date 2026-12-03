# compare my table (C) with the author's table (sbnum-100.out, part 2): tau, tau/c_m, tau*, tau*/c_m, even number
import re
mine, theirs = {}, {}
for line in open('refnum-100-2.out'):
    f = [x.strip() for x in line.split('|')]
    if len(f) >= 10 and f[0].isdigit():
        mine[int(f[0])] = f[1:6]
part2 = False
for line in open('../sb/sbnum-100.out'):
    if line.startswith('part 2'):
        part2 = True
    f = [x.strip() for x in line.split('|')]
    if part2 and len(f) >= 10 and f[0].isdigit():
        theirs[int(f[0])] = f[1:6]
ms = sorted(set(mine) & set(theirs))
diff = [(m, mine[m], theirs[m]) for m in ms if mine[m] != theirs[m]]
print("sizes compared: %d (even m from %d to %d); rows that differ in tau, tau/c_m, tau*, tau*/c_m or the even number: %d" % (len(ms), ms[0], ms[-1], len(diff)))
for d in diff:
    print("  ", d)
# the table printed in the text (part 4 (D)): m, tau, tau/c_m, tau*, tau*/c_m, even number
txt = {}
for line in open('../sb/result.as-returned.md'):
    f = [x.strip() for x in line.strip().strip('|').split('|')]
    if len(f) == 10 and f[0].isdigit():
        txt[int(f[0])] = f[1:6]
d2 = [(m, mine[m], txt[m]) for m in sorted(txt) if mine.get(m) != txt[m]]
print("rows of the table in the text: %d; rows that differ from mine: %d" % (len(txt), len(d2)))
for d in d2:
    print("  ", d)
