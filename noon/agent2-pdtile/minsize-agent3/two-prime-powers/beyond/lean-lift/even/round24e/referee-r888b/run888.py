# Referee's driver: self-test of the counter, the multisets of Remark X, and a battery for Lemma S888.
import sys, time, random
import numpy as np
from lib888 import *

def comps(total, parts):
    if parts == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for rest in comps(total - x, parts - 1):
            yield (x,) + rest

def crt_units(n):
    us = {}
    for q, k in factorize(n):
        m = q ** k
        o = n // m
        us[q] = (o * pow(o, -1, m)) % n, m
    return us

def build(n, r3, r5, r7, r11=None):
    us = crt_units(n)
    out = []
    for t in range(len(r3)):
        b = r3[t] * us[3][0]
        if 5 in us:
            b += (r5[t] % us[5][1]) * us[5][0]
        if 7 in us:
            b += (r7[t] % us[7][1]) * us[7][0]
        if 11 in us:
            b += ((r11[t] if r11 else 0) % us[11][1]) * us[11][0]
        out.append(b % n)
    return out

def selftest():
    rng = random.Random(1)
    nt = 0
    for n in (15, 45, 105, 75, 525, 315, 1155):
        for rep in range(3):
            m = rng.choice((8, 9, 10))
            pool = [rng.randrange(n) for _ in range(5)]
            el = [rng.choice(pool) if rng.random() < 0.7 else rng.randrange(n) for _ in range(m)]
            for d in divisors(n):
                a = np.sort(bad_at(el, d))
                b = brute_bad_at(el, d)
                assert np.array_equal(a, b), (n, el, d)
                nt += 1
    print("selftest: the counter against floating roots over all signings:", nt, "pairs (multiset, divisor), equal", flush=True)

def classes_of(el, n):
    j0 = 1
    while len(set(b % 3 ** j0 for b in el)) == 1:
        j0 += 1
    res = sorted(set(b % 3 ** j0 for b in el))
    return [[b for b in el if b % 3 ** j0 == r] for r in res]

def remark_x():
    D0p = [326, 353, 405, 2350, 4780, 6085, 8100, 11845, 12152, 12854, 13290, 13935]
    D0 = sorted(D0p + D0p)
    X = classes_of(D0, 14175)
    print("D0: classes", X, "; modulo 5:", sorted(Counter(b % 5 for b in D0).values()), "modulo 7:", sorted(Counter(b % 7 for b in D0).values()),
          "; the class of sixteen modulo 25:", sorted(Counter(b % 25 for b in D0 if b % 5 == Counter(b % 5 for b in D0).most_common(1)[0][0]).values()))
    r = analyse(X, 14175, name="D0")
    assert r["bad"] == 3190822 and r["E"] == 396162 and r["S"] == 6280 and r["III"] == 57248 and r["N"] == 26976 and r["disjoint"]
    assert r["least"] == {1: 2704156, 3: 396162, 5: 22880, 7: 2048, 9: 39200, 15: 6272, 21: 8, 25: 2048, 27: 13440, 81: 4608}, r["least"]
    D11 = [326, 326, 12152, 12152, 13290, 13290, 16525, 16525, 22275, 22275, 34435, 34435, 42285, 42285, 71280, 71280, 89830, 89830,
           127928, 127928, 139420, 139420, 154604, 154604]
    assert sorted(b % 14175 for b in D11) == D0, "D11 is not D0 modulo 14175"
    print("D11 modulo 11:", sorted(Counter(b % 11 for b in D11).values()))
    X = classes_of(D11, 155925)
    r = analyse(X, 155925, name="D11")
    assert r["bad"] == 3190830 and r["S"] == 6280 and r["III"] == 57248 and r["N"] == 26984 and r["disjoint"]
    print("Remark X: the counts of D0 and of D0 with 11 are as the text has them (asserted)")

ROWS = list(comps(8, 5))
PAIRS = [(k1, k2) for k1 in ROWS for k2 in ROWS if lst(add(k1, k2)) in LARGE]
PART = {}
for k1, k2 in PAIRS:
    PART.setdefault(k1, []).append(k2)
