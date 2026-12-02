# Referee u22b: (1) the structures of a class of ten and of twelve at a higher level of 5, enumerated from the local
# rules that the proofs of (IV) Step 2 and (V) (b) use; (2) U20's twenty elements, and "an element added twice".
import itertools, random
import uc2 as uc

def parts(n, allowed, maxparts=None, least=None):
    """partitions of n into parts from allowed (non-increasing lists)"""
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
    """all ways to lay N elements into groups at one level of 5, a group being FULL (five occupied subclasses) or not,
    under the rules: (i) a full group with a single element has the other sizes in {3, 5, 6, 7, 8, ...} minus {2, 4}
    (2: three elements; 4: five elements, (D7));  (ii) a full group without a single element: every two sizes a, b have
    a + b not in {5} and not odd below 7 ((D7): a signing of a + b <= 7 elements has sum 0 or seven equal signs);
    (iii) a subclass of a group that is not full has a size not in {1, 3, 5}.  Returns the set of structures as
    (sorted full groups, sorted sizes of the other subclasses)."""
    res = set()
    single_ok = [s for s in range(1, N + 1) if s not in (2, 4)]
    def full_groups(maxsum):
        out = []
        for tot in range(5, maxsum + 1):
            for p in parts(tot, list(range(1, tot + 1))):
                if len(p) != 5: continue
                if 1 in p:
                    if all(s in single_ok for s in p): out.append(p)
                else:
                    if all((a + b) % 2 == 0 or a + b >= 7 for a, b in itertools.combinations(p, 2)): out.append(p)
        return out
    FG = full_groups(N)
    def rec(rest, start, cur):
        # the rest in subclasses of groups that are not full
        for p in parts(rest, [s for s in range(2, rest + 1) if s not in (3, 5)]):
            res.add((tuple(cur), p))
        for t in range(start, len(FG)):
            g = FG[t]
            if sum(g) <= rest:
                rec(rest - sum(g), t, cur + [g])
    rec(N, 0, [])
    return {r for r in res if r[0]}      # at least one full group (the level is live inside the class)

for N in (10, 12):
    S = sorted(structures(N))
    print("class of %d: structures with a full group that pass the local rules: %d" % (N, len(S)))
    for s in S:
        print("   full groups", s[0], "; other subclasses", s[1])

# (2)
A20 = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]
s = uc.summary(A20, 5005)
print("U20's twenty elements on Z_5005: |N'| = %d, |Exc| = %d, pairs: %s" % (s["nprime"], s["exc"], sorted(s["pairs"].items())))
assert s["exc"] == 12
rnd = random.Random(5)
vals = {}
cands = sorted(set(A20)) + [0, 1, 5, 7, 11, 13, 35, 55, 65, 77, 91, 143, 385, 455, 715, 1001] + [rnd.randrange(5005) for _ in range(30)]
for b in cands:
    s2 = uc.summary(A20 + [b, b], 5005)
    assert s2["exc"] >= 2 * s["exc"], b
    vals[s2["exc"]] = vals.get(s2["exc"], 0) + 1
print("the twenty with an element b added twice, %d values of b: |Exc| at least 24 every time (asserted); values of |Exc|: number of b: %s" % (len(cands), sorted(vals.items())))
