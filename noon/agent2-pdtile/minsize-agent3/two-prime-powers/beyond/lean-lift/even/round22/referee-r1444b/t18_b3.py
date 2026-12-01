# Referee b: eighteen elements on moduli prime to 3; the statements of Statement C18+, Lemma W7, Lemma W18 (2)
# against exact counts from the definition (cnt_b.py), for ALL 3060 positions of the four marked elements.
import sys, random, time, itertools
import numpy as np
from cnt_b import *

SUB4 = np.array(list(itertools.combinations(range(18), 4)), dtype=np.int64)   # 3060 x 4
FIVE = {(4, 4, 4, 4, 2): (2048, 32, 2240), (6, 4, 4, 2, 2): (2208, 32, 2400), (6, 6, 2, 2, 2): (2070, 32, 2262),
        (8, 4, 2, 2, 2): (2080, 32, 2272), (10, 2, 2, 2, 2): (1944, 64, 2328)}

fails = []
def check(cond, msg, A, n):
    if not cond:
        fails.append((msg, list(A), n))
        print("FAIL", msg, A, n, flush=True)

def weights_all_Y(idxs):
    # idxs: flat indices of signings; returns array over the 3060 subsets: sum of w(tau)
    if len(idxs) == 0:
        return np.zeros(len(SUB4), dtype=np.int64)
    S = 1 - 2 * ((idxs[:, None] >> np.arange(18)[None, :]) & 1)       # |set| x 18
    tau = -S[:, SUB4].sum(axis=2)                                      # |set| x 3060
    return WTAB[tau + 4].sum(axis=0)

def maxprime(e):
    return factorize(e)[-1][0]

