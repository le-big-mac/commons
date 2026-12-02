# Referee u22b, second look: the structures of a class of fourteen at a higher level of 5 that pass the local rules of
# the proof of Statement 7 (b2), (b3), enumerated; those that can carry a signing not bad at the pure power are the ones
# with a "special" part: in a full group with a single element a size 6, 8 or 10; outside the full groups a size 7 or 9;
# or a full group without a single element that has an odd size.
import itertools
def parts(n, allowed):
    out = []
    def rec(rest, mx, cur):
        if rest == 0:
            out.append(tuple(cur)); return
        for p in sorted(allowed, reverse=True):
            if p <= mx and p <= rest:
                rec(rest - p, p, cur + [p])
    rec(n, n, [])
    return out
def structures(N):
    res = set()
    FG = []
    for tot in range(5, N + 1):
        for p in parts(tot, list(range(1, tot + 1))):
            if len(p) != 5: continue
            if 1 in p:
                if all(s not in (2, 4) for s in p): FG.append(p)
            else:
                if all((a + b) % 2 == 0 or a + b >= 7 for a, b in itertools.combinations(p, 2)): FG.append(p)
    def rec(rest, start, cur):
        for p in parts(rest, [s for s in range(2, rest + 1) if s not in (3, 5)]):
            res.add((tuple(cur), p))
        for t in range(start, len(FG)):
            if sum(FG[t]) <= rest:
                rec(rest - sum(FG[t]), t, cur + [FG[t]])
    rec(N, 0, [])
    return sorted(r for r in res if r[0])
S = structures(14)
special = []
for full, rest in S:
    sp = any((1 in g and any(s in (6, 8, 10, 12) for s in g)) or (1 not in g and any(s % 2 for s in g)) for g in full) or any(u in (7, 9, 11, 13) for u in rest)
    if sp: special.append((full, rest))
print("class of 14: structures with a full group that pass the local rules:", len(S), "; of them with a special part:", len(special))
for full, rest in special:
    print("   full groups", full, "; other subclasses", rest)
