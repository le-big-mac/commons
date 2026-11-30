# Referee (main copy): sixteen elements on moduli prime to 3.  Lemma W16 (2), Remark W584, T16's Lemma N16 (a), (e)
# and Remark N16' (|N'| <= 96 when N_5 is empty), from the definitions; exact (the zero test of f8_t.bad_at, written by
# my other copy from the definition: integer coordinates in Z[zeta_d], two halves, keys compared exactly).
# usage: m_s16.py seed seconds mode      mode: test (families) | climb (hill climbing on |N'| with N_5 empty)
import sys, time, random, itertools
import numpy as np
from f8_t import bad_at, divisors, live5, signs

seed = int(sys.argv[1]); secs = float(sys.argv[2]); mode = sys.argv[3]
rng = random.Random(seed)
t0 = time.time()

S8 = signs(8)
TOT = S8.sum(1)[:, None] + S8.sum(1)[None, :]
F0 = TOT == 0
YS = list(itertools.combinations(range(16), 4))
IND = np.zeros((len(YS), 16), dtype=np.int64)
for k, Y in enumerate(YS):
    IND[k, list(Y)] = 1
WTAB = np.zeros(9, dtype=np.int64); WTAB[4 + 0] = 6; WTAB[4 + 2] = 4; WTAB[4 - 2] = 4; WTAB[4 + 4] = 1; WTAB[4 - 4] = 1

CAP = {(((4,4,4,2,2),), 0): 128, (((6,4,2,2,2),), 0): 120, (((8,2,2,2,2),), 0): 112, (((4,4,2,2,2),), 2): 64,
       (((6,2,2,2,2),), 2): 60, (((4,2,2,2,2),), 4): 48, (((2,2,2,2,2),), 6): 40,
       (((7,1,1,1,1), (1,1,1,1,1)), 0): 70, (((5,3,1,1,1), (1,1,1,1,1)), 0): 60, (((5,1,1,1,1), (3,1,1,1,1)), 0): 60,
       (((3,3,3,1,1), (1,1,1,1,1)), 0): 54, (((3,3,1,1,1), (3,1,1,1,1)), 0): 54, (((5,1,1,1,1), (1,1,1,1,1)), 2): 40,
       (((1,1,1,1,1), (1,1,1,1,1)), 6): 40, (((3,3,1,1,1), (1,1,1,1,1)), 2): 36, (((3,1,1,1,1), (3,1,1,1,1)), 2): 36,
       (((3,1,1,1,1), (1,1,1,1,1)), 4): 36}
W5CAP = {(((4,4,4,2,2),), 0): 512, (((6,4,2,2,2),), 0): 552, (((8,2,2,2,2),), 0): 520}

def sign_rows(mask):
    ii, jj = np.nonzero(mask)
    return np.hstack([S8[ii], S8[jj]])

def weights(mask):
    if not mask.any():
        return np.zeros(len(YS), dtype=np.int64)
    R = sign_rows(mask)
    tau = -(R @ IND.T)
    return WTAB[tau + 4].sum(0)

viol = []
stats = {"n": 0, "n5empty": 0, "n5non": 0}
best = {}
def rec(key, val, A, n, extra=""):
    if key not in best or val > best[key][0]:
        best[key] = (val, n, list(A), extra)

