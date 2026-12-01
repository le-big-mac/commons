# Second look of the reader of section 38's numbers: what the referee of the even moduli added, recomputed.
# usage: second.py recount | ineq KIND SEED | divs SEED
#   KIND: ten0 ten1 j2 s3 h2 k331   (k331: 19 at ((3,3,1^17); 0) with p' = 0)
import itertools
import random
import re
import sys
import time
import numpy as np
import rncount as rc
import rngen
import even4 as e4

N = e4.N
ALL = N - 1
L = 4849845
t0 = time.time()


def mask(els):
    m = 0
    for x in els:
        m |= 1 << x
    return m


def build_general(rng, a, t19classes=None, with23=False, extra=None):
    """(i) to (vii) with a = |T_13 meet S_7|, k_0 outside T_13; 19: one class of five (list) or two classes of three"""
    perm = list(range(23))
    rng.shuffle(perm)
    S3, S5, S7, y, R = perm[:2], perm[2:6], perm[6:12], perm[12], perm[13:]
    Z = rng.sample(S7, a) + rng.sample(R, 5 - a)
    T13 = S3 + S5 + Z
    others = [x for x in perm if x not in S3 + S5]
    T17 = S3 + S5 + [rng.choice(others)]
    Y = S7 + [y]
    if t19classes == "five":
        t19classes = [[S3[0], S5[0], S7[0]] + R[:2]]
    if t19classes is None:
        while True:
            six = rng.sample(perm, 6)
            Ta, Tb = six[:3], six[3:]
            split = len(set(S3) & set(Ta)) == 1 and len(set(S3) & set(Tb)) == 1
            if not split and len(set(Ta) & set(Y)) * len(set(Tb) & set(Y)) == 0:
                break
        t19classes = [Ta, Tb]
    T11 = S3 + S5 + S7 + [y]
    big = {3: [[x for x in perm if x not in S3]], 5: [[x for x in perm if x not in S5]], 7: [[x for x in perm if x not in S7]],
           11: [T11], 13: [T13], 17: [T17], 19: t19classes}
    info = dict(S3=S3, S5=S5, S7=S7, y=y, R=R, T13=T13, T17=T17, T19=t19classes)
    digits = {}
    for p in [3, 5, 7, 11, 13, 17, 19] + ([23] if with23 else []):
        vals = list(range(p))
        rng.shuffle(vals)
        dg = {}
        if p == 23:
            for i, x in enumerate(range(23)):
                dg[x] = vals[i]
        else:
            k = 0
            for cl in big[p]:
                for x in cl:
                    dg[x] = vals[k]
                k += 1
            for x in range(23):
                if x not in dg:
                    dg[x] = vals[k]
                    k += 1
            assert k == p, (p, k)
        digits[p] = dg
    return digits, info


def crt_all(resmods):
    B = []
    n = None
    for rm in resmods:
        v, M = rngen.crt(rm)
        B.append(v)
        n = M
    return B, n


