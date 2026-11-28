"""order4.py -- two disjoint edges 0-1, 2-3: for each of the 24 orders of the four maximal independent sets, is there a
pair (T, T') with T new at step j, T' in an earlier set, T u T' independent and T' not inside U_j ?  (Then Proposition U5's
lower bound misses the coincidences between T and T', which contain no edge.)"""
import itertools
edges = {(0, 1), (2, 3)}
ind = [frozenset(S) for k in range(5) for S in itertools.combinations(range(4), k) if not any((a, b) in edges for a, b in itertools.combinations(S, 2))]
mx = [S for S in ind if not any(S < T for T in ind)]
good = 0
for order in itertools.permutations(mx):
    missed = []
    for j, U in enumerate(order):
        for T in ind:
            if not T <= U or any(T <= order[i] for i in range(j)): continue
            for T2 in ind:
                if any(T2 <= order[i] for i in range(j)) and not T2 <= U and (T | T2) in ind: missed.append((sorted(T), sorted(T2)))
    if not missed: good += 1
print("maximal independent sets:", [sorted(U) for U in mx], "; orders:", 24, "; orders without a missed independent pair:", good)
