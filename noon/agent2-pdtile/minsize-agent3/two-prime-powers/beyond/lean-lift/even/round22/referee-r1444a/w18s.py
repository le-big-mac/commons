# Referee, second look: eighteen elements on moduli prime to 3, everything from the definitions (zz14lib):
# N_q(A) = signings bad at some e > 1 all of whose levels are live for A, with largest prime q (T18's definition);
# N'(A); W(A, Y) for all 3060 positions of Y.  Searched: |N_7 \ F_0| > 180 with N_5 \ F_0 not empty (Lemma W7+);
# W(A, Y) > 2346; for one full group at 5 with one of the five lists: weight of N'(A) outside Pure_i above 138 (330).
# usage: w18s.py SEED SECONDS
import sys, time, random, math, itertools
import numpy as np
from zz14lib import *

seed = int(sys.argv[1]); budget = float(sys.argv[2])
random.seed(seed); t0 = time.time()
COMB = np.array(list(itertools.combinations(range(18), 4)))
assert len(COMB) == 3060
WT = np.zeros(9, dtype=np.int64); WT[4] = 6; WT[2] = 4; WT[6] = 4; WT[0] = 1; WT[8] = 1   # index tau + 4
FIVE = {(4, 4, 4, 4, 2): 2048, (6, 4, 4, 2, 2): 2208, (6, 6, 2, 2, 2): 2070, (8, 4, 2, 2, 2): 2080, (10, 2, 2, 2, 2): 1944}

def live(A, p, a):
    g = {}
    for x in A:
        g.setdefault(x % p ** (a - 1), set()).add(x % p ** a)
    return any(len(s) == p for s in g.values())

def weights(mask):
    idx = np.nonzero(mask)[0]
    if len(idx) == 0:
        return np.zeros(3060, dtype=np.int64)
    S = np.empty((len(idx), 18), dtype=np.int64)
    for k in range(18):
        S[:, k] = 1 - 2 * ((idx >> k) & 1)
    sig = S[:, COMB].sum(axis=2)            # sums on Y ; tau = -sum ; weight symmetric in the sign
    return WT[sig + 4].sum(axis=0)

stat = dict(n=0, n7big=0, max7=0, max7with5=0, maxW=0, five=0, maxout=0, maxout10=0, fails=0)
bestW = None; best75 = None; byl = {}

def analyse(A, n):
    masks = allmasks(A, n)
    M = 1 << 18
    F0 = masks[1]
    N5 = np.zeros(M, bool); N7 = np.zeros(M, bool); Nall = np.zeros(M, bool)
    for e in divisors(n):
        if e == 1:
            continue
        Nall |= masks[e]
        fe = factor(e)
        if all(live(A, p, a) for p, a in fe.items()):
            q = max(fe)
            if q == 5:
                N5 |= masks[e]
            elif q == 7:
                N7 |= masks[e]
    N5 &= ~F0; N7 &= ~F0; Np = Nall & ~F0
    n5, n7, npr = int(N5.sum()), int(N7.sum()), int(Np.sum())
    W = weights(Np)
    wmax = int(W.max())
    msg = []
    if n7 > 180 and n5 > 0: msg.append("more than 180 at 7 and a signing at 5")
    if n7 > 254: msg.append("N_7 above 254")
    if npr > 544: msg.append("N' above 544")
    if wmax > 2346: msg.append("W above 2346")
    # one full group at a level of 5 with one of the five lists ?
    k5 = factor(n).get(5, 0)
    for i in range(1, k5 + 1):
        if len(set(x % 5 ** (i - 1) for x in A)) == 1:
            cl = {}
            for x in A:
                cl[x % 5 ** i] = cl.get(x % 5 ** i, 0) + 1
            sz = tuple(sorted(cl.values(), reverse=True))
            if len(sz) == 5 and sz in FIVE:
                out = Np & ~masks[5 ** i]
                wo = int(weights(out).max())
                stat["five"] += 1
                lim = 330 if sz == (10, 2, 2, 2, 2) else 138
                if sz == (10, 2, 2, 2, 2):
                    stat["maxout10"] = max(stat["maxout10"], wo)
                else:
                    stat["maxout"] = max(stat["maxout"], wo)
                if wo > lim: msg.append("weight outside Pure above %d" % lim)
                if wmax > FIVE[sz] + lim: msg.append("W above the bound of the list")
                byl[sz] = max(byl.get(sz, 0), wmax)
    stat["n"] += 1
    if n7 > 180: stat["n7big"] += 1
    stat["max7"] = max(stat["max7"], n7)
    global bestW, best75
    if n5 > 0 and n7 > stat["max7with5"]:
        stat["max7with5"] = n7; best75 = (n, sorted(A), n5, n7)
    if wmax > stat["maxW"]:
        stat["maxW"] = wmax; bestW = (n, sorted(A), npr, n5, n7)
    if msg:
        stat["fails"] += 1
        print("FAIL", msg, n, sorted(A), n5, n7, npr, wmax, flush=True)
    return n5, n7, npr, wmax

