# Referee z20a: the eight numbers of Proposition 5, recomputed by a program of my own from the proof's words (not from iitab.py),
# and E(k1,k2,k3); also, as a second bound, the same count with the further fact that a signing of the kind E of FOURTEEN elements
# is fourteen equal signs (so its two class sums are +-(k_s, -k_t)).
from math import comb
from itertools import permutations

SIG = {14: (14, -14), 16: (14, -14, 4, -4), 18: (14, -14, 4, -4, 18, -18, 6, -6)}
EPS = {14: 2, 16: 8, 18: 32}
ROWS = [(16, 2, 2), (14, 4, 2), (12, 6, 2), (12, 4, 4), (10, 8, 2), (10, 6, 4), (8, 8, 4), (8, 6, 6)]


def sig(n):
    return SIG.get(n, ())


def triples(k):
    out = []
    for a in range(-k[0], k[0] + 1, 2):
        for b in range(-k[1], k[1] + 1, 2):
            for c in range(-k[2], k[2] + 1, 2):
                t = (a, b, c)
                if a == b == c or a + b + c == 0:
                    continue
                if all((t[s] - t[u]) in (0, 10, -10) or (t[s] - t[u]) in sig(k[s] + k[u]) for s, u in ((0, 1), (0, 2), (1, 2))):
                    out.append(t)
    return out


def bound(k, sharp14=False):
    T = triples(k)
    best = None
    for order in permutations(((0, 1), (0, 2), (1, 2))):
        total = 0
        for pos, (s, u) in enumerate(order):
            r = 3 - s - u
            n = k[s] + k[u]
            tab = {}
            for t in T:
                if (t[s] - t[u]) not in sig(n):
                    continue
                if any((t[s2] - t[u2]) in sig(k[s2] + k[u2]) for s2, u2 in order[:pos]):
                    continue
                if sharp14 and n == 14 and abs(t[s]) != k[s]:
                    continue
                tab[(t[s], t[u])] = tab.get((t[s], t[u]), 0) + comb(k[r], (k[r] + t[r]) // 2)
            total += EPS.get(n, 0) * max(tab.values(), default=0)
        best = total if best is None else min(best, total)
    return best


def E(k):
    return sum(comb(k[0], (k[0] + u) // 2) * comb(k[1], (k[1] + u) // 2) * comb(k[2], (k[2] + u) // 2) for u in range(-min(k), min(k) + 1, 2) if u != 0)


if __name__ == '__main__':
    for k in ROWS:
        print(k, "E =", E(k), "; II =", bound(k), "; with 'fourteen equal signs' used for the sums:", bound(k, True), "; feasible triples:", len(triples(k)))
    print("the eight numbers:", [bound(k) for k in ROWS])
    k = (6, 6, 4)
    print("(6,6,4): feasible triples:", triples(k), "; II =", bound(k))