def analyse(B, n, info, label):
    sets = {}
    for d in rc.divisors(n):
        s = rc.bad_at(B, d)
        if len(s):
            sets[d] = e4.ind(s)
    A = np.zeros(N, dtype=bool)
    multi = np.zeros(N, dtype=np.int8)
    for f in sets.values():
        A |= f
        multi += f
    nb = int(A.sum())
    assert int(multi.max()) <= 2
    core = {d: f for d, f in sets.items() if d % 17 and d % 19 and d % 23}
    rest = {d: f for d, f in sets.items() if d not in core}
    A0 = np.zeros(N, dtype=bool)
    for f in core.values():
        A0 |= f

    def Xof(fam, Aset):
        ov = e4.autocorr(Aset)
        diag = np.zeros(N, dtype=np.int64)
        for f in fam.values():
            diag += e4.autocorr(f)
        ds = sorted(fam)
        for i in range(len(ds)):
            for j in range(i + 1, len(ds)):
                both = fam[ds[i]] & fam[ds[j]]
                if both.any():
                    diag -= e4.autocorr(both)
        return ov - diag
    X = Xof(sets, A)
    X0 = Xof(core, A0)
    Np = np.zeros(N, dtype=bool)
    for f in rest.values():
        Np |= f
    meet = int((Np & A0).sum())
    Np &= ~A0
    E = e4.crosscorr(Np, A0)
    inner = np.ones(N, dtype=bool)
    inner[0] = inner[ALL] = False
    slack = (X - X0 - 2 * E)[inner]
    v0, c0 = np.unique(X0[inner], return_counts=True)
    print(f"{label}: n = {n}; bad {nb}; core divisors {sorted(core)} with {int(A0.sum())}; other divisors {sorted(rest)} with {int(Np.sum())} signings outside the core, {meet} in it; "
          f"least X {int(X[inner].min())}; least X0 {[(int(a), int(b)) for a, b in zip(v0[:3], c0[:3])]}; least of X - X0 - 2E over all {int(inner.sum())} patterns: {int(slack.min())} (the referee's inequality holds: {bool(slack.min() >= 0)}); patterns where it is an equality: {int((slack == 0).sum())}; {time.time() - t0:.0f} s", flush=True)
    # the two hand pairs
    S3, S5, S7 = info["S3"], info["S5"], info["S7"]
    okp = 0
    tot = 0
    worstE = None
    for s in S3:
        for t in S7 + S5:
            c = mask([s, t])
            assert int(X0[c]) == 4, (s, t, int(X0[c]))
            if t in S7:
                pairs = [(mask(S5), 255, 11)]
            else:
                pairs = [(mask([s, t, w]), 17, 231) for w in S5 if w != t]
            for e, d1, d2 in pairs:
                tot += 1
                good = bool(sets[d1][e]) and bool(sets[d2][e ^ c]) and not any(f[e] and f[e ^ c] for f in sets.values()) and not A0[e]
                okp += good
            worstE = int(E[c]) if worstE is None else min(worstE, int(E[c]))
    n40 = int((X0[inner] == 4).sum())
    print(f"{label}: the patterns 'one of S_3 and one of S_5 u S_7': 20, each with X0 = 4 (asserted); patterns with X0 = 4 in all: {n40}; hand pairs right (first signing in the set of 17 or 255 and outside the core, its twist in the core set at 11 or 231, no common divisor): {okp} of {tot}; least e17 + e19 over these patterns: {worstE}", flush=True)
    return nb, int(X[inner].min())


cmd = sys.argv[1]
if cmd == "recount":
    D = "/home/agent3/pq2/rule-drafts/round-sec38/"
    rep = open(D + "report-referee-even.md").read()
    m = re.search(r"On Z_38798760 \(`lift2-x0\.out`\): \[([0-9, ]+)\]", rep)
    jobs = [("the referee's second multiset on Z_38798760 (its report)", 38798760, [int(x) for x in m.group(1).split(",")])]
    for fn, pat in (("lift2-x1.out", r"multiset \[([0-9, ]+)\]: on Z_892371480"), ("lift2-w_h2.out", r"multiset \[([0-9, ]+)\]: on Z_38798760")):
        txt = open(D + "referee-even/" + fn).read()
        m = re.search(pat, txt)
        n = 892371480 if "892371480" in pat else 38798760
        jobs.append((f"the referee's multiset of {fn}", n, [int(x) for x in m.group(1).split(",")]))
    for name, n, B in jobs:
        assert len(B) == 23
        total = rc.count(B, n)[0]
        odd = n // 8
        todd = rc.count([b % odd for b in B], odd)[0]
        t4 = rc.count([b % (4 * odd) for b in B], 4 * odd)[0]
        print(f"{name}: on Z_{n}: {total} bad signings; modulo {4 * odd}: {t4}; modulo the odd part {odd}: {todd}; twice the odd count less 8: {2 * todd - 8}; {time.time() - t0:.0f} s", flush=True)
elif cmd == "ineq":
    kind, seed = sys.argv[2], int(sys.argv[3])
    rng = random.Random(seed)
    if kind == "k331":
        digits, info = build_general(rng, a=rng.choice([0, 1]))
        resmods = [[(digits[p][x], p) for p in sorted(digits)] for x in range(23)]
        B, n = crt_all(resmods)
        Y = set(info["S7"] + [info["y"]])
        print(f"k331 seed {seed}: classes of three {info['T19']}; S3 {info['S3']}; in Y: {[len(set(c) & Y) for c in info['T19']]}; of S3: {[len(set(c) & set(info['S3'])) for c in info['T19']]}")
    else:
        par = {"ten0": dict(a=0, s3=rng.choice([0, 1]), h=rng.choice([0, 1])), "ten1": dict(a=1, s3=rng.choice([0, 1]), h=rng.choice([0, 1])),
               "j2": dict(a=2, s3=rng.choice([0, 1]), h=rng.choice([0, 1])), "s3": dict(a=rng.choice([0, 1]), s3=2, h=rng.choice([0, 1])),
               "h2": dict(a=rng.choice([0, 1]), s3=rng.choice([0, 1]), h=2)}[kind]
        B, n, info = rngen.build(rng, b=0, t17=rng.choice(["S7", "y", "R13", "Rnot13"]), **par)
    nb, xmin = analyse(B, n, info, f"{kind} seed {seed}")
    print(f"{kind} seed {seed}: count {nb}; least X {xmin}; so every lift has at most {2 * nb - xmin}")
