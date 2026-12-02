# Referee b: (1) the author's counter (roundj/j20/cnt20.py, read-only, imported) held against mine (refb_core.py)
# on further multisets: every divisor, every signing, mask against mask.  (2) the maps x -> a*x + c.
import re, sys, math, json
import numpy as np
import refb_core as rc
sys.path.insert(0, "/home/agent3/lean/lift-check/even/roundj/j20")
import cnt20  # the author's counter

EV = "/home/agent3/lean/lift-check/even/"

def flat(path):
    return " ".join(open(path, encoding="utf-8").read().split())

def cut_list(path, head, must_follow):
    f = flat(path)
    hits = re.findall(r"\[(%s(?:, \d+){17})\]%s" % (re.escape(", ".join(str(h) for h in head)), must_follow), f)
    hs = {h for h in hits}
    assert len(hs) == 1, (path, head, len(hits))
    return [int(x) for x in hits[0].split(", ")], len(hits)

cases = []
L, k = cut_list(EV + "round20/r16a/result.final.md", (36, 36, 59), r" on Z_2835")
cases.append(("the round's brief's multiset, cut from R16a's final text (%d places with ' on Z_2835' after it)" % k, L, 2835))
f = flat(EV + "round20/t20/result.final.md")
mt = re.findall(r"\[(1647, 1647, 1656(?:, \d+){17})\]", f)
assert len(set(mt)) == 1
i = f.index("[" + mt[0] + "]")
ctx = f[max(0, i - 300): i + len(mt[0]) + 200]
print("context of the list [1647, 1647, 1656, ...] in T20's final text: ..." + ctx + "...")
mods = re.findall(r"Z_(\d+)", ctx)
print("moduli named in that context:", mods)
cases.append(("T20's Remark III multiset, cut from T20's final text", [int(x) for x in mt[0].split(", ")], 8505))
# a multiset of my own on a modulus with 11 (the author's programs never saw it): ten pairs,
# x = k mod 5, a (4,4,4,2,2,2,2) pattern mod 7, k mod 11, and (16,2,2) at level 1 of 3 with further structure mod 9
def crt(res, mods):
    n = math.prod(mods)
    x = 0
    for r, m in zip(res, mods):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n
m9 = [1, 1, 4, 4, 7, 7, 1, 4, 0, 2]
m7 = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6]
own = []
for k in range(10):
    x = crt([m9[k], k % 5, m7[k], k], [9, 5, 7, 11])
    own += [x, x]
cases.append(("a multiset of mine on Z_3465 = Z_(9*5*7*11): ten pairs", own, 3465))
rng = np.random.default_rng(2026)
cases.append(("a random multiset of mine: twenty elements of Z_945", [int(x) for x in rng.integers(0, 945, size=20)], 945))

for label, B, n in cases:
    print("==", label)
    print("   ", B, "on Z_%d" % n)
    out, masks, anybad, sum0 = rc.summary(B, n)
    ds, bm = cnt20.bad_masks(B, n)
    assert sorted(ds) == sorted(masks)
    diff = {d: int((bm[d] != masks[d]).sum()) for d in ds}
    r = cnt20.count(B, n, pieces=False)
    print("    mine:        bad %d, of sum 0 %d, outside %d, first split %s" % (out["bad"], out["sum0"], out["outside"], out["first_split"]))
    print("    the author's: bad %d, of sum 0 %d, outside %d, first split %s (level %s)" % (r["bad"], r["sum0"], r["outside"], r["split"], r["j0"]))
    print("    divisors: %d; signings on which the two masks 'bad at d' differ, summed over the divisors: %d" % (len(ds), sum(diff.values())))
    print("    signings where my floating test differs from my exact one, over all divisors:", sum(v[2] for v in out["info"].values()))
    print("    bad at d, outside sum 0, for the d with any:", {d: int((masks[d] & ~sum0).sum()) for d in ds if (masks[d] & ~sum0).any()})
    assert sum(diff.values()) == 0
    assert (out["bad"], out["sum0"], out["outside"]) == (r["bad"], r["sum0"], r["outside"])
    assert tuple(out["first_split"][0]) == tuple(r["split"]) and out["first_split"][1] == r["j0"]
print("ASSERTED: on these multisets the author's masks and mine are equal for every divisor and every signing")

# (2) the maps x -> a*x + c of Z_2835: every unit a, EVERY c
box = json.load(open("refb_box.json"))
A = np.array(sorted(box["B"]), dtype=np.int64)
T = np.array(sorted(cases[0][1]), dtype=np.int64)
n = 2835
units = [a for a in range(1, n) if math.gcd(a, n) == 1]
cs = np.arange(n, dtype=np.int64)
hits = []
tried = 0
for a in units:
    img = (a * A[None, :] + cs[:, None]) % n
    img.sort(axis=1)
    ok = (img == T[None, :]).all(axis=1)
    tried += n
    for c in np.flatnonzero(ok):
        hits.append((a, int(c)))
print("maps x -> a*x + c of Z_2835 tried: %d units a, %d values of c, %d maps; maps that carry the box's multiset onto the round's brief's multiset: %d %s" % (len(units), n, tried, len(hits), hits[:5]))
# the same test must find a map when there is one: plant one
a0, c0 = 1297 if math.gcd(1297, n) == 1 else 2, 1111
P = np.sort((a0 * A + c0) % n)
found = 0
for a in units:
    img = (a * A[None, :] + cs[:, None]) % n
    img.sort(axis=1)
    found += int((img == P[None, :]).all(axis=1).sum())
print("planted: the image of the box's multiset under x -> %d*x + %d: maps found onto it: %d (the stabiliser of the multiset has that many maps)" % (a0, c0, found))
assert found >= 1
# invariants that any such map keeps: the multiset of differences up to units is awkward; simpler: class sizes modulo 3, 9, 27, 81, 5, 7
for name, X in (("box", A), ("round's brief", T)):
    print("   ", name, {q: tuple(sorted(np.bincount(X % q, minlength=q)[np.bincount(X % q, minlength=q) > 0].tolist(), reverse=True)) for q in (3, 9, 27, 81, 5, 7, 15, 21, 35)})
assert len(hits) == 0
print("ASSERTED: no map x -> a*x + c (a a unit, every c) carries the box's multiset onto the round's brief's multiset")
