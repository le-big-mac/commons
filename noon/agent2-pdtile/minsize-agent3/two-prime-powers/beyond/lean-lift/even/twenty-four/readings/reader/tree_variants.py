# Point 6, a probe: the table's multiset of twenty-four with TWO (or three) classes parting at one level of 3.
# The residues modulo 5, 7 and 11 stay; in the residue modulo 243 the digits of a class are exchanged so that its
# parting moves to an earlier level, where another class parts already.  Exact counts (cyc_count.py) on Z_93555.
import json
import cyc_count as cc
rec = json.load(open("/home/agent3/lean/lift-check/even/twenty-four/final24.json"))
N = 93555; P = rec["24"]["pairs"]
def digits(b): return [(b // 3 ** k) % 3 for k in range(5)]
def build(dg, b):
    r = sum(d * 3 ** k for k, d in enumerate(dg))
    for x in range(r, N, 243):
        if x % 385 == b % 385: return x
def level_of_parting(cls):
    # the first digit index (0-based) at which the pairs of cls differ
    for k in range(5):
        if len({digits(b)[k] for b in cls}) > 1: return k
    return None
def classes_at(Ps, depth):
    c = {}
    for b in Ps: c.setdefault(b % 3 ** depth, []).append(b)
    return list(c.values())
def describe(Ps):
    out = []
    for j in range(1, 6):
        par = [sorted((2 * len([b for b in c if (b // 3 ** (j - 1)) % 3 == d]) for d in range(3)), reverse=True) for c in classes_at(Ps, j - 1) if len({(b // 3 ** (j - 1)) % 3 for b in c}) > 1]
        out.append(f"level {j}: {par}")
    return "; ".join(out)
def cnt(Ps):
    residues, mu = cc.from_elements([b for b in Ps for _ in (0, 1)], N)
    first, *_ = cc.count(N, residues, mu, verbose=False)
    return sum(first.values()), first
c0, f0 = cnt(P)
print(f"VARIANT the table's multiset: {c0}; {describe(P)}")
# the classes that part at levels 3, 4, 5 (0-based digit 2, 3, 4)
big = max(classes_at(P, 1), key=len)                      # the class of twenty
subs = classes_at(big, 2)                                 # (8, 6, 6) as pairs: 4, 3, 3
lev = {level_of_parting(s): s for s in subs}
assert sorted(lev) == [2, 3, 4], sorted(lev)
def move(Ps, cls, frm, to):
    new = []
    for b in Ps:
        if b in cls:
            d = digits(b); d[frm], d[to] = d[to], d[frm]; new.append(build(d, b))
        else: new.append(b)
    return new
variants = {
    "the two sixes part together at level 4": move(P, lev[4], 4, 3),
    "the eight and one six part together at level 3": move(P, lev[3], 3, 2),
    "the eight and the other six part together at level 3": move(P, lev[4], 4, 2),
    "the eight and both sixes part together at level 3": move(move(P, lev[3], 3, 2), lev[4], 4, 2),
}
for name, Q in variants.items():
    c, f = cnt(Q)
    p3 = sum(v for d, v in f.items() if d > 1 and set(cc.factor(d)) == {3})
    print(f"VARIANT {name}: {c} ({c - c0:+d}); the part first bad at a power of 3: {p3} (the table's {sum(v for d, v in f0.items() if d > 1 and set(cc.factor(d)) == {3})}); {describe(Q)}")
