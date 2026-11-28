"""Referee: a SAMPLE of the full list for S_7 (the text has it in two groups): random configurations of S_7 (types; graph on the good
primes), the rule's bound by my Lister, compared with G(S_7).  usage: rnum7s.py seconds seed"""
import sys, time, random, itertools
from rnum import Lister, G
S7 = (5, 7, 11, 13, 17, 19, 23); L = Lister(S7); g7 = G(S7)
secs, seed = float(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); n = 0; below = 0; least = None; eq = 0; kinds = {}
while time.time() - t0 < secs:
    mode = rng.random()
    if mode < 0.5: tt = ["good"] * 7
    else: tt = [rng.choice(["good", "good", "good", "ns", "3"]) for _ in S7]
    if mode < 0.25: tt = ["good"] * 7
    types = dict(zip(S7, tt)); good = [q for q in S7 if types[q] == "good"]
    pe = rng.choice([0.03, 0.08, 0.2, 0.5])
    pairs = [frozenset(p) for p in itertools.combinations(good, 2)]
    if mode < 0.25:      # few edges, weighted to the large primes
        edges = frozenset(p for p in pairs if rng.random() < (0.5 if min(p) >= 13 else 0.03))
    else: edges = frozenset(p for p in pairs if rng.random() < pe)
    b, Sp = L.bound(types, edges); n += 1
    perfect = len(good) == 7 and not edges
    if b < g7: below += 1; print("BELOW G(S_7):", types, sorted(map(sorted, edges)), float(b), flush=True)
    if b == g7: eq += 1; assert perfect
    if not perfect and (least is None or b < least[0]): least = (b, tt, sorted(tuple(sorted(e)) for e in edges), Sp)
    k = (len(good), len(edges)); kinds[k] = kinds.get(k, 0) + 1
print("random configurations of S_7:", n, "; below G(S_7):", below, "; equal (the perfect one):", eq)
print("least among the others:", float(least[0]), "minus G(S_7):", float(least[0] - g7), "at", least[1], least[2], "S' =", least[3])
print("by (number of good primes, number of edges):", sorted(kinds.items()))
