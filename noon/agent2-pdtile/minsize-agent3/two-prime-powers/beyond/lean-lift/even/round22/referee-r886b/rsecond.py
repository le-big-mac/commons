# Referee (second look): the statements added after the reports, held against exact counts (rrow.analyse: every set
# from its definition, every clause of the text as returned asserted) with the new clauses asserted here:
#   Remark M (M1): the three multisets on Z_9, Z_27, Z_81;  (M2): the row by the exponent of 3
#   Statement U16 (iii'): n_1 <= 8 without a live level of 5; (6,4,4,4,4) with Y the class of six: 290 / 418, 128432
#   Lemma S886+: the kinds, (d+), (e+), (f+);  Remark E: 2116, 129068;  Remark R for the row: 16192 or <= 16096
# usage: rsecond.py SECONDS_Y6 SECONDS_GENERAL SEED
import sys, time, random
import rlib
from rrow import analyse
from runion import crt_value
from rtest22 import pick3, col7, gen22

def kinds_ok(rho, n):
    return (rho <= 11 and n <= 22) or (rho <= 10 and n <= 34) or (rho <= 11 and n <= 32)

tops = {}
def top(k, v):
    if v > tops.get(k, -1):
        tops[k] = v
cnt = {}
def bump(k):
    cnt[k] = cnt.get(k, 0) + 1

def added(R, B, n, y6=None):
    j0 = R["j0"]
    ex = rlib.v_p(n, 3) - j0
    assert R["S"] <= 2624, ("(f+)", R["S"], B, n)
    if not R["live1"]:
        assert R["n1"] <= 8, ("U16 (iii')", R["n1"], B, n)
    if not R["sp2"]:
        assert kinds_ok(R["rho2"], R["n2"]), ("kinds, A_2", R["rho2"], R["n2"], B, n)
    if not R["sp3"]:
        assert kinds_ok(R["rho3"], R["n3"]), ("kinds, A_3", R["rho3"], R["n3"], B, n)
    if R["large"]:
        topv = R["list1"] == (8, 2, 2, 2, 2) and max(R["a"], R["b"]) == 56
        if topv:
            if R["a"] == 56:        # X' is the class of eight
                if R["n3"] > 22:
                    assert R["sp2"], ("(e+): n_3 > 22 and A_2 not special", B, n)
                else:
                    assert R["TY"] <= 374
            else:
                if R["n2"] > 22:
                    assert R["sp3"], ("(e+): n_2 > 22 and A_3 not special", B, n)
                else:
                    assert R["TY"] <= 374
            assert R["S"] <= 2456, ("(e+) 2456", R["S"])
            bump("(e+): A_1 (8,2,2,2,2) with X or X' the class of eight")
            if R["listB"] == (14, 2, 2, 2, 2):
                assert R["S"] <= 2116 and R["out0"] <= 129068, ("Remark E", R["S"], R["out0"], B, n)
                bump("Remark E: the kind of Remark X's multiset")
                top("S' in the kind of Remark E", R["S"])
                top("outside F_0 in the kind of Remark E", R["out0"])
        else:
            assert R["TX"] + R["TXp"] <= 1480 and R["S"] <= 2058, ("(e+) 2058", R["S"])
            bump("(e+): A_1 large, other vectors")
    else:
        bump("(d+): A_1 not large")
    if ex <= 1:
        assert R["III"] <= 11200 and R["out0"] <= 125712, ("(M2)", B, n)
    elif ex == 2:
        assert R["III"] <= 15040 and R["out0"] <= 129552, ("(M2)", B, n)
    assert R["III"] == 16192 or R["III"] <= 16096, ("Remark R for the row", R["III"], B, n)
    top("III", R["III"])
    if y6 is not None:
        assert R["listB"] == (6, 4, 4, 4, 4) and not R["live1"] and R["n1"] <= 8
        assert R["sp2"] == R["sp3"]
        if R["sp2"]:
            assert R["S"] <= 290, ("290", R["S"], B, n)
            bump("(6,4,4,4,4), Y the class of six, unions special")
            top("S', Y the class of six, special", R["S"])
        else:
            assert R["S"] <= 418, ("418", R["S"], B, n)
            assert R["n2"] <= 22 and R["n3"] <= 22 and R["rho2"] <= 11 and R["rho3"] <= 11
            bump("(6,4,4,4,4), Y the class of six, unions not special")
            top("S', Y the class of six, not special", R["S"])
            top("n_2 or n_3 there", max(R["n2"], R["n3"]))
        assert R["out0"] <= 128432
        top("outside F_0, Y the class of six", R["out0"])
        top("n_1, Y the class of six", R["n1"])

