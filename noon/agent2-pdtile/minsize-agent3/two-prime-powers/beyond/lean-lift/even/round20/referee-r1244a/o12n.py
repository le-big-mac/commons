# Referee's neighbourhood search for a class of twelve with MORE than 146 signings in O*: plateau walks that start at
# lifts of classes with 146 (T12's on Z_45, with (4,2,2,2,2) at 5; the referee's on Z_45, with (3,3,2,2,2) at 5; the
# built S1 to S5 of struct146.json on Z_315 and Z_225) and of T12's class with 144, to Z_(n0 * m); moves: one component
# (a 3-adic digit above the split level, or the residue at another prime power) of one element or of all elements equal
# to it; a move is taken if |O*| does not drop.  Every multiset met is held against the two columns of its row (o12.ROW)
# and against 146; above them: VIOLATION.     usage: o12n.py SEED SECONDS
import sys, time, random, json, os
import rf_lib as L
import o12

SEEDS = [(45, [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]), (45, [2, 5, 5, 13, 18, 22, 26, 26, 27, 29, 29, 38]),
         (45, [5, 5, 9, 9, 11, 11, 13, 13, 17, 17, 20, 20])]
if os.path.exists('struct146.json'):
    for name, (n0, X) in sorted(json.load(open('struct146.json')).items()):
        SEEDS.append((n0, X))


def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    met = 0
    viol = 0
    top = {}
    pat = {}
    mods = {}
    best = (0, None)
    starts = {}
    while time.time() - t0 < secs:
        si = rng.randrange(len(SEEDS))
        n0, X = SEEDS[si]
        m = rng.choice([1, 1, 3, 3, 9, 5, 7, 7, 11, 13, 21, 35, 49])
        n = n0 * m
        if n > 20000:
            continue
        k = L.v3(n)
        qs = [p ** e for p, e in sorted(L.factor(n).items()) if p != 3]
        units = []
        for x in sorted(set(X)):
            x2 = x + n0 * (rng.randrange(m) if rng.random() < 0.5 else 0)
            d3 = [(x2 // 3 ** t) % 3 for t in range(k)]
            units.append([X.count(x), d3, [x2 % q for q in qs]])
        els = o12.build(units, qs, k)
        j, sp, c2, c3, o = o12.two_cols(els, n)
        assert sp == (8, 2, 2) and j == 1, (sp, j, els, n)
        starts[(si, o)] = starts.get((si, o), 0) + 1
        steps = 0
        while time.time() - t0 < secs and steps < 300:
            steps += 1
            cand = o12.mutate(rng, units, qs, k, 1)
            ce = o12.build(cand, qs, k)
            j2, sp2, a2, b2, o2 = o12.two_cols(ce, n)
            met += 1
            mods[n] = mods.get(n, 0) + 1
            top[o2] = top.get(o2, 0) + 1
            r2, r3 = o12.ROW[sp2]
            if a2 > r2 or b2 > r3 or o2 > 146:
                viol += 1
                print("VIOLATION Z_%d" % n, ce, sp2, a2, b2, o2, flush=True)
            if o2 >= 146:
                key = tuple((p, tuple(sorted((sum(1 for x in ce if x % p == t) for t in range(p)), reverse=True)[:7]))
                            for p in sorted(L.factor(n)) if p != 3)
                if key not in pat:
                    pat[key] = [0, (n, ce)]
                pat[key][0] += 1
            if o2 > best[0]:
                best = (o2, (n, ce))
            if o2 >= o:
                units, o = cand, o2
    print("seed", seed, "seconds", round(time.time() - t0), "multisets counted", met, "violations", viol)
    print("starts by (seed number, |O*| at the start):", dict(sorted(starts.items())))
    print("moduli:", dict(sorted(mods.items())))
    print("largest |O*| met:", best[0], "on Z_%d" % best[1][0], best[1][1])
    print("multisets by |O*| (the largest values):", dict(sorted(top.items(), reverse=True)[:6]))
    print("multisets met with |O*| = 146, by the sizes of their classes modulo the primes other than 3 (largest seven): count, one example")
    for key, (c, ex) in sorted(pat.items(), key=lambda t: -t[1][0])[:40]:
        print("  ", key, c, "Z_%d" % ex[0], ex[1])


if __name__ == '__main__':
    main()
