# Referee h24b: built multisets, counted exactly with my own counter (mycount.py), clauses asserted in mylib.analyse.
import random, sys, time
import numpy as np
import mycount as mc
import mylib as ml

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n

def spread(sizes, nres):
    # one residue (out of nres) for each element: class sizes as given, random distinct residues, random order
    cs = rng.sample(range(nres), len(sizes))
    out = []
    for s, c in zip(sizes, cs):
        out += [c] * s
    rng.shuffle(out)
    return out

def five_level2(groups):
    # groups: list of lists of subclass sizes; at most five groups; group j in a class modulo 5, subclasses by the second digit
    assert len(groups) <= 5
    cls = rng.sample(range(5), len(groups))
    out = []
    for g, c in zip(groups, cls):
        ds = rng.sample(range(5), len(g))
        for s, d in zip(g, ds):
            out += [c + 5 * d] * s
    return out

def five_level3(groups):
    # groups in classes modulo 25, at most four classes modulo 5 and at most four classes modulo 25 in each: levels 1, 2 not live
    assert len(groups) <= 16
    slots = [(a, b) for a in rng.sample(range(5), 4) for b in rng.sample(range(5), 4)]
    rng.shuffle(slots)
    out = []
    for g, (a, b) in zip(groups, slots):
        ds = rng.sample(range(5), len(g))
        for s, d in zip(g, ds):
            out += [a + 5 * b + 25 * d] * s
    return out

S7 = [4, 4, 4, 4, 4, 2, 2]
S11 = [4] + [2] * 10

def show(tag, B, n, want=None, **kw):
    t0 = time.time()
    o = ml.analyse(B, n)
    line = "%s | Z_%d | case %s | level %s | S = %s | P = %s | |A| = %d | |N'| = %d | bound %s | heavy %s | %.1fs | B = %s" % (
        tag, n, o["case"], o.get("i"), o.get("S"), o.get("P"), o["A"], o["N"], o["bound"], o["heavy"], time.time() - t0, sorted(B))
    print(line, flush=True)
    if want is not None:
        assert o["N"] == want, (tag, o["N"], want)
    return o

mode = sys.argv[2] if len(sys.argv) > 2 else "all"

if mode in ("all", "authors"):
    # the author's printed multisets, with my counter
    A = [
     (1925, 17440, [90, 170, 210, 250, 421, 430, 435, 440, 455, 695, 850, 910, 940, 955, 970, 1000, 1045, 1315, 1555, 1635, 1671, 1725, 1855, 1905]),
     (1925, 16456, [130, 155, 215, 275, 335, 430, 465, 535, 565, 835, 875, 890, 1050, 1050, 1245, 1261, 1355, 1485, 1511, 1790, 1875, 1890, 1895, 1900]),
     (1925, 16392, [165, 190, 270, 300, 560, 565, 580, 585, 615, 635, 665, 741, 830, 845, 920, 925, 1080, 1190, 1255, 1260, 1415, 1615, 1716, 1795]),
     (1925, 11016, [0, 45, 310, 510, 561, 615, 645, 655, 836, 861, 920, 930, 1036, 1086, 1236, 1285, 1455, 1540, 1611, 1780, 1825, 1845, 1860, 1886]),
     (21175, 17438, [250, 2235, 3385, 4375, 4875, 6245, 7460, 7730, 9330, 9935, 10815, 11640, 11871, 11921, 12185, 13070, 13230, 13285, 13290, 14830, 15215, 16145, 16970, 18625]),
    ]
    for n, want, B in A:
        show("author's multiset", B, n, want)

if mode in ("all", "top"):
    # the record of N24 (heavy), to test the counter: 30928 on Z_385
    r5 = spread([6, 6, 4, 4, 4], 5)
    B = [crt((a, b, c), (5, 7, 11)) for a, b, c in zip(r5, spread(S7, 7), spread(S11, 11))]
    show("N24's record structure (heavy)", B, 385, 30928)
    for H, want in (([6, 4, 4, 4, 4], 17440), ([6, 6, 4, 4, 2], 16456), ([8, 4, 4, 4, 2], 16392)):
        for rep in range(2):
            r5 = five_level2([H, [2]])
            B = [crt((a, b, c), (25, 7, 11)) for a, b, c in zip(r5, spread(S7, 7), spread(S11, 11))]
            show("built: ((%s); 2) with (4^5,2^2) at 7 and (4,2^10) at 11" % ",".join(map(str, H)), B, 1925, want)
    r5 = five_level2([[6, 4, 4, 4, 4], [2]])
    B = [crt((a, b), (25, 7)) for a, b in zip(r5, spread(S7, 7))]
    show("built: ((6,4,4,4,4); 2) with (4^5,2^2) at 7, modulus prime to 11", B, 175, 17432)
    r5 = five_level2([[6, 4, 4, 4, 4], [2]])
    B = [crt((a, c), (25, 11)) for a, c in zip(r5, spread(S11, 11))]
    show("built: ((6,4,4,4,4); 2) with (4,2^10) at 11, modulus prime to 7", B, 275, 15392)
    # 17438: second level of 11: two classes modulo 11 (13 and 11 elements), (3,1^10) and (1^11) modulo 121
    r5 = five_level2([[6, 4, 4, 4, 4], [2]])
    c1, c2 = rng.sample(range(11), 2)
    r121 = [c1 + 11 * d for d in rng.sample(range(11), 11)]
    r121 = r121 + [r121[0], r121[0]] + [c2 + 11 * d for d in range(11)]
    rng.shuffle(r121)
    B = [crt((a, b, c), (25, 7, 121)) for a, b, c in zip(r5, spread(S7, 7), r121)]
    show("built: ((6,4,4,4,4); 2), (4^5,2^2) at 7, (3,1^10)+(1^11) at the second level of 11", B, 21175, 17438)

