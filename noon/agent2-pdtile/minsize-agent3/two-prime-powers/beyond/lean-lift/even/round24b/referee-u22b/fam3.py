# Referee u22b: more bases for fam2.py: (a) the heavy list at level 2 of 5 (the structures one level up);
# (b) the second kind with the power of 7 at a SECOND live level of 7 (49: Lemma F22's structure, j above l);
# then the same modes (bases, noise, climb) over these bases alone.
# usage: fam3.py MODE SEED [MAXSECONDS]
import sys, time, random
import fam2 as F

def lifted(b):
    name, res, eta = b
    q5 = [q for q in res if q % 5 == 0][0]
    res2 = {(q * 5 if q == q5 else q): ([5 * r for r in rr] if q == q5 else list(rr)) for q, rr in res.items()}
    return name + ", the list at level 2 of 5", res2, eta

def with49(b, lst, distinct):
    name, res, eta = b
    cls = F.layout(lst)
    first = [0] * 22
    p = 0
    for c in cls[1:]:
        for t in range(0, len(c), 2):
            first[c[t]] = first[c[t + 1]] = (p % 6) + 1 if distinct else 0
            p += 1
    res2 = {q: list(rr) for q, rr in res.items() if q != 7}
    res2[49] = [first[j] + 7 * res[7][j] if first[j] == 0 else first[j] for j in range(22)]
    return name + ", the power of 7 at level 2 (49), pairs %s" % ("in six classes modulo 7" if distinct else "with the class"), res2, eta


def tpp_base(rnd, opt):
    lst = (12, 4, 2, 2, 2)
    cls = F.layout(lst)
    r5 = [0] * 22; r7 = [0] * 22
    for ci, c in enumerate(cls):
        for j in c: r5[j] = ci
    for t, j in enumerate(cls[0]): r7[j] = 1 + t // 2
    if opt == "half":
        r7[cls[1][2]] = r7[cls[1][3]] = 3
    res = {5: r5, 7: r7}
    if opt == "25":
        res = {25: [r + 5 * rnd.randrange(2) for r in r5], 7: r7}
    if opt in ("11", "13"):
        q = int(opt)
        perm = list(range(22)); rnd.shuffle(perm)
        big = 22 - (q - 1)
        rq = [0] * 22
        for t, j in enumerate(perm[big:]): rq[j] = t + 1
        res[q] = rq
    return "(12, 4, 2, 2, 2), Fact T'' placed (the twelve and the pairs as (2^7) at 7), option %s" % opt, res, None

def new_bases(rnd):
    out = []
    for lst, kinds in (((10, 4, 4, 2, 2), ("six",)), ((10, 6, 2, 2, 2), ("six",)), ((12, 4, 2, 2, 2), ("G", "H", "F", "E"))):
        for kind in kinds:
            b = F.base(lst, kind, rnd, "K", "none")
            if kind in ("six", "G", "H"):
                out.append(lifted(b))
                out.append(lifted(F.base(lst, kind, rnd, "R", "T")))
                out.append(lifted(F.base_first(lst, kind, rnd, True)))
            out.append(with49(b, lst, True))
            out.append(with49(b, lst, False))
            name, res, eta = with49(b, lst, True)
            # the 17 structure beside it: the six = six elements at random, or the six of T
            for opt in ("rand", "D"):
                D = F.layout(lst)[0]
                six = rnd.sample(range(22), 6) if opt == "rand" else D[:6]
                r17 = [0] * 22; t = 1
                for j in range(22):
                    if j not in six:
                        r17[j] = t; t += 1
                res3 = dict(res); res3[17] = r17
                out.append((name + ", 17 option " + opt, res3, eta))
    for opt in ("plain", "half", "25", "11", "13"):
        out.append(tpp_base(rnd, opt))
    return out

if __name__ == "__main__":
    mode = sys.argv[1]; seed = int(sys.argv[2]); maxsec = float(sys.argv[3]) if len(sys.argv) > 3 else 150.0
    rnd = random.Random(seed)
    t0 = time.time()
    bases = new_bases(rnd)
    if mode == "bases":
        for name, res, eta in bases:
            A, n = F.crt(res)
            s = F.check(A, n)
            print(F.line(name, A, n, s))
    elif mode == "noise":
        while time.time() - t0 < maxsec:
            name, res, eta = rnd.choice(bases)
            res2 = F.perturb(res, rnd, rnd.choice([1, 1, 2, 3]))
            A, n = F.crt(res2)
            s = F.check(A, n)
    elif mode == "climb":
        while time.time() - t0 < maxsec:
            name, res, eta = rnd.choice(bases)
            A, n = F.crt(res); s = F.check(A, n); cur = s["exc"]
            for step in range(25):
                res2 = F.perturb(res, rnd, 1)
                A, n = F.crt(res2); s2 = F.check(A, n)
                if s2["list5"] in F.LISTS and s2["list5"][0] >= 10 and s2["exc"] >= cur:
                    res, cur = res2, s2["exc"]
                if time.time() - t0 > maxsec:
                    break
    print("MODE %s (fam3) seed %d: %.0f s; no assertion failed" % (mode, seed, time.time() - t0))
    for k in sorted(F.STAT):
        print("  %s: %d" % (k, F.STAT[k]))
