# Referee: the first case of Lemma S886 (c) by counts: both unions of fourteen special, at two levels of 5
# (X the four classes of two modulo 5; X' u Y the fifth class, split modulo 25 as (6,2,2,2,2) with Y the class of six).
# Every multiset through rrow.analyse (all clauses asserted).  usage: rboth14.py NUMBER SEED
import sys, random
from rrow import analyse
from runion import crt_value
from rtest22 import pick3, col7

if __name__ == "__main__":
    number, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    tops = {}
    kinds = {}
    for k in range(number):
        mods = list(rng.choice([(3, 25), (3, 25, 7), (3, 25, 7), (9, 25, 7), (3, 25, 11), (9, 25)]))
        cl = list(range(5)); rng.shuffle(cl)
        dg = list(range(5)); rng.shuffle(dg)
        X = [cl[1], cl[1], cl[2], cl[2], cl[3], cl[3], cl[4], cl[4]]
        X = [c + 5 * rng.randrange(5) for c in X] if rng.random() < 0.5 else X
        Xp = [cl[0] + 5 * dg[t] for t in (1, 1, 2, 2, 3, 3, 4, 4)]
        Y = [cl[0] + 5 * dg[0]] * 6
        if rng.random() < 0.5:      # exchange the roles of X and X'
            X, Xp = Xp, X
        cols = []
        for q in mods:
            if q in (3, 9):
                cols.append(pick3(rng, q))
            elif q == 25:
                cols.append(X + Xp + Y)
            elif q == 7:
                cols.append(col7(rng, "special"))
            else:
                prs = list(range(11)); rng.shuffle(prs)
                cols.append([c for c in prs for _ in range(2)])
        n = 1
        for q in mods:
            n *= q
        B = [crt_value([cols[j][t] for j in range(len(mods))], mods) for t in range(22)]
        R = analyse(B, n)
        assert R["sp2"] and R["sp3"] and R["large"] and R["listB"] == (14, 2, 2, 2, 2) and R["list1"] == (8, 2, 2, 2, 2), R
        key = (R["case"], "a, b = %d, %d" % (R["a"], R["b"]))
        kinds[key] = kinds.get(key, 0) + 1
        for name, v in (("S'", R["S"]), ("T_X + T_X'", R["TX"] + R["TXp"]), ("T_Y", R["TY"]), ("n_1", R["n1"]), ("S' + N'", R["S"] + R["Np"]),
                        ("rho_2 or rho_3", max(R["rho2"], R["rho3"])), ("N'", R["Np"])):
            if v > tops.get(name, (-1,))[0]:
                tops[name] = (v, n, sorted(B))
    print("both unions special and A_1 large, B one full group (14,2,2,2,2):", number, "multisets, every clause asserted")
    for k in sorted(kinds):
        print("  ", k, kinds[k])
    for k in sorted(tops):
        print("   largest", k, ":", tops[k][0], "on Z_%d" % tops[k][1])
