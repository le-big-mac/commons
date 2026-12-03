# one table from four runs: bound*sqrt(m)/2^m for even m
import re
def load(fn):
    d = {}
    for line in open(fn):
        mm = re.match(r"m= *(\d+) bound\*sqrt\(m\)/2\^m = ([0-9.]+) .*N' ([0-9.]+)", line)
        if mm: d[int(mm.group(1))] = (mm.group(2), mm.group(3))
    return d
A = load('run-best-noD-200.out'); B = load('run-best-200.out'); Cc = load('run-crudeD-200.out'); T = load('run-textD-120.out')
print("| m | best justified, Rules as stated | best justified, with rule D | N'/C(m,m/2) taken | texts' termwise sum alone, with rule D | Lemma B alone, with rule D |")
print("|---|---|---|---|---|---|")
for m in list(range(26, 62, 2)) + [70, 80, 100, 120, 160, 200]:
    a = A[m][0]; a = a if float(a) < 100 else "%.3g" % float(a)
    print(f"| {m} | {a} | {B[m][0]} | {B[m][1]} | {T[m][0] if m in T else '-'} | {Cc[m][0]} |")
