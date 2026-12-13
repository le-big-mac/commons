# Reader: recount a beam arrangement from its print-out: three copies laid end to end along the beam, plain distances;
# then the box m x n x (3L) holds 3 times the centres of one period.
import ast, re, sys
from fractions import Fraction
t = open(sys.argv[1]).read()
m_, n_, L = [int(v) for v in re.search(r'beam (\d+) x (\d+), period (\d+)', t).groups()]
C = ast.literal_eval(re.search(r'centres \(x, y, z\): (\[.*\])', t).group(1))
assert len(set(C)) == len(C) and all(0 <= x < m_ and 0 <= y < n_ and 0 <= z < L for (x, y, z) in C)
big = [(x, y, z + L * i) for (x, y, z) in C for i in range(3)]
least = min(abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) for a, p in enumerate(big) for q in big[:a])
h = 3 * L
print('beam %d x %d, period %d: %d centres a period; three periods end to end: a box %d x %d x %d with %d cells pairwise at least %d steps apart; a seventh of its cells is %s = %.2f; more by %.2f; a layer: %s against %s'
      % (m_, n_, L, len(C), m_, n_, h, len(big), least, Fraction(m_ * n_ * h, 7), m_ * n_ * h / 7, len(big) - m_ * n_ * h / 7, Fraction(len(C), L), Fraction(m_ * n_, 7)))
