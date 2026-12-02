# Referee z20a, second look: "C misses a class modulo 5 and a class modulo 7" does not give 31848 on a modulus with 49.
# Fact 8 (a) with its residues modulo 7 moved one level up: every element 0 modulo 7, the old residue modulo 7 as the second digit (Z_99225 = Z_(3^4 5^2 7^2)):
# shape (A) of Proposition 5+ at the level l = 2; C lies in ONE class modulo 7.  Expected before the run: |Z(C)| = 31850, two signings with least witness divisor 147.
# Second multiset: shape (B) at l = 2 laid on the same C (two classes modulo 7): expected 31850 as well.
import numpy as np
import zdef, parts
from gen import crt
rng = np.random.default_rng(49)
A = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
C1 = [crt([a % 2025, 7 * (a % 7)], [2025, 49]) for a in A]
K = {r: [a for a in A if a % 3 == r] for r in range(3)}
k8 = [r for r in K if len(K[r]) == 8][0]; sixes = [r for r in K if len(K[r]) == 6]
r49 = {}
slots = [0 + 7 * d for d in range(7)] + [1 + 7 * d for d in range(7)]       # two classes modulo 7, seven classes modulo 49 in each
used = list(slots)
C2 = []
i8 = 0; i6 = {sixes[0]: 0, sixes[1]: 0}
s8 = slots[:3] + slots[7:12]; s6 = [s for s in slots if s not in s8]
for a in A:
    if a % 3 == k8:
        C2.append(crt([a % 2025, s8[i8]], [2025, 49])); i8 += 1
    else:
        C2.append(crt([a % 2025, s6[i6[a % 3]]], [2025, 49])); i6[a % 3] += 1
for name, C in (("Fact 8 (a) with its residues modulo 7 one level up (shape (A), l = 2)", C1), ("Fact 8 (a) modulo 2025 with shape (B) at l = 2", C2)):
    line, P = zdef.report(name, C, 99225, rng); res = parts.parts3(C, 99225, P)
    cl = lambda p: sorted([sum(1 for b in C if b % p == c) for c in set(b % p for b in C)], reverse=True)
    print(line); print("   %s; classes modulo 5: %s; modulo 7: %s (of 7); modulo 49: %s; %s" % (sorted(C), cl(5), cl(7), cl(49), parts.line3(res)), flush=True)