T7 = {"a": ((4, 2, 2, 0, 0, 0, 0), (0, 0, 0, 2, 2, 2, 2), (0, 0, 0, 2, 2, 2, 2)),
      "b": ((2, 1, 1, 1, 1, 1, 1),) * 3,
      "c": ((8, 0, 0, 0, 0, 0, 0),) * 3}

def digits_from_way(rng, k, perm_cols=True):
    # for each class of eight a list of eight residues, k_j(c) of them equal to c
    ncol = len(k[0])
    cols = list(range(ncol))
    if perm_cols:
        rng.shuffle(cols)
    out = []
    for row in k:
        r = []
        for c in range(ncol):
            r += [cols[c]] * row[c]
        rng.shuffle(r)
        out.append(r)
    return out

def draw(rng, kind):
    n5 = rng.choice((5, 25, 25))
    n7 = rng.choice((1, 7, 7, 7, 49))
    n11 = rng.choice((1, 1, 1, 1, 11))
    n3 = rng.choice((3, 3, 3, 9, 9))
    j0 = 1 if n3 == 3 else rng.choice((1, 2))
    n = n3 * n5 * n7 * n11
    # the way at 5
    if kind == "two":
        k1 = rng.choice(list(PART))
        k = [k1, rng.choice(PART[k1]), rng.choice(PART[k1])]
    elif kind == "three":
        while True:
            k1 = rng.choice(list(PART))
            k2 = rng.choice(PART[k1]); k3 = rng.choice(PART[k1])
            if lst(add(k2, k3)) in LARGE:
                break
        k = [k1, k2, k3]
    elif kind == "one":
        while True:
            k1, k2 = rng.choice(PAIRS)
            k3 = rng.choice(ROWS)
            if lst(add(k1, k3)) not in LARGE and lst(add(k2, k3)) not in LARGE:
                break
        k = [k1, k2, k3]
    elif kind == "none":
        while True:
            k = [rng.choice(ROWS) for _ in range(3)]
            if rng.random() < 0.7 and not all(x % 2 == 0 and x > 0 for x in add(*k)):
                continue
            if all(lst(add(k[a], k[b])) not in LARGE for a, b in ((0, 1), (0, 2), (1, 2))):
                break
    elif kind == "f":
        k = [(8, 0, 0, 0, 0), (8, 0, 0, 0, 0), (0, 2, 2, 2, 2)]
    elif kind == "top":
        k = [(0, 0, 0, 0, 8), (2, 2, 2, 2, 0), (2, 2, 2, 2, 0)]
    elif kind == "near":
        # one or two elements moved off a way with two large unions
        k1 = rng.choice(list(PART))
        k = [list(k1), list(rng.choice(PART[k1])), list(rng.choice(PART[k1]))]
        for _ in range(rng.choice((1, 2))):
            j = rng.randrange(3)
            src = [c for c in range(5) if k[j][c] > 0]
            c = rng.choice(src); c2 = rng.randrange(5)
            k[j][c] -= 1; k[j][c2] += 1
        k = [tuple(x) for x in k]
    elif kind == "twogroups":
        return draw_two(rng)
    elif kind == "fives":
        return draw_fives(rng)
    else:
        k = [rng.choice(ROWS) for _ in range(3)]
    rows = list(k)
    rng.shuffle(rows)
    first = digits_from_way(rng, rows)
    # the second digit of 5
    second = [[0] * 8 for _ in range(3)]
    if n5 == 25:
        mode = rng.choice(("zero", "pool", "plan", "plan", "pairs"))
        if kind == "f":
            mode = rng.choice(("plan", "plan", "pool", "zero"))
        if mode == "pool":
            pl = rng.sample(range(5), rng.choice((2, 3)))
            second = [[rng.choice(pl) for _ in range(8)] for _ in range(3)]
        elif mode == "pairs":
            for j in range(3):
                for c in range(5):
                    ii = [t for t in range(8) if first[j][t] == c]
                    for a in range(0, len(ii) - 1, 2):
                        v = rng.randrange(5)
                        second[j][ii[a]] = v; second[j][ii[a + 1]] = v
        elif mode == "plan":
            # inside the class of 5 with the most elements: a way of the second level for two of the classes of eight
            tot = Counter(x for j in range(3) for x in first[j])
            c = tot.most_common(1)[0][0]
            js = [j for j in range(3) if first[j].count(c) == 8]
            if len(js) >= 2:
                ka, kb = rng.choice(PAIRS)
                for j, kk in zip(js[:2], (ka, kb)):
                    second[j] = digits_from_way(rng, [kk], perm_cols=False)[0]
                if len(js) == 3:
                    second[js[2]] = digits_from_way(rng, [rng.choice(PART[ka])], perm_cols=False)[0]
            else:
                for j in range(3):
                    for t in range(8):
                        if first[j][t] == c:
                            second[j][t] = rng.randrange(5)
    r5 = [[first[j][t] + 5 * second[j][t] for t in range(8)] for j in range(3)]
    # modulo 7
    r7 = [[0] * 8 for _ in range(3)]
    if n7 == 7:
        mode = rng.choice(("a", "a", "b", "pairs", "pool", "c"))
        if mode in T7:
            rows7 = list(T7[mode])
            rng.shuffle(rows7)
            r7 = digits_from_way(rng, rows7)
            if rng.random() < 0.5:
                # keep the pairs of 5 together where the way allows: sort both lists so that equal residues meet
                for j in range(3):
                    order = sorted(range(8), key=lambda t: r5[j][t])
                    vals = sorted(r7[j])
                    for t, v in zip(order, vals):
                        r7[j][t] = v
        elif mode == "pairs":
            for j in range(3):
                order = sorted(range(8), key=lambda t: r5[j][t])
                for a in range(0, 8, 2):
                    v = rng.randrange(7)
                    r7[j][order[a]] = v; r7[j][order[a + 1]] = v
        else:
            pl = rng.sample(range(7), 3)
            r7 = [[rng.choice(pl) for _ in range(8)] for _ in range(3)]
    if n7 == 49 and rng.random() < 0.7:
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

