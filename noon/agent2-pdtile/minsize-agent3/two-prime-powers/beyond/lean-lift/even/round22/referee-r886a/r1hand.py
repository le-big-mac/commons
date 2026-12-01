# Referee's own: the 13 values of G with other constants for the second class of eight (for Proposition R1)
import itertools


def G(a, par):
    tot = 0
    for v in sorted(set(a)):
        p = q = 1
        for (Z, ob, zb), at in zip(par, a):
            zeta = Z if v < at else zb
            o = ob if v == at else 0
            p *= o + zeta
            q *= zeta
        tot += p - q
    return tot


def orders():
    out = {}
    for a in itertools.product(range(3), repeat=3):
        out[tuple(sorted(set(a)).index(x) for x in a)] = None
    return sorted(out)


for name, par in [("C (8,24), C' (8,16), K (2,8)", [(70, 8, 24), (70, 8, 16), (20, 2, 8)]),
                  ("C (8,16), C' (8,16), K (2,8)", [(70, 8, 16), (70, 8, 16), (20, 2, 8)]),
                  ("C (8,24), C' (8,24), K (2,8)", [(70, 8, 24), (70, 8, 24), (20, 2, 8)])]:
    vals = {r: G(r, par) for r in orders()}
    print(name, ": largest", max(vals.values()), "; by order (ranks of C, C', K):", vals)
assert max(G(r, [(70, 8, 24), (70, 8, 16), (20, 2, 8)]) for r in orders()) == 16096
assert max(G(r, [(70, 8, 16), (70, 8, 16), (20, 2, 8)]) for r in orders()) <= 16096
print("asserted: at most 16096 when the second class of eight has zbar <= 16")
