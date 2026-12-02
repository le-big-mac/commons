# Referee: for a class of ten with first split (6,2,2) (and (4,4,2)) at level 1 on Z_15: the number of signings bad at 15 and not at 5,
# over every structure of residues modulo 5 (a multiset for each class), from the definition (refpi.bad_at).
import itertools, sys
from refpi import bad_at
def run(split):
    best = (-1, None); const = None; cnt = 0; bestfit = (-1, None)
    cls = [itertools.combinations_with_replacement(range(5), c) for c in split]
    for a in itertools.combinations_with_replacement(range(5), split[0]):
        for b in itertools.combinations_with_replacement(range(5), split[1]):
            for c in itertools.combinations_with_replacement(range(5), split[2]):
                cnt += 1
                X = [(6 * r) % 15 for r in a] + [(6 * r + 10) % 15 for r in b] + [(6 * r + 5) % 15 for r in c]
                # 6r = r mod 5 and 0 mod 3; +10 = 1 mod 3, 0 mod 5; +5 = 2 mod 3, 0 mod 5
                t = int((bad_at(X, 15) & ~bad_at(X, 5)).sum())
                if t > best[0]: best = (t, (a, b, c))
                if set(a) | set(b) | set(c) == {0}: const = t
                sizes = sorted([sum(1 for x in a + b + c if x == r) for r in range(5)], reverse=True)
                if all(s <= m for s, m in zip(sizes, (4, 4, 2, 2, 2))) and t > bestfit[0]: bestfit = (t, (a, b, c))
    print(f"first split {split}: {cnt} structures; the largest number of signings bad at 15 and not at 5: {best[0]} at {best[1]}; with all residues equal: {const}; with at most (4,4,2,2,2) elements in the classes modulo 5: {bestfit[0]} at {bestfit[1]}", flush=True)
for sp in [(6, 2, 2), (4, 4, 2)]:
    if len(sys.argv) > 1 and sys.argv[1] == "one" and sp != (6, 2, 2): continue
    run(sp)