TWO = [  # residues modulo 25 of the three classes: B in two classes modulo 5, unions with N_5 not empty that are not large
    ([0] * 7 + [1], [0] * 7 + [1], [5, 10, 15, 20, 6, 11, 16, 21]),
    ([0] * 6 + [1, 1], [0] * 6 + [1, 1], [5, 5, 10, 10, 15, 15, 20, 20]),
    ([0] * 5 + [5] * 3, [0] * 5 + [5] * 3, [10, 15, 20, 1, 6, 11, 16, 21]),
    ([0] * 5 + [1] * 3, [0] * 5 + [1] * 3, [5, 10, 15, 20, 6, 11, 16, 21]),
    ([0] * 3 + [5] * 3 + [10, 1], [0] * 3 + [5] * 3 + [10, 1], [10, 10, 15, 20, 6, 11, 16, 21]),
    ([0] * 4 + [5] * 2 + [1, 1], [0] * 4 + [5] * 2 + [1, 1], [5, 5, 10, 10, 15, 15, 20, 20]),
    ([0] * 4 + [1] * 4, [0] * 4 + [1] * 4, [5, 5, 10, 10, 15, 15, 20, 20]),
    ([0] * 7 + [1], [0] * 5 + [1] * 3, [5, 10, 15, 20, 6, 11, 16, 21]),
    ([0] * 8, [0] * 6 + [1, 1], [5, 5, 10, 10, 15, 15, 20, 20]),
    ([0] * 7 + [1], [5, 10, 15, 20, 6, 11, 16, 21], [0] * 3 + [1] * 5),
]

def draw_two(rng):
    n7 = rng.choice((1, 1, 7, 7))
    n3 = rng.choice((3, 3, 9))
    n = n3 * 25 * n7
    t = rng.choice(TWO)
    r5 = [list(x) for x in t]
    rng.shuffle(r5)
    for _ in range(rng.choice((0, 0, 1, 1, 2))):
        j = rng.randrange(3); a = rng.randrange(8)
        r5[j][a] = rng.choice((0, 1)) + 5 * rng.randrange(5)
    r7 = [[0] * 8 for _ in range(3)]
    if n7 == 7:
        mode = rng.choice(("a", "b", "b", "pool"))
        if mode in T7:
            rows7 = list(T7[mode]); rng.shuffle(rows7)
            r7 = digits_from_way(rng, rows7)
        else:
            pl = rng.sample(range(7), 3)
            r7 = [[rng.choice(pl) for _ in range(8)] for _ in range(3)]
    if n3 == 3:
        r3 = [[j] * 8 for j in range(3)]
    else:
        r3 = [[j + 3 * rng.randrange(3) for _ in range(8)] for j in range(3)]
    X = [build(n, r3[j], r5[j], r7[j]) for j in range(3)]
    return X, n

