# puts the tables of the count-*.out files together: per check the cases, the cases with a signing (count > 0),
# the largest count/bound (as a ratio) over the files, and the violations
import glob, re
from fractions import Fraction as Fr
files = sorted(f for f in glob.glob('count-*.out') if f != 'count-summary.out')
tot = {}; nms = 0
for f in files:
    lines = open(f, encoding='utf-8').read().split('\n')
    for l in lines:
        mm = re.match(r'family \S+, seed \d+, sizes \d+ to \d+: (\d+) multisets', l)
        if mm: nms += int(mm.group(1))
        mm = re.match(r'^(.{112}) +(\d+) +(\d+) +(\d+) / (\d+) +(\d+)$', l)
        if not mm: continue
        name = mm.group(1).strip(); cases, ex, c, b, v = (int(mm.group(i)) for i in range(2, 7))
        t = tot.setdefault(name, [0, 0, (0, 1), 0])
        t[0] += cases; t[1] += ex; t[3] += v
        if Fr(c, b) > Fr(*t[2]): t[2] = (c, b)
    assert any(l.startswith('VIOLATIONS: 0') for l in lines), f
print(f"files: {len(files)}: {', '.join(files)}")
print(f"multisets in all: {nms}; every file ends with VIOLATIONS: 0")
print("check | cases | with a signing (count > 0) | largest count / bound | violations")
for name in sorted(tot):
    t = tot[name]
    lc = "-" if t[2][0] == 0 else f"{t[2][0]} / {t[2][1]}"
    print(f"{name} | {t[0]} | {t[1]} | {lc} | {t[3]}")
