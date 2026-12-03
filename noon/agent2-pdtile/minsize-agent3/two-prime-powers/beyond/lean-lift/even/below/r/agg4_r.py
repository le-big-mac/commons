# puts the tables of the even-*.out files (Statement 4) together, as agg_r.py does for count-*.out
import glob, re
from fractions import Fraction as Fr
files = sorted(f for f in glob.glob('even-*.out') if f != 'even-summary.out')
tot = {}; nms = 0; kinds = {}
for f in files:
    lines = open(f, encoding='utf-8').read().split('\n')
    for l in lines:
        mm = re.match(r'family \S+, seed \d+, sizes \d+ to \d+: (\d+) multisets', l)
        if mm: nms += int(mm.group(1))
        if l.startswith('rows by rule:'):
            import ast
            for k, v in ast.literal_eval(l.split(':', 1)[1].strip()): kinds[k] = kinds.get(k, 0) + int(v)
        mm = re.match(r'^(.{112}) +(\d+) +(\d+) +(\d+) / (\d+) +(\d+)$', l)
        if not mm: continue
        name = mm.group(1).strip(); cases, ex, c, b, v = (int(mm.group(i)) for i in range(2, 7))
        t = tot.setdefault(name, [0, 0, (0, 1), 0])
        t[0] += cases; t[1] += ex; t[3] += v
        if Fr(c, b) > Fr(*t[2]): t[2] = (c, b)
    assert any(l.startswith('VIOLATIONS: 0') for l in lines), f
print(f"files: {len(files)}: {', '.join(files)}")
print(f"multisets in all: {nms}; every file ends with VIOLATIONS: 0")
print("rows by rule: " + "; ".join(f"{k}: {v}" for k, v in sorted(kinds.items())))
print("check | cases | with a signing (count > 0) | largest count / bound | violations")
for name in sorted(tot):
    t = tot[name]
    lc = "-" if t[2][0] == 0 else f"{t[2][0]} / {t[2][1]}"
    print(f"{name} | {t[0]} | {t[1]} | {lc} | {t[3]}")
