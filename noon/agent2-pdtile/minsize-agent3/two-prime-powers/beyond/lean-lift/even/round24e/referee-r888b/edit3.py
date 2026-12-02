s = open("run888.py").read()
old = """    elif kind == "twogroups":
        return draw_two(rng)
"""
new = """    elif kind == "twogroups":
        return draw_two(rng)
    elif kind == "fives":
        return draw_fives(rng)
"""
assert old in s
s = s.replace(old, new)
old2 = "def battery(seed, secs, kinds):"
new2 = '''FIVES = (5, 5, 2, 2, 2)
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

def battery(seed, secs, kinds):'''
assert old2 in s
s = s.replace(old2, new2)
old3 = """        tally["%d large" % r["nlarge"]] += 1
"""
new3 = """        tally["%d large" % r["nlarge"]] += 1
        tally["%d fives" % r["nfives"]] += 1
        if r["nlarge"] == 0:
            kf = "largest S' with no union large and %d fives" % r["nfives"]
            mxf[kf] = max(mxf.get(kf, 0), r["S"])
        for pq, v in r["fives"].items():
            kf = "largest |N'| of a fives union" if v is not None else ("largest |N'| of a union neither large nor fives" if r["large"][pq] is None else None)
            if kf:
                mxf[kf] = max(mxf.get(kf, 0), r["nU"][pq])
"""
assert old3 in s
s = s.replace(old3, new3)
old4 = """    near = Counter(); eqb = Counter(); moduli = Counter()
"""
new4 = """    near = Counter(); eqb = Counter(); moduli = Counter(); mxf = {}
"""
assert old4 in s
s = s.replace(old4, new4)
old5 = """    print("   moduli:", sorted(moduli.items()))
"""
new5 = """    print("   fives:", sorted(mxf.items()))
    print("   moduli:", sorted(moduli.items()))
"""
assert old5 in s
s = s.replace(old5, new5)
open("run888.py", "w").write(s)
print("edited")
