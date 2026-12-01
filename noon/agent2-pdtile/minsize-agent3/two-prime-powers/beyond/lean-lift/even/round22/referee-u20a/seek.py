# Referee: a search for ONE signing of twenty elements that is bad at two chosen divisors e1, e2 and at no proper
# divisor of them (annealing over the residues; a hit is checked exactly at every divisor of the modulus).
# A search that finds nothing proves nothing; the two control pairs ({55, 91}, {65, 77}) show what it can find.
# usage: seek.py SEED SECONDS
import sys, time, random, cmath, math
from collections import Counter
from rcount import divisors, factor, vanish

TARGETS = [  # (name, modulus, e1, e2, numbers of minus signs to try)
    ("control {55, 91}", 5005, 55, 91, [7]),
    ("control {65, 77}", 5005, 65, 77, [1]),
    ("delta {5*7, 25*11}", 1925, 35, 275, [8, 7, 2]),
    ("delta {25*7, 5*11}", 1925, 175, 55, [8, 7, 2]),
    ("delta {5*7, 25*13}", 2275, 35, 325, [6, 1]),
    ("delta {25*7, 5*13}", 2275, 175, 65, [6, 1]),
]

def exactM(B, sg, n):
    D = []
    for d in divisors(n):
        if d == 1: continue
        f = {}
        for b, e in zip(B, sg): f[b % d] = f.get(b % d, 0) + e
        if vanish(f, d, factor(d)): D.append(d)
    M = [d for d in D if not any(e != d and d % e == 0 for e in D)]
    return D, M

def run(rnd, n, e1, e2, kminus, steps):
    sg = [1] * (20 - kminus) + [-1] * kminus
    comps = [p**k for p, k in factor(n)]
    forbid = sorted({d for e in (e1, e2) for d in divisors(e) if 1 < d < e})
    es = [e1, e2] + forbid
    tabs = [[cmath.exp(2j * math.pi * r / e) for r in range(e)] for e in es]
    B = [rnd.randrange(n) for _ in range(20)]
    F = [sum(s * t[b % e] for b, s in zip(B, sg)) for e, t in zip(es, tabs)]
    def energy(F):
        E = abs(F[0])**2 + abs(F[1])**2
        for x in F[2:]:
            a = abs(x)**2
            if a < 1: E += 0.7 * (1 - a)
        return E
    E = energy(F); T0, T1 = 2.0, 0.03
    for st in range(steps):
        T = T0 * (T1 / T0)**(st / steps)
        i = rnd.randrange(20); q = rnd.choice(comps)
        if rnd.random() < 0.5:
            j = rnd.randrange(20); nb = (B[i] + ((B[j] - B[i]) % q) * (n // q) * pow(n // q, -1, q)) % n   # copy the residue of j modulo q
        else:
            nb = (B[i] + rnd.randrange(1, q) * (n // q)) % n
        if nb == B[i]: continue
        F2 = [x + sg[i] * (t[nb % e] - t[B[i] % e]) for x, e, t in zip(F, es, tabs)]
        E2 = energy(F2)
        if E2 <= E or rnd.random() < math.exp((E - E2) / T):
            B[i] = nb; F = F2; E = E2
            if E < 1e-9: break
    return E, B, sg

if __name__ == "__main__":
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
    hits = Counter(); runs = Counter(); shown = set()
    while time.time() - t0 < secs:
        name, n, e1, e2, ks = TARGETS[sum(runs.values()) % len(TARGETS)]
        k = rnd.choice(ks)
        E, B, sg = run(rnd, n, e1, e2, k, 120000)
        runs[name] += 1
        if E < 1e-6:
            D, M = exactM(B, sg, n)
            key = (name, tuple(sorted(M)), sum(sg))
            hits[key] += 1
            if key not in shown:
                shown.add(key); print("hit:", key, "D =", D, "B =", sorted(B), "minus signs:", k, flush=True)
    print("seed", seed, "runs by target:", dict(runs))
    for key, v in sorted(hits.items()): print("  energy 0 reached:", key, v)