FIVES = (5, 5, 2, 2, 2)
FPAIRS = [(k1, k2) for k1 in ROWS for k2 in ROWS if lst(add(k1, k2)) == FIVES]
FPART = {}
for _k1, _k2 in FPAIRS:
    FPART.setdefault(_k1, []).append(_k2)

def draw_fives(rng):
    # ways with one, two or three unions that are one full group (5,5,2,2,2) at level 1 of 5
    mode = rng.choice(("one", "one", "two", "two", "two", "three"))
    if mode == "one":
        while True:
            k1, k2 = rng.choice(FPAIRS)
            k3 = rng.choice(ROWS)
            if all(lst(add(a, b)) not in LARGE and lst(add(a, b)) != FIVES for a, b in ((k1, k3), (k2, k3))):
                break
        k = [k1, k2, k3]
    elif mode == "two":
        k1 = rng.choice(list(FPART))
        k = [k1, rng.choice(FPART[k1]), rng.choice(FPART[k1])]
    else:
        while True:
            k1 = rng.choice(list(FPART))
            k2 = rng.choice(FPART[k1]); k3 = rng.choice(FPART[k1])
            if lst(add(k2, k3)) == FIVES:
                break
        k = [k1, k2, k3]
    n5 = rng.choice((5, 25, 25, 25))
    n7 = rng.choice((1, 7, 7))
    n = 3 * n5 * n7
    first = []
    for row in k:
        r = []
        for c in range(5):
            r += [c] * row[c]
        first.append(r)
    second = [[0] * 8 for _ in range(3)]
    if n5 == 25:
        md = rng.choice(("fit", "fit", "fit", "pool", "zero"))
        if md == "fit":
            # one fives union: its classes of five get five different second digits, its classes of two one digit each
            fu = [(a, b) for a, b in ((0, 1), (0, 2), (1, 2)) if lst(add(k[a], k[b])) == FIVES]
            a, b = rng.choice(fu)
            for c in range(5):
                els = [(j, t) for j in (a, b) for t in range(8) if first[j][t] == c]
                rng.shuffle(els)
                if len(els) == 5:
                    for dgt, (j, t) in enumerate(els):
                        second[j][t] = dgt
                else:
                    dgt = rng.randrange(5)
                    for (j, t) in els:
                        second[j][t] = dgt
            o = 3 - a - b
            how = rng.choice(("same", "random", "zero"))
            for t in range(8):
                second[o][t] = 0 if how == "zero" else rng.randrange(5)
            if how == "same":
                # the third class copies, class by class, digits of the elements of the union in the same class
                for c in range(5):
                    src = [second[j][t] for j in (a, b) for t in range(8) if first[j][t] == c]
                    for t in range(8):
                        if first[o][t] == c and src:
                            second[o][t] = rng.choice(src)
        elif md == "pool":
            pl = rng.sample(range(5), 2)
            second = [[rng.choice(pl) for _ in range(8)] for _ in range(3)]
    r5 = [[first[j][t] + 5 * second[j][t] for t in range(8)] for j in range(3)]
    order = list(range(3))
    rng.shuffle(order)
    r7 = [[0] * 8 for _ in range(3)]
    if n7 == 7:
        mode7 = rng.choice(("a", "b", "b", "pool"))
        if mode7 in T7:
            rows7 = list(T7[mode7]); rng.shuffle(rows7)
            r7 = digits_from_way(rng, rows7)
        else:
            pl = rng.sample(range(7), 3)
            r7 = [[rng.choice(pl) for _ in range(8)] for _ in range(3)]
    X = [build(n, [order[j]] * 8, r5[j], r7[j]) for j in range(3)]
    X = [X[order.index(c)] for c in range(3)]
    return X, n

