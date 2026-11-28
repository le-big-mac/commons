import re, glob
from fractions import Fraction as F
best = []
for f in sorted(glob.glob('*.out')):
    for m in re.finditer(r"least U\(L'\) - K_other outside \(S11\): (\d+)(?:/(\d+))? = [0-9.]+ at (\[.*?\]) \((.*?)\)", open(f).read()):
        best.append((F(int(m.group(1)), int(m.group(2) or 1)), f, m.group(4)))
best.sort()
for b in best:
    print(b[0], float(b[0]), b[1], b[2])
qs = []
for f in sorted(glob.glob('*.out')):
    L = re.search(r"L=(\d+);", open(f).read())
    for m in re.finditer(r"^    (S11|S1n|OO|M0|M2|E0|EE|all0|N\(3 not\| L\)): n=(\d+); largest K_other (\S+) = [0-9.]+ at .*?largest K_other/bound\(a\) ([0-9.]+)", open(f).read(), re.M):
        qs.append((m.group(1), float(m.group(4)), m.group(3), f))
for s in ('S11', 'S1n', 'OO', 'M0', 'M2', 'E0', 'EE', 'all0', 'N(3 not| L)'):
    rows = [q for q in qs if q[0] == s]
    top = max(rows, key=lambda q: q[1])
    topk = max(rows, key=lambda q: F(q[2]))
    top_no3 = max((q for q in rows if q[3] not in ('exh3.out', 'exh5.out', 'exh7.out')), key=lambda q: q[1], default=None)
    print(s, 'largest quotient', top[1], 'in', top[3], '; outside Z_3, Z_5, Z_7:', (top_no3[1], top_no3[3]) if top_no3 else None, '; largest K_other', topk[2], 'in', topk[3])
