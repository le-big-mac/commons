# Referee's tests on multisets of twenty-two elements with first split (8,8,6): families that aim at the clauses of
# Lemma S886; every multiset goes through rrow.analyse (all sets from the definitions, every clause asserted).
# usage: rtest22.py SECONDS SEED [FAMILY]
import sys, time, random
import rlib
from rrow import analyse, Fail
from runion import crt_value

def pick3(rng, q3):
    """residues modulo q3 (3, 9, 27) for X (8), X' (8), Y (6): classes 0, 1, 2 modulo 3; deeper digits structured"""
    out = []
    for c, size in ((0, 8), (1, 8), (2, 6)):
        if q3 == 3:
            out += [c] * size
            continue
        # split the class further into pairs / fours at the next levels
        if size == 8:
            parts = rng.choice([(4, 2, 2), (4, 4), (6, 2), (2, 2, 2, 2), (8,), (3, 3, 2), (4, 3, 1)])
        else:
            parts = rng.choice([(2, 2, 2), (4, 2), (6,), (3, 3), (4, 1, 1)])
        lev = rng.choice([1, 2]) if q3 == 27 else 1
        vals = []
        digs = [0, 1, 2]
        rng.shuffle(digs)
        if len(parts) <= 3:
            for d, s in zip(digs, parts):
                vals += [c + (3 ** lev) * d] * s
        else:
            # four pairs: two levels
            for k, s in enumerate(parts):
                vals += [c + 3 * (k % 3) + (9 * (k // 3) if q3 == 27 else 0)] * s
        out += [v % q3 for v in vals]
    return out

def col_from_sizes(sizes, classes, rng, q, pr):
    """assign residues modulo q: element t gets class classes[k]; for q = pr^2 the second digit random by class"""
    out = []
    for s, c in zip(sizes, classes):
        out += [c] * s
    return out

def fam_special(rng):
    # X four pairs in four classes modulo 5, Y in one class, X' in several arrangements
    cl = list(range(5)); rng.shuffle(cl)
    X = [cl[1], cl[1], cl[2], cl[2], cl[3], cl[3], cl[4], cl[4]]
    Y = [cl[0]] * 6
    mode = rng.randrange(8)
    if mode == 0:
        Xp = [cl[0]] * 8
    elif mode == 1:
        Xp = [cl[1], cl[1], cl[2], cl[2], cl[3], cl[3], cl[4], cl[4]]
    elif mode == 2:
        Xp = [cl[1]] * 4 + [cl[2]] * 4
    elif mode == 3:
        Xp = [cl[0]] * 6 + [cl[1]] * 2
    elif mode == 4:
        Xp = [cl[0]] * 4 + [cl[1], cl[2], cl[3], cl[4]]
    elif mode == 5:
        Xp = [cl[0]] * 7 + [cl[1]]
    elif mode == 6:
        Xp = [cl[1]] * 2 + [cl[2]] * 2 + [cl[3]] * 2 + [cl[0]] * 2
    else:
        Xp = [rng.randrange(5) for _ in range(8)]
    return X + Xp + Y

def fam_large(rng):
    L = list(rng.choice([(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]))
    rng.shuffle(L)
    cells = [c for c in range(5) for _ in range(L[c])]
    rng.shuffle(cells)
    mode = rng.randrange(4)
    if mode == 0:
        cells.sort(key=lambda c: (L[c], c))      # X takes the small classes first
    elif mode == 1:
        cells.sort(key=lambda c: (-L[c], c))
    A1 = cells
    m = rng.randrange(5)
    if m == 0:
        Y = [rng.randrange(5)] * 6
    elif m == 1:
        c = rng.sample(range(5), 3)
        Y = [c[0]] * 2 + [c[1]] * 2 + [c[2]] * 2
    elif m == 2:
        c = rng.sample(range(5), 2)
        Y = [c[0]] * 4 + [c[1]] * 2
    elif m == 3:
        c = max(range(5), key=lambda t: L[t])
        Y = [c] * 6
    else:
        Y = [rng.randrange(5) for _ in range(6)]
    return A1 + Y

def fam_h6(rng):
    cells = [0] * 6 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4
    mode = rng.randrange(4)
    if mode == 0:
        rng.shuffle(cells)
        return cells
    if mode == 1:      # Y the class of six
        r = [1, 1, 2, 2, 3, 3, 4, 4]
        return r + r + [0] * 6
    if mode == 2:      # pairs at random
        prs = [0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
        rng.shuffle(prs)
        return [c for c in prs for _ in range(2)]
    r = [1, 1, 1, 1, 2, 2, 2, 2]
    return r + [3, 3, 3, 3, 4, 4, 4, 4] + [0] * 6

def fam_n7x(rng):
    # aims at N_5(A_1) empty with many signings of N_7x(A_1), and the same for a union with Y
    k = rng.randrange(4)
    c = list(range(5)); rng.shuffle(c)
    if k == 0:     # A_1 (12,1,1,1,1) modulo 5
        A1 = [c[0]] * 12 + [c[1], c[2], c[3], c[4]]
    elif k == 1:   # (7,6,1,1,1)
        A1 = [c[0]] * 7 + [c[1]] * 6 + [c[2], c[3], c[4]]
    elif k == 2:   # (10,3,1,1,1)
        A1 = [c[0]] * 10 + [c[1]] * 3 + [c[2], c[3], c[4]]
    else:
        A1 = [c[0]] * 8 + [c[1]] * 5 + [c[2], c[3], c[4]]
    rng.shuffle(A1)
    Y = [rng.choice(c[:2]) for _ in range(6)] if rng.random() < 0.5 else [rng.randrange(5) for _ in range(6)]
    return A1 + Y

def fam_rand5(rng):
    k = rng.choice([2, 3, 4, 5])
    vals = rng.sample(range(5), k)
    return [rng.choice(vals) for _ in range(22)]

def col7(rng, fam):
    mode = rng.randrange(6)
    if mode == 0:      # eleven pairs (4,4,4,4,2,2,2), pairs = positions (0,1), (2,3), ...
        prs = [0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 6]
        rng.shuffle(prs)
        return [c for c in prs for _ in range(2)]
    if mode == 1:      # A_1 with one full group and single elements: (10,1^6) or (7,4,1^5) or (8,3,1^5) ...
        lst = rng.choice([(10, 1, 1, 1, 1, 1, 1), (7, 4, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (6, 5, 1, 1, 1, 1, 1), (4, 2, 2, 2, 2, 2, 2)])
        A1 = [c for c in range(7) for _ in range(lst[c])]
        rng.shuffle(A1)
        return A1 + [rng.randrange(7) for _ in range(6)]
    if mode == 2:      # every class of eight and Y spread
        return [rng.randrange(7) for _ in range(22)]
    if mode == 3:      # all in one class (7 not live)
        return [0] * 22
    if mode == 4:      # X u Y (fourteen) as (2^7) or (8,1^6); X' anywhere
        lst = rng.choice([(2,) * 7, (8, 1, 1, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1), (6, 3, 1, 1, 1, 1, 1)])
        A2 = [c for c in range(7) for _ in range(lst[c])]
        rng.shuffle(A2)
        return A2[:8] + [rng.randrange(7) for _ in range(8)] + A2[8:]
    k = rng.choice([2, 3, 7])
    vals = rng.sample(range(7), k)
    return [rng.choice(vals) for _ in range(22)]

FAMS = {"special": fam_special, "large": fam_large, "h6": fam_h6, "n7x": fam_n7x, "rand": fam_rand5}

def gen22(rng, fam):
    mods = list(rng.choice([(3, 5), (3, 5, 7), (3, 5, 7), (3, 5, 7), (9, 5), (9, 5, 7), (3, 25), (3, 25, 7), (3, 5, 7, 11), (3, 5, 11), (27, 5), (27, 5, 7), (3, 5, 13), (3, 5, 49)]))
    cols = []
    for q in mods:
        if q in (3, 9, 27):
            cols.append(pick3(rng, q))
        elif q in (5, 25):
            c5 = FAMS[fam](rng)
            if q == 25:
                # second digit: by class, sometimes a second structure inside the largest class
                dig = {}
                for t, c in enumerate(c5):
                    dig.setdefault(c, []).append(t)
                col = c5[:]
                for c, ts in dig.items():
                    if len(ts) >= 5 and rng.random() < 0.7:
                        prs = rng.random() < 0.6
                        for u, t in enumerate(ts):
                            col[t] = c + 5 * (((u // 2) if prs else rng.randrange(5)) % 5)
                    else:
                        d = rng.randrange(5)
                        for t in ts:
                            col[t] = c + 5 * d
                c5 = col
            cols.append(c5)
        elif q == 7:
            cols.append(col7(rng, fam))
        elif q == 49:
            c7 = col7(rng, fam)
            cols.append([c + 7 * rng.choice([0, 0, 1]) for c in c7])
        elif q == 11:
            mode = rng.randrange(3)
            if mode == 0:
                prs = list(range(11)); rng.shuffle(prs)
                cols.append([c for c in prs for _ in range(2)])
            elif mode == 1:
                cols.append([rng.randrange(11) for _ in range(22)])
            else:
                cols.append([0] * 12 + list(range(1, 11)))
        else:
            vals = [rng.randrange(q) for _ in range(3)]
            cols.append([rng.choice(vals) for _ in range(22)])
    n = 1
    for q in mods:
        n *= q
    B = [crt_value([cols[j][t] for j in range(len(mods))], mods) for t in range(22)]
    return B, n

if __name__ == "__main__":
    seconds, seed = float(sys.argv[1]), int(sys.argv[2])
    fams = sys.argv[3].split(",") if len(sys.argv) > 3 else list(FAMS)
    rng = random.Random(seed)
    t0 = time.time()
    cnt = 0
    kinds = {}
    tops = {}
    def top(k, v, B=None, n=None):
        if v > tops.get(k, (-1,))[0]:
            tops[k] = (v, n, sorted(B) if B is not None else None)
    while time.time() - t0 < seconds:
        fam = fams[cnt % len(fams)]
        B, n = gen22(rng, fam)
        try:
            R = analyse(B, n)
        except Fail as e:
            print(e, flush=True)
            raise
        cnt += 1
        key = (fam, R["case"], "sp%d%d" % (R["sp2"], R["sp3"]), str(R["listB"]) if R["listB"] in ((6, 4, 4, 4, 4), (14, 2, 2, 2, 2)) else "-")
        kinds[key] = kinds.get(key, 0) + 1
        kinds[("modulus", n)] = kinds.get(("modulus", n), 0) + 1
        kinds[("memberships",)] = kinds.get(("memberships",), 0) + R["memberships"]
        if not R["disjoint"]:
            kinds[("the four sets overlap",)] = kinds.get(("the four sets overlap",), 0) + 1
        top("S'", R["S"], B, n); top("T_X or T_X'", max(R["TX"], R["TXp"])); top("T_Y", R["TY"], B, n)
        top("S' + N'", R["S"] + R["Np"], B, n); top("outside F_0", R["out0"], B, n); top("III", R["III"])
        top("n_1", R["n1"]); top("n_2 or n_3", max(R["n2"], R["n3"])); top("rho_2 or rho_3", max(R["rho2"], R["rho3"]))
        if not R["large"]:
            top("n_1, A_1 not large", R["n1"], B, n); top("S', A_1 not large", R["S"], B, n)
            if R["n5_1"] == 0:
                top("n_1 with N_5(A_1) empty", R["n1"], B, n)
            if not R["live1"]:
                top("n_1 without a live level of 5", R["n1"], B, n)
        else:
            top("number outside N_5(A_1), large", R["out5"]); top("a or b", max(R["a"], R["b"]))
            top("T_X + T_X', large", R["TX"] + R["TXp"], B, n)
        for kk, nn, n5 in (("2", R["n2"], R["n5_2"]), ("3", R["n3"], R["n5_3"])):
            if n5 == 0:
                top("n_2 or n_3 with N_5 empty", nn, B, n)
        if R["sp2"] or R["sp3"]:
            top("rho, special", max(R["rho2"] if R["sp2"] else 0, R["rho3"] if R["sp3"] else 0))
        if R["listB"] == (6, 4, 4, 4, 4):
            top("S' under (6,4,4,4,4)", R["S"], B, n)
        top("all three sums different (D)", R["Dall"], B, n)
    print("multisets:", cnt, "seconds %.0f" % (time.time() - t0), "families", fams)
    for k in sorted(kinds, key=str):
        print("  ", k, kinds[k])
    for k in sorted(tops):
        print("  largest", k, ":", tops[k])