def analyse(A, n, stats):
    m = 18
    divs = [d for d in divisors(n) if d % 3 != 0]
    bad = {d: bad_at(A, d) for d in divs}
    F0 = bad[1]
    Nall = np.zeros(1 << m, dtype=bool)
    for d in divs:
        Nall |= bad[d]
    Np = Nall & ~F0
    Nq = {}
    for e in divs:
        if e == 1:
            continue
        if all(live(A, p, a) for p, a in factorize(e)):
            q = maxprime(e)
            Nq[q] = Nq.get(q, np.zeros(1 << m, dtype=bool)) | bad[e]
    zero = np.zeros(1 << m, dtype=bool)
    N5 = Nq.get(5, zero) & ~F0
    N7 = Nq.get(7, zero) & ~F0
    N11 = Nq.get(11, zero)
    N13 = Nq.get(13, zero)
    cover = N5 | N7 | N11 | N13
    check(not (Np & ~cover).any(), "N' not inside N_5, N_7, N_11, N_13", A, n)
    P5 = zero.copy()
    for d in divs:
        if d > 1 and maxprime(d) == 5:
            P5 |= bad[d]
    P5 &= ~F0
    check((P5 == N5).all(), "P5 outside F_0 differs from N_5 outside F_0", A, n)
    n5, n7, n11, n13, npr = int(N5.sum()), int(N7.sum()), int(N11.sum()), int(N13.sum()), int(Np.sum())
    check(n5 <= 512 and n7 <= 254 and n11 <= 26 and n13 <= 8, "Lemma C18 numbers", A, n)
    check(n7 <= 252, "Remark C18' (252)", A, n)
    check(npr <= 544, "Lemma N18 544", A, n)
    Wall = weights_all_Y(np.nonzero(Np)[0])
    Wmax = int(Wall.max())
    i5, s5 = one_full_group(A, n, 5)
    i7, s7 = one_full_group(A, n, 7)
    # Statement C18+ and Lemma W7
    if n7 > 210:
        stats["n7>210"] = stats.get("n7>210", 0) + 1
        stats["n7max"] = max(stats.get("n7max", 0), n7)
        # first live level of 7
        a7 = dict(factorize(n)).get(7, 0)
        fl = next(i for i in range(1, a7 + 1) if live(A, 7, i))
        cl_prev = classes(A, range(m), 7 ** (fl - 1))
        cl = classes(A, range(m), 7 ** fl)
        sz = tuple(sorted((len(v) for v in cl.values()), reverse=True))
        check(len(cl_prev) == 1 and sz in ((9, 4, 1, 1, 1, 1, 1), (12, 1, 1, 1, 1, 1, 1)), "Statement C18+: structure at 7 " + str(sz), A, n)
        check(n5 == 0, "Lemma W7: N_5 outside F_0 not empty", A, n)
        check(s5 in ((14, 1, 1, 1, 1), (9, 6, 1, 1, 1)), "Lemma W7: classes at 5 " + str(s5), A, n)
        stats.setdefault("W7 structures", set()).add((sz, s5))
    if n7 > 180:
        # REFEREE'S W7+ (not the text's): more than 180 at 7 leave none at 5; five classes at 5, one of one element
        stats["W7+: n7>180"] = stats.get("W7+: n7>180", 0) + 1
        stats.setdefault("W7+: values of n7", set()).add(n7)
        check(n5 == 0, "REFEREE'S W7+: N_5 outside F_0 not empty with %d at 7" % n7, A, n)
        check(s5 is not None and len(s5) == 5 and s5[-1] == 1, "REFEREE'S W7+: classes at 5 " + str(s5), A, n)
        a7 = dict(factorize(n)).get(7, 0)
        fl = next(i for i in range(1, a7 + 1) if live(A, 7, i))
        sz7 = tuple(sorted((len(v) for v in classes(A, range(m), 7 ** fl).values()), reverse=True))
        stats.setdefault("W7+: structures (at 7; at 5)", set()).add((sz7, s5))
    if n7 == 210 or n7 == 200:
        stats.setdefault("n7=210/200", {})
        key = (n7, n5 > 0)
        stats["n7=210/200"][key] = stats["n7=210/200"].get(key, 0) + 1
    # Lemma W18 (2)
    if n5 > 256:
        check(s5 in FIVE and len(classes(A, range(m), 5 ** (i5 - 1))) == 1, "C18 (5): more than 256 without the five lists " + str(s5), A, n)
        if s5 in FIVE:
            wconst, other, wsum = FIVE[s5]
            pure = bad[5 ** i5] & ~F0
            wp = weights_all_Y(np.nonzero(pure)[0])
            check(int(wp.max()) == wconst, "weight of Pure_i: largest over Y is %d, text %d" % (int(wp.max()), wconst), A, n)
            out = int((Np & ~pure).sum())
            check(out <= other, "N' outside Pure_i: %d > %d" % (out, other), A, n)
            check(Wmax <= wsum, "W(A) %d > %d under %s" % (Wmax, wsum, str(s5)), A, n)
            e2 = wconst + 138 + (192 if s5 == (10, 2, 2, 2, 2) else 0)
            check(Wmax <= e2, "REFEREE'S E2 (not the text's): W(A) %d > %d under %s" % (Wmax, e2, str(s5)), A, n)
            wa = weights_all_Y(np.nonzero(Np & ~pure)[0])
            st2 = stats.setdefault("E2: largest weight of N' outside Pure_i, " + str(s5), [0])
            st2[0] = max(st2[0], int(wa.max()))
            k = "a " + str(s5)
            st = stats.setdefault(k, [0, 0, 0, 0])
            st[0] += 1; st[1] = max(st[1], Wmax); st[2] = max(st[2], out); st[3] = max(st[3], npr)
            if Wmax > stats.get("best W, " + str(s5), (0,))[0]:
                stats["best W, " + str(s5)] = (Wmax, list(A), n, npr, n5, out)
    elif n5 > 168:
        check(npr <= 288, "(b) |N'| %d > 288" % npr, A, n)
        check(Wmax <= 1728, "(b) W %d > 1728" % Wmax, A, n)
        st = stats.setdefault("b 169..256", [0, 0, 0]); st[0] += 1; st[1] = max(st[1], Wmax); st[2] = max(st[2], npr)
    elif n5 > 140:
        check(npr <= 412, "(c) |N'| %d > 412" % npr, A, n)
        check(Wmax <= 2472, "(c) W %d > 2472" % Wmax, A, n)
        check(npr <= 288, "Remark N18' (ii): |N'| %d > 288 with %d at 5" % (npr, n5), A, n)
        check(Wmax <= 1728, "(b) with the remark: W %d > 1728" % Wmax, A, n)
        st = stats.setdefault("141..168", [0, 0, 0]); st[0] += 1; st[1] = max(st[1], Wmax); st[2] = max(st[2], npr)
    else:
        check(npr <= 384, "(c) with the remark: |N'| %d > 384" % npr, A, n)
        check(Wmax <= 2304, "(c) with the remark: W %d > 2304" % Wmax, A, n)
        st = stats.setdefault("c <=140", [0, 0, 0, 0, 0]); st[0] += 1; st[1] = max(st[1], Wmax); st[2] = max(st[2], npr)
        if n5 > 0:
            st[3] = max(st[3], npr)       # largest |N'| with a signing at 5
            st[4] = max(st[4], n7)        # largest N_7 with a signing at 5
    check(Wmax <= 2400, "W(A) %d > 2400" % Wmax, A, n)
    stats["Wmax"] = max(stats.get("Wmax", 0), Wmax)
    stats["count"] = stats.get("count", 0) + 1
    # (referee's lead, not a statement of the text) with a signing at 5 outside F_0: is N' inside N_5 and (a)?
    aset = zero.copy()
    for d in divs:
        if d > 1 and d % 5 != 0:
            aset |= bad[d]
    aset &= ~F0
    na = int(aset.sum())
    check(na <= 32, "Lemma N18 (a): %d > 32" % na, A, n)
    if n5 > 0:
        extra = int((Np & ~N5 & ~aset).sum())
        stats["lead: N' outside N_5 and (a), with n5>0: max"] = max(stats.get("lead: N' outside N_5 and (a), with n5>0: max", 0), extra)
        stats["lead: multisets with n5>0"] = stats.get("lead: multisets with n5>0", 0) + 1
        if extra > 0:
            stats.setdefault("lead: examples", []).append((extra, n5, n7, npr, list(A), n))
            stats["lead: examples"] = sorted(stats["lead: examples"], reverse=True)[:3]
        if n5 <= 256:
            stats["lead: n5>0 outside the five lists: max N'"] = max(stats.get("lead: n5>0 outside the five lists: max N'", 0), npr)
            stats["lead: n5>0 outside the five lists: max W"] = max(stats.get("lead: n5>0 outside the five lists: max W", 0), Wmax)
    else:
        stats["n5=0: max N'"] = max(stats.get("n5=0: max N'", 0), npr)
        stats["n5=0: max W"] = max(stats.get("n5=0: max W", 0), Wmax)
    # largest N_7 together with N_5 not empty
    if n5 > 0:
        stats["n7max with n5>0"] = max(stats.get("n7max with n5>0", 0), n7)
        stats["n5+n7 max"] = max(stats.get("n5+n7 max", 0), n5 + n7)
    return npr, n5, n7, Wmax

