# Referee u22a: the two signings of the planned double, straight from the definition (complex sums, floating point).
import cmath, math
A595 = [35, 49, 56, 63, 70, 77, 84, 85, 91, 98, 105, 112, 126, 133, 136, 140, 147, 153, 161, 170, 187, 221]
P = [85, 49]
Pp = [525, 204]
C = [a for a in A595 if a not in P]
lift3 = lambda r, c: (r * 3 * pow(3, -1, 595) + c * 595 * pow(595, -1, 3)) % 1785
B = [lift3(r, 0) for r in C] + [lift3(r, 1) for r in P] + [lift3(r, 2) for r in Pp]
eta = {a: (1 if a % 7 == 0 else -1) for a in A595}          # eta_17: + on the sixteen, - on the six
e1 = [eta[a] for a in C] + [-eta[P[0]], -eta[P[1]]] + [-eta[P[0]], -eta[P[1]]]
e2 = [eta[a] for a in C] + [-eta[P[0]], -eta[P[1]]] + [eta[P[0]], eta[P[1]]]
print('B =', B, 'on Z_1785 (C twenty elements = 0 modulo 3, P = 1, P\' = 2)')
for name, e in (('eps_1', e1), ('eps_2', e2)):
    bad = []
    for d in range(1, 1786):
        if 1785 % d == 0:
            z = sum(s * cmath.exp(2j * math.pi * (b % d) / d) for s, b in zip(e, B))
            if abs(z) < 1e-9:
                bad.append(d)
    print(name, ': sum', sum(e), '; sums on C, P, P\':', sum(e[:20]), sum(e[20:22]), sum(e[22:]), '; bad exactly at', bad,
          '; restriction to C with the signs on P negated is eta_17:', e[:20] + [-e[20], -e[21]] == [eta[a] for a in C + P])