metcap = {}
def analyse(A, n):
    acc = np.zeros_like(F0)
    for e in divisors(n):
        if e > 1:
            acc |= bad_at(A, e, 8)
    NP = acc & ~F0
    i1, fulls, rest = live5(A, n)
    if i1 is None:
        N5 = np.zeros_like(F0)
    else:
        N5 = bad_at(A, 5 ** i1, 8) & ~F0
    nN = int(NP.sum()); n5 = int(N5.sum())
    stats["n"] += 1
    W = weights(NP)
    Wmax = int(W.max())
    if Wmax > 600: viol.append(("W > 600", n, list(A), Wmax))
    rec("W", Wmax, A, n, (fulls, rest))
    if n5 > 0:
        stats["n5non"] += 1
        key = (fulls, rest)
        if key not in CAP:
            viol.append(("N_5 not empty for a structure outside (a)", n, list(A), key, n5))
        else:
            if n5 > CAP[key]: viol.append(("|N_5| above (a)", n, list(A), key, n5))
            if n5 == CAP[key]: metcap[key] = metcap.get(key, 0) + 1
        if nN - n5 > 8: viol.append(("|N'| > |N_5| + 8", n, list(A), nN, n5))
        rec("N' - N_5, N_5 not empty", nN - n5, A, n, (fulls, rest))
        W5 = weights(N5); W5max = int(W5.max())
        if key in W5CAP:
            if W5max > W5CAP[key]: viol.append(("W_5 above the cap", n, list(A), key, W5max))
            if W5max != W5CAP[key]: viol.append(("W_5 largest value not the cap", n, list(A), key, W5max))
            rec("W_5 " + str(key[0][0]), W5max, A, n)
            # N_5 exactly "five equal sums +-2"
            if n5 != CAP[key]: viol.append(("N_5 not exactly the full set", n, list(A), key, n5))
        else:
            if W5max > 420: viol.append(("W_5 > 420 other structure", n, list(A), key, W5max))
            if n5 > 70: viol.append(("|N_5| > 70 other structure", n, list(A), key, n5))
            rec("W_5 other structures", W5max, A, n, key)
            rec("|N_5| other structures", n5, A, n, key)
        d = int((W - W5).max())
        if d > 48: viol.append(("W > W_5 + 48", n, list(A), d))
        if d > 32: viol.append(("W > W_5 + 32 (Remark W584)", n, list(A), d))
        if Wmax > 584: viol.append(("W > 584 (Remark W584)", n, list(A), Wmax))
        rec("W - W_5, N_5 not empty", d, A, n, (fulls, rest))
    else:
        stats["n5empty"] += 1
        if nN > 96: viol.append(("N_5 EMPTY AND |N'| > 96", n, list(A), nN))
        if Wmax > 576: viol.append(("N_5 empty and W > 576", n, list(A), Wmax))
        rec("|N'|, N_5 empty", nN, A, n, (i1, fulls, rest))
        rec("W, N_5 empty", Wmax, A, n, (i1, fulls, rest))
    return nN, n5, Wmax

def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n

# structures of 5 (residues modulo 25; level 2 means all in few classes modulo 5)
def five_struct(name):
    if name == "full":      # level 1, one full group with a random heavy or odd list
        L = rng.choice([(4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2), (5,5,2,2,2), (7,4,2,2,1), (4,3,3,3,3), (12,1,1,1,1), (10,3,1,1,1),
                        (7,6,1,1,1), (9,4,1,1,1), (8,5,1,1,1), (6,6,2,1,1), (7,3,3,2,1), (11,2,1,1,1), (5,5,4,1,1), (6,5,3,1,1)])
        r = []
        for c, s in enumerate(L):
            r += [c + 5 * rng.randrange(5) if rng.random() < 0.3 else c] * 0 + [c] * s
        return [x + 5 * (rng.randrange(5) if rng.random() < 0.25 else 0) for x in r]
    if name == "evenR":     # level 2: one full group with even sizes and R further elements
        L, R = rng.choice([((4,4,2,2,2), 2), ((6,2,2,2,2), 2), ((4,2,2,2,2), 4), ((2,2,2,2,2), 6)])
        r = []
        for c, s in enumerate(L): r += [5 * c] * s
        k = 0
        while len(r) < 16:
            v = 1 + rng.randrange(3) + 5 * rng.randrange(5)
            r += [v, v]
        return r
    if name == "odd2":      # level 2: two full groups with odd sizes and R further elements
        G = rng.choice([((7,1,1,1,1), (1,1,1,1,1)), ((5,3,1,1,1), (1,1,1,1,1)), ((5,1,1,1,1), (3,1,1,1,1)), ((3,3,3,1,1), (1,1,1,1,1)),
                        ((3,3,1,1,1), (3,1,1,1,1)), ((5,1,1,1,1), (1,1,1,1,1)), ((1,1,1,1,1), (1,1,1,1,1)), ((3,3,1,1,1), (1,1,1,1,1)),
                        ((3,1,1,1,1), (3,1,1,1,1)), ((3,1,1,1,1), (1,1,1,1,1))])
        r = []
        for g, L in enumerate(G):
            for c, s in enumerate(L): r += [g + 5 * c] * s
        while len(r) < 16:
            v = 2 + rng.randrange(2) + 5 * rng.randrange(5)
            r += [v, v]
        return r[:16]
    if name == "e5":        # (5,5,2,2,2) at level 1 with the fives full at level 2
        r = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21]
        for c in (2, 3, 4):
            v = c + 5 * rng.randrange(5); r += [v, v]
        return r
    return [rng.randrange(25) for _ in range(16)]