if mode in ("all", "cases"):
    full7 = lambda: spread(S7, 7)
    full11 = lambda: spread(S11, 11)
    def b1925(groups):
        r5 = five_level2(groups)
        return [crt((a, b, c), (25, 7, 11)) for a, b, c in zip(r5, full7(), full11())]
    show("E+: (4,4,4,2,2) with a class of eight", b1925([[4, 4, 4, 2, 2], [8]]), 1925, 11016)
    show("E+: (4,4,2,2,2) with a class of ten", b1925([[4, 4, 2, 2, 2], [10]]), 1925)
    show("E+: (2,2,2,2,2) with a class of fourteen", b1925([[2, 2, 2, 2, 2], [14]]), 1925)
    show("O24: (15,1^4)+(1^5)", b1925([[15, 1, 1, 1, 1], [1, 1, 1, 1, 1]]), 1925)
    show("M: (13,3,1^3)+(1^5)", b1925([[13, 3, 1, 1, 1], [1, 1, 1, 1, 1]]), 1925)
    show("M: (13,1^4)+(3,1^4)", b1925([[13, 1, 1, 1, 1], [3, 1, 1, 1, 1]]), 1925)
    show("M: (1^5)+(1^5)+(2^5) with a class of four (an even full group beside two odd ones, four groups)",
         b1925([[1] * 5, [1] * 5, [2] * 5, [4]]), 1925)
    show("M: (9,1^4)+(1^5) with three classes of two in ONE group (three groups)", b1925([[9, 1, 1, 1, 1], [1] * 5, [2, 2, 2]]), 1925)
    show("V: (4,4,2,2,2)+(2,2,2,2,2)", b1925([[4, 4, 2, 2, 2], [2, 2, 2, 2, 2]]), 1925, 3688)
    show("V: (6,2,2,2,2)+(2,2,2,2,2)", b1925([[6, 2, 2, 2, 2], [2, 2, 2, 2, 2]]), 1925)
    show("C5: (9,1^4)+(1^5) with three classes of two in three groups", b1925([[9, 1, 1, 1, 1], [1] * 5, [2], [2], [2]]), 1925)
    show("C5: (1^5)+(1^5) with classes 10, 2, 2 in three groups", b1925([[1] * 5, [1] * 5, [10], [2], [2]]), 1925)
    for g in ([[7, 3, 1, 1, 1], [1] * 5, [2], [2], [2]], [[7, 1, 1, 1, 1], [3, 1, 1, 1, 1], [2], [2], [2]],
              [[7, 1, 1, 1, 1], [1] * 5, [4], [2], [2]], [[3, 1, 1, 1, 1], [1] * 5, [8], [2], [2]], [[1] * 5, [1] * 5, [8], [4], [2]]):
        show("C: %s (Tool 1: 1680)" % g, b1925(g), 1925)
    # C with more than five groups: level 3 on Z_9625 = 125 * 7 * 11
    for g in ([[1] * 5, [1] * 5, [2], [2], [2], [2], [2], [2], [2]], [[3, 1, 1, 1, 1], [1] * 5, [4], [2], [2], [2], [2], [2]],
              [[1] * 5, [1] * 5, [1] * 5, [1] * 5, [2], [2]], [[5, 1, 1, 1, 1], [1] * 5, [2, 2], [2], [2], [2, 2]]):
        r5 = five_level3(g)
        B = [crt((a, b, c), (125, 7, 11)) for a, b, c in zip(r5, full7(), full11())]
        show("C at level 3: %s" % g, B, 9625)
    # (a): no pure signing: (15,4,1^5) at 7 with (20,1,1,1,1) at 5 (the class of four of 7 with one single element is (1^5) at 5)
    r7 = [0] * 15 + [1] * 4 + [2, 3, 4, 5, 6]
    r5 = [0] * 15 + [1, 2, 3, 4] + [0] * 5
    B = [crt((a, b), (5, 7)) for a, b in zip(r5, r7)]
    show("(a): (15,4,1^5) at 7, (20,1,1,1,1) at 5", B, 35)
    B = [crt((a, b, c), (5, 7, 11)) for a, b, c in zip(r5, r7, full11())]
    show("(a): the same with (4,2^10) at 11", B, 385)
print("done: no assertion failed")
