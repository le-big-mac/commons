# Referee u22b: a probe of the clauses "does not exist" of (IV) Step 2, 3 and of (V) (b): the class of ten or twelve
# laid at a higher level of 5 in the EXCLUDED structures ((2^5); (1^5),(1^5); (A) to (D)) and in structures near the
# allowed ones, beside residues modulo 7 (or 49), 11, 13 that follow the blocks of 5 (constant on a block, or all
# different on it), with a few residues changed at random.  Every multiset is counted exactly and held against the
# assertions of fam2.check (which assert the structure (6,1^4), or (E) to (H), for EVERY signing that has a minimal
# divisor divisible by 5 and is bad at no power of 5).
# usage: fam4.py SEED MAXSECONDS
import sys, time, random
import fam2 as F

# structures of the large class: list of groups; a group is (full?, sizes); digits are laid at levels 2 and 3 of 5
TEN = {"(2^5)": [[2, 2, 2, 2, 2]], "(1^5),(1^5)": [[1] * 5, [1] * 5], "(6,1^4)": [[6, 1, 1, 1, 1]], "(5,5)": [[5], [5]],
       "(4,2,2,1,1)": [[4, 2, 2, 1, 1]], "(3,3,2,1,1)": [[3, 3, 2, 1, 1]], "(5,1^4),(1)": [[5, 1, 1, 1, 1], [1]], "(4,6)": [[4], [6]],
       "(3,3,1,1,1),(1)": [[3, 3, 1, 1, 1], [1]], "(3,1^4),(3)": [[3, 1, 1, 1, 1], [3]], "(7),(3)": [[7], [3]], "(8),(2)": [[8], [2]]}
TWELVE = {"(A)": [[1] * 5, [1] * 5, [2]], "(B)": [[1] * 5, [3, 1, 1, 1, 1]], "(C)": [[2] * 5, [2]], "(D)": [[4, 2, 2, 2, 2]],
          "(E)": [[1] * 5, [7]], "(F)": [[6, 1, 1, 1, 1], [2]], "(G)": [[6, 3, 1, 1, 1]], "(H)": [[8, 1, 1, 1, 1]],
          "(5,1^4),(3)": [[5, 1, 1, 1, 1], [3]], "(3,3,3,1,1),(1)": [[3, 3, 3, 1, 1], [1]], "(7,1^4),(1)": [[7, 1, 1, 1, 1], [1]],
          "(6,6)": [[6], [6]], "(3,3,2,2,2)": [[3, 3, 2, 2, 2]], "(5,3,1,1,1),(1)": [[5, 3, 1, 1, 1], [1]], "(4,4,2,1,1)": [[4, 4, 2, 1, 1]],
          "(6,2,2,1,1)": [[6, 2, 2, 1, 1]], "(5,5,2)": [[5], [5], [2]], "(4,4,4)": [[4], [4], [4]], "(3,3,3,3)": [[3, 3, 3, 3]]}

def make(lst, struct, rnd):
    cls = F.layout(lst)
    D = cls[0]
    r5 = [0] * 22
    blocks = []
    for ci, c in enumerate(cls):
        for j in c: r5[j] = ci
    pos = 0
    for g, sizes in enumerate(struct):
        for t, sz in enumerate(sizes):
            b = D[pos:pos + sz]; pos += sz
            for j in b: r5[j] = 0 + 5 * g + 25 * t
            blocks.append(b)
    assert pos == len(D)
    for c in cls[1:]:
        # the small classes: whole, or cut into pairs at level 2
        if rnd.random() < 0.5:
            blocks.append(list(c))
        else:
            for t in range(0, len(c), 2):
                for j in c[t:t + 2]: r5[j] += 5 * (1 + t // 2)
                blocks.append(c[t:t + 2])
    res = {125: r5}
    for q in rnd.choice([[7], [49], [7, 11], [7, 13], [49, 11], [49, 13], [11, 13], [7, 11, 13], [7, 13, 11], [49, 11, 13]]):
        if q in res: continue
        rq = [0] * 22
        nxt = 1
        base = rnd.randrange(q)
        for b in blocks:
            mode = rnd.random()
            if mode < 0.45:
                r = base if rnd.random() < 0.6 else rnd.randrange(q)
                for j in b: rq[j] = r
            elif mode < 0.9:
                for j in b:
                    rq[j] = nxt % q if q != 49 else (base % 7 + 7 * (nxt % 7))
                    nxt += 1
            else:
                for j in b: rq[j] = rnd.randrange(q)
        res[q] = rq
    return res

if __name__ == "__main__":
    seed = int(sys.argv[1]); maxsec = float(sys.argv[2])
    rnd = random.Random(seed); t0 = time.time()
    while time.time() - t0 < maxsec:
        if rnd.random() < 0.45:
            lst = rnd.choice([(10, 4, 4, 2, 2), (10, 6, 2, 2, 2)]); name = rnd.choice(sorted(TEN)); struct = TEN[name]
        else:
            lst = (12, 4, 2, 2, 2); name = rnd.choice(sorted(TWELVE)); struct = TWELVE[name]
        res = make(lst, struct, rnd)
        if rnd.random() < 0.4:
            res = F.perturb(res, rnd, rnd.choice([1, 2]))
        A, n = F.crt(res)
        s = F.check(A, n)
        F.bump("built with the large class as %s" % name)
    print("MODE probe (fam4) seed %d: %.0f s; no assertion failed" % (seed, time.time() - t0))
    for k in sorted(F.STAT):
        print("  %s: %d" % (k, F.STAT[k]))
