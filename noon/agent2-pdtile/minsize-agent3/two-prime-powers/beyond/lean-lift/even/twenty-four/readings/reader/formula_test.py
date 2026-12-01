# Try to break "What the powers of 3 give": random multisets on Z_{3^J} in which at most one class parts at each level
# (any sizes, odd too, partings in two and in three, levels at which nothing parts), the exact count of the signings
# outside "sum 0" by the least power of 3 at which they are bad (cyc_count.py), against  E(a,b,c) * prod C(s, s/2)
# level by level (a binomial coefficient with a lower entry that is not a whole number read as 0).
import sys, random, math
import cyc_count as cc
from tree_dp import E, C0

def make(m, J, rng, pairs):
    # classes: list of lists of element indices; residue digits built level by level
    k = m // 2 if pairs else m
    res = [0] * k
    classes = [list(range(k))]
    levels = []
    for j in range(1, J + 1):
        cand = [c for c in classes if len(c) >= 2]
        part = None
        if cand and rng.random() < 0.85:
            part = rng.choice(cand)
        new = []
        info = None
        for c in classes:
            if c is part:
                nparts = 3 if (len(c) >= 3 and rng.random() < 0.8) else 2
                digs = rng.sample([0, 1, 2], nparts)
                # each element a digit, every chosen digit used at least once
                while True:
                    assign = [rng.choice(digs) for _ in c]
                    if len(set(assign)) == nparts:
                        break
                subs = {}
                for e, dg in zip(c, assign):
                    res[e] += dg * 3 ** (j - 1)
                    subs.setdefault(dg, []).append(e)
                new += list(subs.values())
                info = [len(v) for v in subs.values()]
            else:
                dg = rng.randrange(3)
                for e in c:
                    res[e] += dg * 3 ** (j - 1)
                new.append(c)
        mult = 2 if pairs else 1
        others = [mult * len(c) for c in classes if c is not part]
        if info is not None:
            sizes = sorted([mult * x for x in info], reverse=True) + [0] * (3 - len(info))
            levels.append((j, tuple(sizes), others))
        else:
            levels.append((j, None, others))
        classes = new
    elems = []
    for r in res:
        elems += [r] * (2 if pairs else 1)
    return elems, levels

def formula(levels):
    out = {}
    for j, sp, others in levels:
        if sp is None:
            continue
        v = E(*sp)
        for s in others:
            v *= C0(s)
        if v:
            out[3 ** j] = v
    return out

rng = random.Random(int(sys.argv[1]))
ntests = int(sys.argv[2])
bad = 0
nonzero = 0
tot_levels = 0
kinds = {"pairs": 0, "general even": 0, "general odd": 0}
for it in range(ntests):
    pairs = rng.random() < 0.35
    if pairs:
        m = 2 * rng.randint(3, 11)
    else:
        m = rng.randint(3, 15)
    J = rng.randint(1, 5)
    elems, levels = make(m, J, rng, pairs)
    n = 3 ** J
    residues, mu = cc.from_elements(elems, n)
    first, ranks, least, divs, strides = cc.count(n, residues, mu, verbose=False)
    exact = {d: v for d, v in first.items() if d > 1}
    f = formula(levels)
    kinds["pairs" if pairs else ("general even" if m % 2 == 0 else "general odd")] += 1
    tot_levels += len(f)
    if f:
        nonzero += 1
    if exact != f:
        bad += 1
        print("MISMATCH", m, J, sorted(elems), levels, "exact", exact, "formula", f)
print(f"FORMULATEST seed {sys.argv[1]}: multisets {ntests} ({kinds}), with a non-zero part {nonzero}, non-zero levels in all {tot_levels}, mismatches {bad}")
