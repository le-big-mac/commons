"""Adds up the counts printed by the test programs (the lines 'counts: {...}') and a few numbers quoted in result.md."""
import ast, glob, math, re
from fractions import Fraction as Fr
from dec import K, values, NOV, prime_factors
def read(f):
    for line in open(f):
        if line.startswith('counts'):
            return ast.literal_eval(line[line.index('{'):].strip())
groups = {'test_lemma.test (through test_lemma.py, test_planted.py, test_P.py)': ['test_lemma_exh.out', 'test_lemma_rand1.out', 'test_lemma_rand2.out', 'test_planted.out', 'test_planted2.out', 'test_P.out'],
          'test_shapes.py': sorted(glob.glob('test_shapes_*.out'))}
for name, files in groups.items():
    tot = {}
    for f in files:
        c = read(f)
        if c is None: print("   (no counts yet in", f, ")"); continue
        for k, v in c.items(): tot[k] = tot.get(k, 0) + v
    print(name, "files:", files); print("   totals:", tot)
for f in sorted(glob.glob('test_shapes_*.out')):
    for line in open(f):
        if line.startswith('decorations by shape') or line.startswith('largest K_same'): print("  ", f, line.strip()[:200])
s = 0; eq = 0; direct = 0
for line in open('test_kc.out'):
    m = re.search(r'(\d+) sets, failures (\d+), equality (\d+).*definition: (\d+)', line)
    if m: s += int(m.group(1)); eq += int(m.group(3)); direct += int(m.group(4)); assert m.group(2) == '0'
print(f"test_kc.out: {s} sets, equality in {eq}, A(O) also from the definition in {direct}")
print("sqrt(2/pi) * 1.267958 =", math.sqrt(2 / math.pi) * 1.267958, "; sqrt(pi/2) =", math.sqrt(math.pi / 2))
L, D = 27, [1, 1, 2, 2, 3, 12, 21, 6, 15, 24]
val = values(L, D); r = len(D); v = val[27]; new = (v != NOV) & (val[9] != v)
print(f"Z_27 D={D}: P(v_27 new at 27) = {Fr(int(new.sum()), 2**r)}; credited to 27: {K(L, D)[2][27]}; K_same = {K(L, D)[0]}")