def crt_build(n, resid):
    # resid: dict prime power q -> list of residues; n = product of the q
    B = []
    qs = list(resid)
    for k in range(18):
        x = 0
        for q in qs:
            M = n // q
            x += resid[q][k] * M * pow(M, -1, q)
        B.append(x % n)
    return B

def digits_struct(rng, p, sizes, order):
    # residues mod p for elements in the given order, classes of the given sizes with distinct random digits
    ds = rng.sample(range(p), len(sizes))
    out = [0] * 18
    pos = 0
    for s, d in zip(sizes, ds):
        for k in order[pos:pos + s]:
            out[k] = d
        pos += s
    return out

S7 = [(12, 1, 1, 1, 1, 1, 1), (9, 4, 1, 1, 1, 1, 1), (10, 3, 1, 1, 1, 1, 1), (7, 6, 1, 1, 1, 1, 1), (7, 4, 3, 1, 1, 1, 1),
      (8, 5, 1, 1, 1, 1, 1), (5, 5, 4, 1, 1, 1, 1), (8, 3, 3, 1, 1, 1, 1), (6, 5, 3, 1, 1, 1, 1), (11, 2, 1, 1, 1, 1, 1)]
S7E = [(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (4, 2, 2, 2, 2, 2, 4), (8, 2, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2),
       (6, 6, 2, 2, 2), (4, 4, 4, 2, 2, 2), (10, 2, 2, 2, 2), (4, 4, 4, 4, 2)]
MID5 = [[(4, 4, 4, 2, 2), (2,)], [(9, 1, 1, 1, 1), (1, 1, 1, 1, 1)], [(3, 3, 3, 3, 1), (1, 1, 1, 1, 1)], [(3, 1, 1, 1, 1), (3, 3, 3, 1, 1)],
        [(3, 3, 1, 1, 1), (3, 3, 1, 1, 1)], [(4, 2, 2, 2, 2), (6,)], [(4, 2, 2, 2, 2), (4,), (2,)], [(2, 2, 2, 2, 2), (8,)],
        [(6, 2, 2, 2, 2), (4,)], [(4, 4, 2, 2, 2), (4,)], [(8, 2, 2, 2, 2), (2,)], [(6, 4, 2, 2, 2), (2,)], [(5, 5, 1, 1, 1), (1, 1, 1, 1, 1)],
        [(7, 3, 1, 1, 1), (1, 1, 1, 1, 1)], [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1), (8,)], [(2, 2, 2, 2, 2), (2, 2, 2, 2)], [(5, 3, 3, 1, 1), (1, 1, 1, 1, 1)],
        [(7, 1, 1, 1, 1), (3, 1, 1, 1, 1)], [(5, 1, 1, 1, 1), (5, 1, 1, 1, 1)], [(4, 4, 2, 2, 2), (2,), (2,)], [(2, 2, 2, 2, 2), (4,), (4,)]]