if __name__ == "__main__":
    s1, s2, seed = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    # (M1)
    X = [0, 0, 0, 0, 3, 3, 6, 6]
    for n, Xp, Y, want in ((9, [1] * 8, [2] * 6, 11200), (27, [1, 1, 1, 1, 10, 10, 19, 19], [2] * 6, 15040),
                           (81, [1, 1, 1, 1, 10, 10, 19, 19], [2, 2, 29, 29, 56, 56], 16192)):
        B = X + Xp + Y
        R = analyse(B, n)
        added(R, B, n)
        print("(M1) Z_%d:" % n, "|III \\ F_0| =", R["III"], "(the text:", want, ") outside F_0", R["out0"], "j0", R["j0"])
        assert R["III"] == want
    # (6,4,4,4,4) with Y the class of six
    t0 = time.time()
    k = 0
    while time.time() - t0 < s1:
        mods = list(rng.choice([(3, 5), (3, 5, 7), (3, 5, 7), (9, 5, 7), (3, 25, 7), (3, 5, 7, 11), (3, 5, 11), (3, 25), (27, 5)]))
        cl = list(range(5)); rng.shuffle(cl)
        sixteen = [cl[1]] * 4 + [cl[2]] * 4 + [cl[3]] * 4 + [cl[4]] * 4
        mode = rng.randrange(4)
        if mode == 0:
            rng.shuffle(sixteen)
        elif mode == 1:
            sixteen = [cl[1], cl[1], cl[2], cl[2], cl[3], cl[3], cl[4], cl[4]] * 2
        elif mode == 2:
            pass                                   # X = two whole classes
        else:
            sixteen = [cl[1]] * 3 + [cl[2]] * 3 + [cl[3], cl[4]] + [cl[1]] + [cl[2]] + [cl[3]] * 3 + [cl[4]] * 3
        c5 = sixteen + [cl[0]] * 6
        cols = []
        for q in mods:
            if q in (3, 9, 27):
                cols.append(pick3(rng, q))
            elif q == 5:
                cols.append(c5)
            elif q == 25:
                dig = {c: rng.randrange(5) for c in range(5)}
                cols.append([c + 5 * (dig[c] if rng.random() < 0.8 else rng.randrange(5)) for c in c5])
            elif q == 7:
                cols.append(col7(rng, "h6"))
            else:
                prs = list(range(11)); rng.shuffle(prs)
                cols.append([c for c in prs for _ in range(2)] if rng.random() < 0.5 else [rng.randrange(11) for _ in range(22)])
        n = 1
        for q in mods:
            n *= q
        B = [crt_value([cols[j][t] for j in range(len(mods))], mods) for t in range(22)]
        R = analyse(B, n)
        added(R, B, n, y6=True)
        k += 1
    print("(6,4,4,4,4) with Y its class of six: multisets", k)
    # general families
    t0 = time.time()
    g = 0
    fams = ["special", "large", "h6", "special", "large", "rand", "n7x"]
    while time.time() - t0 < s2:
        B, n = gen22(rng, fams[g % len(fams)])
        R = analyse(B, n)
        added(R, B, n)
        g += 1
    print("general families: multisets", g)
    for kk in sorted(cnt):
        print("  ", kk, cnt[kk])
    for kk in sorted(tops):
        print("   largest", kk, ":", tops[kk])