SEVEN = [(4,2,2,2,2,2,2), (10,1,1,1,1,1,1), (7,4,1,1,1,1,1), (8,3,1,1,1,1,1), (6,5,1,1,1,1,1), (6,3,3,1,1,1,1), (3,3,2,2,2,2,2),
         (4,3,3,3,1,1,1), (5,4,3,1,1,1,1), (4,4,4,1,1,1,1), (9,2,1,1,1,1,1), (6,4,2,1,1,1,1), (8,2,2,1,1,1,1)]
ELEVEN = [(6,) + (1,) * 10, (4, 3) + (1,) * 9, (5, 2) + (1,) * 9]
THIRT = [(4,) + (1,) * 12]

def list_res(L, q):
    r = []
    cs = rng.sample(range(q), len(L))
    for c, s in zip(cs, L): r += [c] * s
    return r

def seven_struct():
    u = rng.random()
    if u < 0.7:
        return list_res(rng.choice(SEVEN), 7), 7
    if u < 0.85:            # level 2 of 7: (2^7) with two further, (1^7) twice with two, (3,1^6) with (1^7)
        k = rng.randrange(3)
        if k == 0: r = [7 * c for c in range(7) for _ in (0, 1)] + [1, 1]
        elif k == 1: r = [7 * c for c in range(7)] + [1 + 7 * c for c in range(7)] + [2, 2]
        else: r = [0, 0] + [7 * c for c in range(7)] + [1 + 7 * c for c in range(7)]
        return r, 49
    return [rng.randrange(7) for _ in range(16)], 7

def draw():
    mods = []; cols = []
    f = rng.choice(["full", "full", "evenR", "odd2", "e5", "rand", "none"])
    if f != "none":
        r5 = five_struct(f)
        if all(x < 5 for x in r5) and rng.random() < 0.7:
            mods.append(5); cols.append([x % 5 for x in r5])
        else:
            mods.append(25); cols.append(r5)
    u = rng.random()
    if u < 0.75 or not mods:
        r7, q = seven_struct(); mods.append(q); cols.append(r7)
    u = rng.random()
    if u < 0.25:
        mods.append(11); cols.append(list_res(rng.choice(ELEVEN), 11))
    elif u < 0.4:
        mods.append(13); cols.append(list_res(rng.choice(THIRT), 13))
    # alignment: each column in its own order, or shuffled, or reversed
    for c in cols[1:]:
        v = rng.random()
        if v < 0.45: rng.shuffle(c)
        elif v < 0.6: c.reverse()
    n = 1
    for m in mods: n *= m
    A = [crt([c[t] for c in cols], mods) for t in range(16)]
    return A, n, mods