def battery(seed, secs, kinds):
    rng = random.Random(seed)
    t0 = time.time()
    tally = Counter(); bykind = Counter()
    mx = dict(S=0, Snone=0, Sone=0, Stwo=0, nU_notlarge=0, S5=0, rest_heavy=0, out=0)
    near = Counter(); eqb = Counter(); moduli = Counter(); mxf = {}
    best = None
    count = 0
    while time.time() - t0 < secs:
        kind = kinds[count % len(kinds)]
        X, n = draw(rng, kind)
        r = analyse(X, n, verbose=False)
        count += 1
        bykind[kind] += 1
        tally["%d large" % r["nlarge"]] += 1
        tally["%d fives" % r["nfives"]] += 1
        if r["nlarge"] == 0:
            kf = "largest S' with no union large and %d fives" % r["nfives"]
            mxf[kf] = max(mxf.get(kf, 0), r["S"])
        for pq, v in r["fives"].items():
            kf = "largest |N'| of a fives union" if v is not None else ("largest |N'| of a union neither large nor fives" if r["large"][pq] is None else None)
            if kf:
                mxf[kf] = max(mxf.get(kf, 0), r["nU"][pq])
        if r["nlarge"] >= 2:
            levs = sorted(v[0] for v in r["large"].values() if v is not None)
            tally["large unions at the levels %s" % levs] += 1
            for kd in set(b[0] for b in r["bounds"]):
                tally["third union of kind " + kd] += 1
        if r["info"].get("heavy"):
            tally["heavy"] += 1
        if r["S5"] is not None:
            tally["B in five classes at a level of 5"] += 1
            mx["S5"] = max(mx["S5"], r["S5"])
        if any(len(set(x)) == 8 for x in X) or len(set(X[0] + X[1] + X[2])) > 16:
            tally["with single elements (more than sixteen different elements)"] += 1
        if n % 25 == 0 and len(set(b % 25 for b in X[0] + X[1] + X[2])) > len(set(b % 5 for b in X[0] + X[1] + X[2])):
            tally["second digits of 5 in use"] += 1
        if r["S"] > 0:
            tally["S' > 0"] += 1
        if r["S"] > r["S5"] if r["S5"] is not None else r["S"] > 0:
            tally["S' beyond the part at 3^j0 5^i"] += 1
        key = {0: "Snone", 1: "Sone"}.get(r["nlarge"], "Stwo")
        mx[key] = max(mx[key], r["S"])
        for pq, v in r["large"].items():
            if v is None:
                mx["nU_notlarge"] = max(mx["nU_notlarge"], r["nU"][pq])
        moduli[n] += 1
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
            mx["S"] = r["S"]; best = (r["S"], n, X, r["info"]["kind"], r["P"], r["bounds"])
        if count % 20 == 0:
            print("  ...", count, "multisets,", round(time.time() - t0), "s; largest S'", mx, flush=True)
    print("battery: seed", seed, ";", count, "multisets of the row counted over all 16777216 signings in", round(time.time() - t0), "s; by kind drawn:",
          sorted(bykind.items()), "; what they were:", sorted(tally.items()))
    print("   every clause of lib888.analyse asserted on each; no assertion failed")
    print("   largest |S'|: no large union", mx["Snone"], "; one", mx["Sone"], "; two or three", mx["Stwo"], "; largest |N'| of a union that is not large", mx["nU_notlarge"],
          "; largest part of S' at 3^j0 5^i", mx["S5"])
    print("   largest number of signings of S' not bad at 3^j0 5^i in a heavy multiset:", mx["rest_heavy"], "; largest number of bad signings outside F_0:", mx["out"])
    print("   largest P_j / (bound of the lemma for P_j), by the number of large unions (2 = two or three):", sorted(near.items()), "; equalities:", sorted(eqb.items()))
    print("   fives:", sorted(mxf.items()))
    print("   moduli:", sorted(moduli.items()))
    print("   the multiset with the largest |S'|:", best)

if __name__ == "__main__":
    what = sys.argv[1]
    if what == "selftest":
        selftest()
    elif what == "x":
        remark_x()
    elif what == "battery":
        kinds = sys.argv[4].split(",") if len(sys.argv) > 4 else ["two", "three", "one", "none", "f", "top", "near", "rand"]
        battery(int(sys.argv[2]), float(sys.argv[3]), kinds)
