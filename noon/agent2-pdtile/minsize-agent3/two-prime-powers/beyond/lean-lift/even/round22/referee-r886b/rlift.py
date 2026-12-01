# Referee: Lemma S886 (d) probed with a union A_1 of sixteen that is NOT large and has many signings in N':
# A_1 = the built multiset with (12,1,1,1,1) at 5, (10,1^6) at 7, (6,1^10) at 11 (N_5 empty); X = eight of its
# elements (random or by pattern), X' the eight others, Y = six further elements whose residues are copied from
# elements of A_1 or random.  On Z_1155 = Z_(3*5*7*11).  Every multiset through rrow.analyse (all clauses asserted).
# usage: rlift.py SECONDS SEED
import sys, time, random
from rrow import analyse
from runion import crt_value

r5 = [0] * 12 + [1, 2, 3, 4]
r7 = [1, 2, 3, 4, 5, 6] + [0] * 10
r11 = [1, 2, 3, 4, 5, 6, 0, 0, 7, 8, 9, 10, 0, 0, 0, 0]
MODS = (3, 5, 7, 11)

if __name__ == "__main__":
    seconds, seed = float(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    cnt = 0
    tops = {}
    kinds = {}
    while time.time() - t0 < seconds:
        idx = list(range(16))
        mode = rng.randrange(4)
        if mode == 0:
            rng.shuffle(idx)
        elif mode == 1:          # X = the six single elements of 7 and two more
            rest = idx[6:]
            rng.shuffle(rest)
            idx = idx[:6] + rest
        elif mode == 2:          # X = the class of ten of 7 less two
            a = idx[6:]
            rng.shuffle(a)
            idx = a[:8] + a[8:] + idx[:6]
        else:                    # X = the four single elements of 5 and four of c_0
            a = idx[:12]
            rng.shuffle(a)
            idx = idx[12:] + a
        Xi, Xpi = idx[:8], idx[8:]
        Y = []
        ym = rng.randrange(4)
        for _ in range(6):
            if ym == 0:
                t = rng.choice(Xpi)
                Y.append([r5[t], r7[t], r11[t]])
            elif ym == 1:
                t = rng.choice(idx)
                Y.append([r5[t], r7[rng.choice(idx)], r11[rng.choice(idx)]])
            elif ym == 2:
                Y.append([0, rng.randrange(7), rng.randrange(11)])
            else:
                Y.append([rng.randrange(5), rng.randrange(7), rng.randrange(11)])
        B = [crt_value([0, r5[t], r7[t], r11[t]], MODS) for t in Xi] + \
            [crt_value([1, r5[t], r7[t], r11[t]], MODS) for t in Xpi] + \
            [crt_value([2] + y, MODS) for y in Y]
        R = analyse(B, 1155)
        cnt += 1
        key = (R["case"], "sp%d%d" % (R["sp2"], R["sp3"]))
        kinds[key] = kinds.get(key, 0) + 1
        for name, v in (("S'", R["S"]), ("T_X + T_X'", R["TX"] + R["TXp"]), ("T_Y", R["TY"]), ("n_1", R["n1"]),
                        ("n_2 or n_3", max(R["n2"], R["n3"])), ("rho_2 or rho_3", max(R["rho2"], R["rho3"])),
                        ("rho_2 n_1 + rho_3 n_1 + n_2 n_3 / 2 (the bound of (a))", (R["rho2"] + R["rho3"]) * R["n1"] + R["n2"] * R["n3"] // 2)):
            if v > tops.get(name, (-1,))[0]:
                tops[name] = (v, sorted(B))
    print("A_1 not large with many signings: multisets", cnt, "seconds %.0f" % (time.time() - t0))
    for k in sorted(kinds):
        print("  ", k, kinds[k])
    for k in sorted(tops):
        print("   largest", k, ":", tops[k][0], tops[k][1] if k == "S'" else "")