def mutate(A, n, mods):
    A = list(A)
    t = rng.randrange(16)
    m = rng.choice(mods)
    u = rng.random()
    if u < 0.5:
        s = rng.randrange(16)
        newr = A[s] % m                 # take the residue of another element modulo one prime power
    else:
        newr = rng.randrange(m)
    other = n // m
    A[t] = crt([newr, A[t] % other], [m, other]) if other > 1 else newr
    return A

count = 0

def start78(variant):
    # sixteen elements: P = p1..p12 in one class of 5 (or 7 + 6 by variant), s1..s4 single in the four other classes of 5
    r5 = [0] * 12 + [1, 2, 3, 4]
    if variant % 3 == 1: r5 = [0] * 6 + [1] * 7 + [2, 3, 4]              # (7,6,1,1,1): the six single elements of 7 in class 0
    if variant % 3 == 2: r5 = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4]   # E_5: (5,5,2,2,2), fives full at level 2
    if variant % 3 == 0: r7 = [1, 2, 3, 4, 5, 6] + [0] * 10              # (10,1^6): single p1..p6
    elif variant % 3 == 1: r7 = [1, 2, 3, 4, 5, 6] + [0] * 10
    else: r7 = rng.choice([[0] * 10 + [1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5] + [0] * 5 + [6, 6, 0, 0, 0, 0][:6]])[:16]
    mods = [25 if variant % 3 == 2 else 5, 7]; cols = [r5, r7]
    if variant & 4 or True:
        r11 = list(range(1, 11)) + [0, 0] + [0, 0, 0, 0]                   # (6,1^10): T = p11, p12, s1..s4
        if rng.random() < 0.5: r11 = [0, 0] + list(range(1, 11)) + [0, 0, 0, 0]
        if rng.random() < 0.7: mods.append(11); cols.append(r11)
    r13 = list(range(1, 13)) + [0, 0, 0, 0]                                # (4,1^12): T = s1..s4
    if rng.random() < 0.7: mods.append(13); cols.append(r13)
    n = 1
    for m in mods: n *= m
    return [crt([c[t] for c in cols], mods) for t in range(16)], n, mods

if mode == "x78":
    k = 0
    while time.time() - t0 < secs:
        A, n, mods = start78(k); k += 1
        nN, n5, Wm = analyse(A, n)
        cur = nN if n5 == 0 else -1
        stall = 0
        while stall < 40 and time.time() - t0 < secs:
            Bm = mutate(A, n, mods)
            nN2, n52, _ = analyse(Bm, n)
            val = nN2 if n52 == 0 else -1
            if val >= cur:
                stall = 0 if val > cur else stall + 1
                A, cur = Bm, val
            else:
                stall += 1
elif mode == "test":
    while time.time() - t0 < secs:
        A, n, mods = draw()
        if n > 6000: continue
        analyse(A, n); count += 1
else:
    while time.time() - t0 < secs:
        A, n, mods = draw()
        if n > 2500: continue
        nN, n5, Wm = analyse(A, n); count += 1
        cur = nN if n5 == 0 else -1
        stall = 0
        while stall < 60 and time.time() - t0 < secs:
            Bm = mutate(A, n, mods)
            nN2, n52, _ = analyse(Bm, n); count += 1
            val = nN2 if n52 == 0 else -1
            if val >= cur:
                if val > cur: stall = 0
                else: stall += 1
                A, cur = Bm, val
            else:
                stall += 1

print("seed", seed, "mode", mode, "seconds", int(time.time() - t0), "; multisets of sixteen analysed:", stats["n"],
      "; with N_5 empty:", stats["n5empty"], "; with N_5 not empty:", stats["n5non"])
print("violations:", len(viol))
for v in viol[:20]: print("   VIOLATION", v)
print("structures of (a) whose number for |N_5| was met (multisets):", {str(k): v for k, v in metcap.items()})
for k in sorted(best):
    print("   largest", k, ":", best[k][0], "on Z_%d" % best[k][1], best[k][2], best[k][3])
