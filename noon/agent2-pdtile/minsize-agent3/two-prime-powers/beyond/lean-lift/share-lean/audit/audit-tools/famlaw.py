# The family's count by two routes of my own, for sets too large for Lean's #eval:
# (1) brute force over all signings of the sum(p-1) elements (the function count of systems.py);
# (2) the family's law: p flat with probability 2^-(p-2) independently, signs independent and uniform;
#     count = N * 2^(number of elements).
# Then the inequality for the systems of systems.py whose family Lean did not evaluate, with LEAN's count
# for the system (read from the Lean output) and MY count for the family.
# usage: famlaw.py LEAN.out
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations, product
from fractions import Fraction
from systems import S, count, fam_system


def fam_by_law(V):
    N = Fraction(0)
    for k in range(len(V) + 1):
        for F in combinations(V, k):
            pF = Fraction(1)
            for p in V:
                f = Fraction(1, 2 ** (p - 2))
                pF *= f if p in F else 1 - f
            for e in product((+1, -1), repeat=k):
                values = set()
                for j in range(1, k + 1, 2):
                    for idx in combinations(range(k), j):
                        values.add(sum(e[i] * F[i] for i in idx))
                N += pF * Fraction(1, 2 ** k) * len(values)
    return N


lean = {}
for line in open(sys.argv[1]):
    m = re.match(r'\("(\w+)", (\d+), (\d+)\)', line.strip())
    if m:
        lean[m.group(1)] = (int(m.group(2)), int(m.group(3)))

for V in ([3, 5], [3, 5, 7], [3, 5, 9], [3, 5, 7, 9]):
    n, A = fam_system(V)
    N = fam_by_law(V)
    c_law = N * 2 ** n
    c_brute = count(n, V, A)
    print("family on", V, ": elements", n, "; N by the law =", N, "; count by the law =", c_law,
          "; count by brute force over", 2 ** n, "signings =", c_brute, "; same:", c_law == c_brute)
    if V == [3, 5, 7, 9]:
        for name, m, W, B, ok, note in S:
            if W == V and ok:
                lc, le = lean[name]
                lhs = lc * 2 ** n
                rhs = c_brute * 2 ** le
                print("  ", name, ": Lean count", lc, "on", le, "elements; ", lc, "* 2^%d" % n, "=", lhs,
                      "<=" if lhs <= rhs else ">", c_brute, "* 2^%d" % le, "=", rhs,
                      "; inequality", ("holds, equal" if lhs == rhs else "holds, strict") if lhs <= rhs else "FAILS")
