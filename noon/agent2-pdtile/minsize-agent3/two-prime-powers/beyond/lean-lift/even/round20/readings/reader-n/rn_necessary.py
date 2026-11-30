# Every multiset with 219190 that the coordinator's free searches printed (a20-free-*.out): recount, and hold the box's necessary
# conditions against it (first split (16,2,2); one full group (4,4,4,4,4) at a level of 5; the class of sixteen parts as (6,6,4);
# the two classes of two together are one class of four modulo the power of 7 and one class modulo the power of 5).
import re, glob, collections
import numpy as np
from rn_core import bad_set

rng = np.random.default_rng(55)
seen = {}
for f in sorted(glob.glob("/home/agent3/lean/lift-check/even/twenty/a20-free-*.out")):
    n = int(re.search(r"free-(\d+)\.out", f).group(1))
    for l in open(f, encoding="utf-8"):
        for m in re.finditer(r"2191\d\d[^\[]*\[([\d, ]+)\]", l):
            B = tuple(sorted(int(x) for x in m.group(1).split(",")))
            if len(B) == 20:
                seen[(n, B)] = f.split("/")[-1]
print("distinct multisets of twenty printed with a count from 219100 up in the free runs:", len(seen))


def classes(B, q):
    c = collections.defaultdict(list)
    for b in B:
        c[b % q].append(b)
    return list(c.values())


def full_level(B, p, n):
    """the level i with B in one class modulo p^(i-1) and more than one modulo p^i; None if none"""
    i = 1
    while n % p ** i == 0:
        if len(classes(B, p ** i)) > 1:
            return i
        i += 1
    return None


tally = collections.Counter()
for (n, B), src in sorted(seen.items()):
    bad, per = bad_set(list(B), n, rng)
    cnt = int(bad.sum())
    j = full_level(B, 3, n)
    cl3 = sorted(classes(B, 3 ** j), key=len, reverse=True) if j else [list(B)]
    split = tuple(len(c) for c in cl3)
    res = {"count": cnt, "split": split}
    if cnt == 219190 and split == (16, 2, 2):
        C, P, P2 = cl3
        small = sorted(P + P2)
        i5 = full_level(B, 5, n)
        c5 = classes(B, 5 ** i5)
        res["5"] = tuple(sorted((len(c) for c in c5), reverse=True))
        res["small is a class mod 5^i"] = any(sorted(c) == small for c in c5)
        jc = full_level(C, 3, n)
        res["C parts as"] = tuple(sorted((len(c) for c in classes(C, 3 ** jc)), reverse=True))
        i7 = full_level(B, 7, n)
        c7 = classes(B, 7 ** i7)
        res["7"] = tuple(sorted((len(c) for c in c7), reverse=True))
        res["small is a class mod 7^l"] = any(sorted(c) == small for c in c7)
        res["multiplicities"] = tuple(sorted(collections.Counter(B).values(), reverse=True))
    key = tuple(sorted((k, str(v)) for k, v in res.items()))
    tally[(n, key)] += 1
for (n, key), v in sorted(tally.items(), key=lambda kv: (kv[0][0], -kv[1])):
    print("Z_%d: %d multisets:" % (n, v), dict(key))
