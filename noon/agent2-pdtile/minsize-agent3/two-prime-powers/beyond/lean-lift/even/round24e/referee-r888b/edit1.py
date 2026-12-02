import re
s = open("run888.py").read()
s = s.replace("""    n7 = rng.choice((1, 7, 7, 7))
    n = 3 * n5 * n7
""", """    n7 = rng.choice((1, 7, 7, 7, 49))
    n11 = rng.choice((1, 1, 1, 1, 11))
    n3 = rng.choice((3, 3, 3, 9, 9))
    j0 = 1 if n3 == 3 else rng.choice((1, 2))
    n = n3 * n5 * n7 * n11
""")
s = s.replace("""    X = [build(n, [j] * 8, r5[j], r7[j]) for j in range(3)]
    return X, n
""", """    if n7 == 49 and rng.random() < 0.7:
        pl = rng.sample(range(7), 2)
        r7 = [[r7[j][t] + 7 * rng.choice(pl) for t in range(8)] for j in range(3)]
    r11 = [[0] * 8 for _ in range(3)]
    if n11 == 11:
        if rng.random() < 0.6:
            # twelve pairs (by the residues so far) in eleven classes: (4, 2^10)
            allel = sorted((r5[j][t], r7[j][t], j, t) for j in range(3) for t in range(8))
            cl = list(range(11)) + [rng.randrange(11)]
            rng.shuffle(cl)
            for a in range(12):
                for (_, _, j, t) in allel[2 * a:2 * a + 2]:
                    r11[j][t] = cl[a]
        else:
            pl = rng.sample(range(11), 3)
            r11 = [[rng.choice(pl) for _ in range(8)] for _ in range(3)]
    if n3 == 3:
        r3 = [[j] * 8 for j in range(3)]
    elif j0 == 2:
        r3 = [[1 + 3 * j] * 8 for j in range(3)]
    else:
        md = rng.choice(("zero", "pool", "pairs"))
        r3 = []
        for j in range(3):
            if md == "zero":
                r3.append([j] * 8)
            elif md == "pool":
                r3.append([j + 3 * rng.randrange(3) for _ in range(8)])
            else:
                order = sorted(range(8), key=lambda t: (r5[j][t], r7[j][t]))
                row = [0] * 8
                for a in range(0, 8, 2):
                    v = j + 3 * rng.randrange(3)
                    row[order[a]] = v; row[order[a + 1]] = v
                r3.append(row)
    X = [build(n, r3[j], r5[j], r7[j], r11[j]) for j in range(3)]
    return X, n
""")
s = s.replace("""    mx = dict(S=0, Snone=0, Sone=0, Stwo=0, Pratio=0.0, nU_notlarge=0, S5=0)
""", """    mx = dict(S=0, Snone=0, Sone=0, Stwo=0, nU_notlarge=0, S5=0, rest_heavy=0, out=0)
    near = Counter(); eqb = Counter(); moduli = Counter()
""")
s = s.replace("""        if r["S"] >= mx["S"]:
""", """        moduli[n] += 1
        mx["out"] = max(mx["out"], r["out"])
        if r["info"].get("heavy") and r["S5"] is not None:
            mx["rest_heavy"] = max(mx["rest_heavy"], r["S"] - r["S5"])
        # how near the pairs come to the bounds of the lemma
        bl = [b[2] for b in r["bounds"]] if r["nlarge"] >= 2 else [r["bounds"]]
        for bd in bl:
            for t in range(3):
                if r["P"][t] == bd[t]:
                    eqb["P_j equal to its bound (%s)" % ("no large union" if r["nlarge"] == 0 else "one" if r["nlarge"] == 1 else "two or three")] += 1
                q = r["P"][t] / bd[t]
                kk = "%d large" % min(r["nlarge"], 2)
                near[kk] = max(near[kk], round(q, 3))
        if r["S"] >= mx["S"]:
""")
s = s.replace("""    print("   the multiset with the largest |S'|:", best)
""", """    print("   largest number of signings of S' not bad at 3^j0 5^i in a heavy multiset:", mx["rest_heavy"], "; largest number of bad signings outside F_0:", mx["out"])
    print("   largest P_j / (bound of the lemma for P_j), by the number of large unions (2 = two or three):", sorted(near.items()), "; equalities:", sorted(eqb.items()))
    print("   moduli:", sorted(moduli.items()))
    print("   the multiset with the largest |S'|:", best)
""")
open("run888.py", "w").write(s)