SEVEN = [(9, 4, 1, 1, 1, 1, 1), (12, 1, 1, 1, 1, 1, 1), (10, 3, 1, 1, 1, 1, 1), (7, 6, 1, 1, 1, 1, 1), (7, 4, 3, 1, 1, 1, 1), (8, 5, 1, 1, 1, 1, 1),
         (5, 5, 4, 1, 1, 1, 1), (6, 5, 3, 1, 1, 1, 1), (8, 3, 3, 1, 1, 1, 1), (6, 2, 2, 2, 2, 2, 2), (4, 4, 2, 2, 2, 2, 2), (6, 3, 3, 3, 1, 1, 1)]
FIVES = list(FIVE) + [(14, 1, 1, 1, 1), (9, 6, 1, 1, 1), (8, 7, 1, 1, 1), (12, 3, 1, 1, 1), (10, 5, 1, 1, 1), (6, 5, 5, 1, 1), (10, 4, 2, 1, 1), (9, 5, 2, 1, 1),
                      (8, 4, 4, 2), (6, 6, 4, 2), (12, 2, 2, 2), (5, 5, 5, 2, 1), (7, 5, 3, 2, 1), (4, 4, 4, 3, 3), (6, 4, 4, 3, 1)]
MODS = [35, 35, 35, 175, 245, 385, 455, 1225]

def crt(comps, pps, n):
    x = 0
    for r, q in zip(comps, pps):
        m = n // q
        x += r * m * pow(m, -1, q)
    return x % n

def labels(sizes, q, top):
    # residues modulo q (top = prime power): class t gets residue with distinct lowest digit, random higher digits
    lab = []
    digs = random.sample(range(q), len(sizes))
    for t, s in enumerate(sizes):
        lab += [digs[t]] * s
    return lab

while time.time() - t0 < budget:
    n = random.choice(MODS)
    f = sorted(factor(n).items()); pps = [p ** a for p, a in f]
    mode = random.choice(("w7", "w7", "W", "W", "rand"))
    comps = [[0] * len(f) for _ in range(18)]
    coupled = None
    if mode == "w7" and random.random() < 0.75:
        # the coupling of the proof: single elements of 7 congruent modulo 5; each larger subclass T with one of them
        # a full group (|T|-3,1,1,1,1) of 5 (|T| even) or one class of 5 (|T| odd); then the climb perturbs it
        s7 = random.choice(SEVEN[:9]); l7 = []; l5 = []
        for t, sz in enumerate(s7):
            l7 += [t] * sz
            if sz == 1:
                l5 += [0]
            elif sz % 2 == 0:
                l5 += random.choice(([1, 2, 3, 4] + [0] * (sz - 4), [1] * (sz - 3) + [2, 3, 4]))
            else:
                l5 += [0] * sz if random.random() < 0.8 else [0] * (sz - 2) + [1, 1]
        coupled = {7: l7, 5: l5}
    for i, (p, a) in enumerate(f):
        if coupled and p in coupled:
            lvl = random.randrange(a)
            for k in range(18):
                comps[k][i] = (coupled[p][k] * p ** lvl) % (p ** a)
            continue
        if p == 7:
            sizes = random.choice(SEVEN[:9] if mode == "w7" else SEVEN[9:] + SEVEN[:3]) if mode != "rand" else None
        elif p == 5:
            sizes = random.choice(FIVES if mode == "w7" else list(FIVE)) if mode != "rand" else None
        else:
            sizes = None
        if sizes is None:
            pool = random.sample(range(p), random.choice((1, 2, 3)))
            lab = [random.choice(pool) for _ in range(18)]
        else:
            lab = labels(sizes, p, p ** a)
            random.shuffle(lab) if random.random() < 0.6 else None
        lvl = random.randrange(a)                 # the level at which the structure sits
        for k in range(18):
            comps[k][i] = (lab[k] * p ** lvl + (random.randrange(p ** lvl) if lvl and random.random() < 0.0 else 0)) % (p ** a)
    def build(cs):
        return [crt(c, pps, n) for c in cs]
    r = analyse(build(comps), n)
    def obj(r):
        n5, n7, npr, wmax = r
        return (n7 + (150 if n5 > 0 else 0)) if mode == "w7" else wmax / 4.0
    cur = obj(r)
    for step in range(30):
        if time.time() - t0 > budget:
            break
        new = [list(c) for c in comps]
        for _ in range(random.choice((1, 1, 2))):
            a_ = random.randrange(18); i = random.randrange(len(f))
            if random.random() < 0.8:
                new[a_][i] = new[random.randrange(18)][i]
            else:
                new[a_][i] = random.randrange(pps[i])
        v = obj(analyse(build(new), n))
        if v >= cur or random.random() < math.exp((v - cur) / 8.0):
            comps, cur = new, v

print("seed", seed, "seconds", round(time.time() - t0), "; multisets of eighteen elements:", stat["n"], "; failures:", stat["fails"])
print("with more than 180 signings in N_7 outside F_0:", stat["n7big"], "(none of them with a signing of N_5 outside F_0, asserted); largest |N_7 \\ F_0|:", stat["max7"])
print("largest |N_7 \\ F_0| beside a signing of N_5 outside F_0:", stat["max7with5"], best75)
print("largest W(A, Y) over all Y:", stat["maxW"], bestW)
print("one full group at 5 with one of the five lists:", stat["five"], "; largest weight outside Pure_i: first four lists", stat["maxout"], "(138); (10,2,2,2,2)", stat["maxout10"], "(330); largest W by list:", sorted(byl.items()))