def gen(rng, fam):
    order = list(range(18))
    if fam == "H":      # heavy at 5, everything in pairs or random
        n = rng.choice([35, 35, 385, 455, 175, 245, 385])
        lst = rng.choice(list(FIVE))
        res = {}
        o5 = order[:]
        if rng.random() < 0.3:
            rng.shuffle(o5)
        d5 = digits_struct(rng, 5, lst, o5)
        if n % 25 == 0:
            if rng.random() < 0.5:
                c = rng.randrange(5); d5 = [c + 5 * d for d in d5]             # the structure at level 2
            else:
                # the largest class split at level 2
                big = [k for k in order if d5[k] == d5[o5[0]]]
                sub = rng.choice([(2, 2, 2, 2, 2), (6, 1, 1, 1, 1), (1, 1, 1, 1, 1), (3, 1, 1, 1, 1), (2, 2, 2), (4, 2)])
                rng.shuffle(big)
                pos = 0; dd = rng.sample(range(5), len(sub)); d5 = d5[:]
                for s, d in zip(sub, dd):
                    for k in big[pos:pos + s]:
                        d5[k] += 5 * d
                    pos += s
            res[25] = d5
        else:
            res[5] = d5
        q7 = 49 if n % 49 == 0 else 7
        r = rng.random()
        if r < 0.6:
            st = rng.choice(S7E)
            pairs = [(2 * j, 2 * j + 1) for j in range(9)]
            rng.shuffle(pairs)
            o7 = [k for pr in pairs for k in pr]
            d7 = digits_struct(rng, 7, st, o7)
        elif r < 0.8:
            st = rng.choice(S7 + S7E)
            o7 = order[:]; rng.shuffle(o7)
            d7 = digits_struct(rng, 7, st, o7)
        else:
            pool = rng.sample(range(7), rng.choice([1, 2, 3]))
            d7 = [rng.choice(pool) for _ in order]
        if q7 == 49:
            c = rng.randrange(7); d7 = [c + 7 * d for d in d7]
        res[q7] = d7
        for q in (11, 13):
            if n % q == 0:
                r = rng.random()
                if r < 0.4:
                    st = rng.choice([(8, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (6, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1), (6,) + (1,) * 12, (4, 3) + (1,) * 11])
                    st = st if len(st) == q else ((18 - q + 1,) + (1,) * (q - 1))
                    oq = order[:]; rng.shuffle(oq)
                    res[q] = digits_struct(rng, q, st, oq)
                else:
                    pool = rng.sample(range(q), rng.choice([1, 2]))
                    res[q] = [rng.choice(pool) for _ in order]
        return crt_build(n, res), n
    if fam == "W":      # the structures of Lemma W7 and their neighbours
        n = rng.choice([35, 35, 175, 245, 385, 1225])
        st = rng.choice(S7[:7] if rng.random() < 0.8 else S7)
        d7 = digits_struct(rng, 7, st, order)
        singles = [k for k in order if sum(1 for j in order if d7[j] == d7[k]) == 1]
        c = rng.randrange(5)
        others = [d for d in range(5) if d != c]
        d5 = [c] * 18
        mode = rng.choice(["14", "96", "bias", "bias"])
        big = [k for k in order if k not in singles]
        if st[0] == 12 and rng.random() < 0.5:
            mode = "x13"
            sizesX = list(rng.choice([(9, 1, 1, 1, 1), (7, 3, 1, 1, 1), (5, 5, 1, 1, 1), (5, 3, 3, 1, 1), (3, 3, 3, 3, 1)]))
            digs = rng.sample(range(5), 5)
            j0 = rng.randrange(5)                 # the class of the single elements of 7
            sizesX[j0] -= 1
            tb = big[:]
            rng.shuffle(tb)
            pos = 0
            for s, d in zip(sizesX, digs):
                for k in tb[pos:pos + s]:
                    d5[k] = d
                pos += s
            for k in singles:
                d5[k] = digs[j0]
        elif mode == "14":
            pick = rng.sample(big, 4)
            if rng.random() < 0.8:
                # the four elements of the other classes of 5 from ONE subclass of 7 that has at least four elements
                subs = {}
                for k in big:
                    subs.setdefault(d7[k], []).append(k)
                cands = [v for v in subs.values() if len(v) >= 4]
                if cands:
                    pick = rng.sample(rng.choice(cands), 4)
            for k, d in zip(pick, others):
                d5[k] = d
        elif mode == "96":
            cl0 = [k for k in order if d7[k] == d7[0]]
            b = others[0]
            for k in singles:
                d5[k] = b
            pick = rng.sample(cl0, 3)
            for k, d in zip(pick, others[1:]):
                d5[k] = d
            for k in big:
                if k not in cl0:
                    d5[k] = rng.choice([c, b])
        else:
            for k in big:
                if rng.random() < 0.35:
                    d5[k] = rng.randrange(5)
        if rng.random() < 0.4:
            k = rng.randrange(18); d5[k] = rng.randrange(5)
        if rng.random() < 0.2:
            k = rng.randrange(18); d7[k] = rng.randrange(7)
        res = {}
        if n % 25 == 0:
            if rng.random() < 0.6:
                cc = rng.randrange(5); d5 = [cc + 5 * d for d in d5]
            else:
                d5 = [d + 5 * rng.choice([0, 0, 0, 1]) for d in d5]
            res[25] = d5
        else:
            res[5] = d5
        if n % 49 == 0:
            cc = rng.randrange(7); d7 = [cc + 7 * d for d in d7]
            res[49] = d7
        else:
            res[7] = d7
        if n % 11 == 0:
            pool = rng.sample(range(11), rng.choice([1, 1, 2]))
            res[11] = [rng.choice(pool) for _ in order]
        return crt_build(n, res), n
    if fam == "M":      # middle structures of 5 at level 2 (modulus with 25)
        n = rng.choice([175, 175, 1225, 1925])
        spec = rng.choice(MID5)
        o5 = order[:]
        if rng.random() < 0.3:
            rng.shuffle(o5)
        d5 = [0] * 18
        cls = rng.sample(range(5), len(spec))
        pos = 0
        for sizes, c in zip(spec, cls):
            dd = rng.sample(range(5), len(sizes))
            for s, d in zip(sizes, dd):
                for k in o5[pos:pos + s]:
                    d5[k] = c + 5 * d
                pos += s
        res = {25: d5}
        q7 = 49 if n % 49 == 0 else 7
        r = rng.random()
        if r < 0.5:
            st = rng.choice(S7E + S7)
            o7 = order[:]
            if rng.random() < 0.5:
                rng.shuffle(o7)
            d7 = digits_struct(rng, 7, st, o7)
        else:
            pool = rng.sample(range(7), rng.choice([1, 2, 3]))
            d7 = [rng.choice(pool) for _ in order]
        if q7 == 49:
            c = rng.randrange(7); d7 = [c + 7 * d for d in d7]
        res[q7] = d7
        if n % 11 == 0:
            pool = rng.sample(range(11), rng.choice([1, 1, 2]))
            res[11] = [rng.choice(pool) for _ in order]
        return crt_build(n, res), n
    # random structures at each prime, random coupling (pairs kept together half of the time)
    n = rng.choice([35, 35, 55, 65, 77, 91, 175, 245, 385, 455, 1001, 715, 1225])
    res = {}
    for p, a in factorize(n):
        q = p ** a
        k = rng.randint(1, min(p, 7))
        if rng.random() < 0.5:
            # nine pairs
            units = [(2 * j, 2 * j + 1) for j in range(9)]
        else:
            units = [(j,) for j in range(18)]
        rng.shuffle(units)
        digs = rng.sample(range(p), k)
        # sizes biased towards one large class
        wts = [rng.choice([1, 1, 2, 4, 8]) for _ in digs]
        d = [0] * 18
        for i, u in enumerate(units):
            dg = digs[i] if i < k else rng.choices(digs, weights=wts)[0]
            for e in u:
                d[e] = dg
        if a == 2:
            if rng.random() < 0.5:
                c = rng.randrange(p); d = [c + p * x for x in d]
            else:
                d = [x + p * rng.choice([0, 0, 0, 1, 2]) for x in d]
        res[q] = d
    return crt_build(n, res), n

if __name__ == "__main__":
    seed = int(sys.argv[1]); budget = float(sys.argv[2]); fams = sys.argv[3].split(",")
    rng = random.Random(seed)
    stats = {f: {} for f in fams}
    t0 = time.time()
    cnt = 0
    best = {}
    while time.time() - t0 < budget:
        f = fams[cnt % len(fams)]
        A, n = gen(rng, f)
        npr, n5, n7, Wmax = analyse(A, n, stats[f])
        cnt += 1
        if Wmax > best.get("W", (0,))[0]:
            best["W"] = (Wmax, A, n, npr, n5, n7)
        if n5 <= 256 and npr > best.get("N' outside the five lists", (0,))[0]:
            best["N' outside the five lists"] = (npr, A, n, n5, n7, Wmax)
        if n5 <= 256 and Wmax > best.get("W outside the five lists", (0,))[0]:
            best["W outside the five lists"] = (Wmax, A, n, npr, n5, n7)
        if n5 <= 140 and Wmax > best.get("W with at most 140 at 5", (0,))[0]:
            best["W with at most 140 at 5"] = (Wmax, A, n, npr, n5, n7)
        if n5 > 0 and n7 > best.get("N_7 with N_5 not empty", (0,))[0]:
            best["N_7 with N_5 not empty"] = (n7, A, n, npr, n5, Wmax)
    print("seed", seed, "families", fams, "multisets", cnt, "seconds", round(time.time() - t0, 1))
    for f in fams:
        print("family", f)
        for k, v in sorted(stats[f].items(), key=lambda t: str(t[0])):
            print("   ", k, ":", v)
    for k, v in best.items():
        print("best", k, ":", v)
    print("FAILURES:", len(fails))
    for x in fails[:40]:
        print("  ", x)
