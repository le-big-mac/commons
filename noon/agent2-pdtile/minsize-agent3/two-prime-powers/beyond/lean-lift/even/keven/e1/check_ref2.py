"""(5) how many of the listed patterns enter U_1*; (7) the 121 decorations of the first run of test_c.py."""
import sys, glob, ast
sys.argv = sys.argv[:1]
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    from sums_e1 import *
sel = [(p, G) for p, G in non3 if rk3(p) <= 1]
print("patterns with N <= 33:", len(pats), "; not powers of 3:", len(non3), "; entering U_1*:", len(sel), "=", sum(1 for p, G in sel if rk3(p) == 0), "without 3 +", sum(1 for p, G in sel if rk3(p) == 1), "with 3 at rank 1 and another prime")
seen = set(); both = none = one = 0
for f in sorted(glob.glob('test_c-6*.first-run-generator-bug.out')):
    for line in open(f):
        if not line.startswith('FAIL'): continue
        L = int(line.split()[2]); D = ast.literal_eval(line[line.index('['):line.rindex(']') + 1])
        if (L, tuple(D)) in seen: continue
        seen.add((L, tuple(D))); cl = {b % 3 for b in D if b % 3}
        both += len(cl) == 2; none += len(cl) == 0; one += len(cl) == 1
print("first run of test_c.py:", len(seen), "decorations; elements prime to 3 in both classes:", both, "; in none:", none, "; in one class:", one)
