# Referee, second look: my count formula with the prime 3 against the row of cnt(N) printed in root/one (line 170),
# and the example for the other direction of the two events (every residue modulo 25 twice, all signs +).
import re
PR = [p for p in range(3, 100) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
def J(q, g):
    return 0 if g < 1 else 1 + (g - 1) // (q - 1)
def F(P, g):
    if g < 1:
        return 0
    v = J(P, g)
    for q in PR:
        if q >= P:
            break
        v *= 1 + J(q, g)
    return v
def cnt(N):
    return sum(F(P, N - P + 1) - F(P, N - P) for P in PR if P <= N)
row = [l for l in open('/home/agent3/lean/lift-check/even/root/one/result.md') if l.startswith('| cnt(N) |')]
assert len(row) == 1
vals = [int(x) for x in row[0].strip().strip('|').split('|')[1:]]
mine = [cnt(N) for N in range(3, 3 + 2 * len(vals), 2)]
print('root/one, the row of cnt(N):', vals, '; my formula with 3 for N = 3, 5, ...:', mine, '; equal:', vals == mine)
# all signs + on two copies of Z_25: S(X) = 2 (1 + X + ... + X^24), zero at the primitive 25th and 5th roots of unity, 50 at 1
import cmath
for d in (25, 5, 1):
    z = cmath.exp(2j * cmath.pi / d)
    print('   two copies of Z_25, all signs +: |S| at a primitive root of order %d = %.3e' % (d, abs(sum(2 * z ** b for b in range(25)))))