elif cmd == "divs":
    seed = int(sys.argv[2])
    rng = random.Random(seed)
    digits, info = build_general(rng, a=1, t19classes="five", with23=True)
    # build_general shuffles again with its own generator: take ITS roles
    S3, S5, S7, y, R, T13 = info["S3"], info["S5"], info["S7"], info["y"], info["R"], info["T13"]
    T11 = S3 + S5 + S7 + [y]
    # the model: squarefree, the digits themselves
    Bm, nm = crt_all([[(digits[p][x], p) for p in sorted(digits)] for x in range(23)])
    # the wide multiset: 3 with a second full level in the class of 21 (7,7,7); 11 with a second live level in T_11 (3,1^10);
    # 13 with its structure at level 2; 29 with arbitrary residues
    C21 = [x for x in range(23) if x not in S3]
    d3 = {x: rng.randrange(3) for x in range(23)}
    for i, x in enumerate(C21):
        d3[x] = i % 3
    d11 = {x: rng.randrange(11) for x in range(23)}
    for i, x in enumerate(T11):
        d11[x] = i % 11
    c13 = rng.randrange(13)
    resmods = []
    for x in range(23):
        rm = [(digits[3][x] + 3 * d3[x], 9), (digits[5][x], 5), (digits[7][x], 7), (digits[11][x] + 11 * d11[x], 121), (c13 + 13 * digits[13][x], 169),
              (digits[17][x], 17), (digits[19][x], 19), (digits[23][x], 23), (rng.randrange(29), 29)]
        resmods.append(rm)
    Bw, nw = crt_all(resmods)
    model = {}
    for d in rc.divisors(nm):
        s = rc.bad_at(Bm, d)
        if len(s):
            model[d] = frozenset(int(v) for v in s)
    wide = {}
    for d in rc.divisors(nw):
        s = rc.bad_at(Bw, d)
        if len(s):
            wide[d] = frozenset(int(v) for v in s)
    const = frozenset([0, ALL])
    Am = set().union(*model.values())
    Aw = set().union(*wide.values())
    kinds = {"equal to a set of the model": 0, "inside a set of the model": 0, "inside the two constant signings": 0, "NONE OF THESE": 0}
    for d, s in wide.items():
        if s in set(model.values()):
            kinds["equal to a set of the model"] += 1
        elif s <= const:
            kinds["inside the two constant signings"] += 1
        elif any(s <= ms for ms in model.values()):
            kinds["inside a set of the model"] += 1
        else:
            kinds["NONE OF THESE"] += 1
            print("   NOT EXPLAINED: divisor", d, len(s))
    def maximal(fam):
        vals = set(fam.values())
        return {s for s in vals if not any(s < t for t in vals)}
    print(f"divs seed {seed}: the model on Z_{nm}: {len(Am)} bad signings, {len(model)} divisors with a bad signing; the wide multiset on Z_{nw} = {rc.factorize(nw)} ({len(rc.divisors(nw))} divisors): {len(Aw)} bad signings, {len(wide)} divisors with a bad signing; the same bad set: {Aw == Am}")
    print(f"   the sets of the wide multiset: {kinds}; the families of the maximal sets are equal: {maximal(wide) == maximal(model)}; live second level of 3 and of 11 built: classes of 21 by 3 {sorted(list(d3[x] for x in C21).count(v) for v in range(3))}, T_11 by 11 {sorted((list(d11[x] for x in T11).count(v) for v in range(11)), reverse=True)}; {time.time() - t0:.0f} s")
    # the signings that are bad together with their twist at one divisor: the same for a sample of patterns
    same = True
    for trial in range(2000):
        c = rng.randrange(1, ALL)
        Ww = set()
        for s in wide.values():
            if len(s) > 2:
                Ww |= {e for e in s if (e ^ c) in s} if len(s) < 5000 else set()
        Wm = set()
        for s in model.values():
            if len(s) > 2:
                Wm |= {e for e in s if (e ^ c) in s} if len(s) < 5000 else set()
        same &= (Ww == Wm)
    print(f"   2000 random patterns: the union over the sets with fewer than 5000 signings of (set meet twisted set) is the same for both: {same}")
