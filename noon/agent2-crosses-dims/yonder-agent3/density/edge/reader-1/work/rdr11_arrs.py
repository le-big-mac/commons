# Reader, eleventh look: arrangements for the test on single boxes: tilings, arrangements filled at random, and
# arrangements made to be dense where a box could gain (corners, faces, edges), each recounted from the definition.
# usage: python -I -B rdr11_arrs.py OUT.json COUNT3-3-6.json COUNT3-7-8.json BEAM66.json PLATEAU-C.jsonl m,n,h [m,n,h ...]
import sys, json, random, itertools
out, F36, F78, BEAM, PLATEAU = sys.argv[1:6]
OFF = [d for d in itertools.product(range(-2, 3), repeat=3) if 0 < abs(d[0]) + abs(d[1]) + abs(d[2]) <= 2]
LAT = [(1, a, b) for a in range(1, 7) for b in range(1, 7) if len({0, 1, 6, a, 7 - a, b, 7 - b}) == 7]
assert len(LAT) == 8
known = {}
for fn in (F36, F78):
    for side, rec in json.load(open(fn)).items(): known[int(side)] = [tuple(c) for c in rec["centres"]]
beam = json.load(open(BEAM)); BEAMC = [tuple(c) for c in beam["centres"]]; BEAMP = beam["period"]
plateau = [json.loads(l) for l in open(PLATEAU)]


def free(c, S):
    return c not in S and not any((c[0] + d[0], c[1] + d[1], c[2] + d[2]) in S for d in OFF)


def fill(N, start, rng):
    """the cells of start that fit (in the order given), then cells in random order until none can be added"""
    S = set()
    for c in start:
        if all(0 <= c[i] < N[i] for i in range(3)) and free(c, S): S.add(c)
    cells = list(itertools.product(range(N[0]), range(N[1]), range(N[2]))); rng.shuffle(cells)
    for c in cells:
        if free(c, S): S.add(c)
    return sorted(S)


def valid(N, C):
    S = set(C)
    return len(S) == len(C) and all(0 <= c[i] < N[i] for c in C for i in range(3)) and all(free(c, S - {c}) for c in C)


def mirrored(C, side, flips):
    return [tuple(side - 1 - c[i] if flips[i] else c[i] for i in range(3)) for c in C]


OUT = {}
for arg in sys.argv[6:]:
    N = tuple(int(v) for v in arg.split(",")); rng = random.Random(11 * N[0] + 7 * N[1] + N[2])
    cells = list(itertools.product(range(N[0]), range(N[1]), range(N[2])))
    A = []
    for lat in LAT:
        for s in range(7):
            A.append(("the tiling %s, shift %d" % (lat, s), [c for c in cells if (lat[0] * c[0] + lat[1] * c[1] + lat[2] * c[2]) % 7 == s]))
    for k in range(6):
        A.append(("filled at random, %d" % k, fill(N, [], rng)))
    for k in range(4):
        l1, l2 = rng.sample(LAT, 2); s1, s2 = rng.randrange(7), rng.randrange(7); ax = k % 3; half = N[ax] // 2
        start = [c for c in cells if c[ax] < half and (l1[0] * c[0] + l1[1] * c[1] + l1[2] * c[2]) % 7 == s1] + [c for c in cells if c[ax] >= half and (l2[0] * c[0] + l2[1] * c[1] + l2[2] * c[2]) % 7 == s2]
        A.append(("two tilings in the two halves across the axis %d, then filled" % ax, fill(N, start, rng)))
    # dense at the corners
    for side in (8, 7, 6):
        A.append(("the most of the cube of side %d in one corner, then filled" % side, fill(N, known[side], rng)))
        far = [tuple(N[i] - 1 - c[i] for i in range(3)) for c in known[side]]
        A.append(("the most of the cube of side %d in two opposite corners, then filled" % side, fill(N, known[side] + far, rng)))
    for side in (5, 4):
        start = []
        for fl in itertools.product((0, 1), repeat=3):
            start += [tuple(N[i] - 1 - c[i] if fl[i] else c[i] for i in range(3)) for c in known[side]]
        A.append(("the most of the cube of side %d in all eight corners, then filled" % side, fill(N, start, rng)))
    A.append(("the eight corner cells, then filled", fill(N, [tuple((N[i] - 1) * f[i] for i in range(3)) for f in itertools.product((0, 1), repeat=3)], rng)))
    # dense at the faces
    for ax in range(3):
        o = [i for i in range(3) if i != ax]
        A.append(("one layer of the packing of the plane on the face across the axis %d, then filled" % ax, fill(N, [c for c in cells if c[ax] == 0 and (c[o[0]] + 2 * c[o[1]]) % 5 == 0], rng)))
        A.append(("the packing of two layers on the face across the axis %d, then filled" % ax, fill(N, [c for c in cells if c[ax] <= 1 and (c[o[0]] + 2 * c[o[1]] + 3 * c[ax]) % 6 == 0], rng)))
    allfaces = [c for c in cells if any(c[ax] in (0, N[ax] - 1) for ax in range(3)) and (c[0] + 2 * c[1] + 3 * c[2]) % 5 == 0]
    A.append(("a pattern of five on all six faces, then filled", fill(N, allfaces, rng)))
    # dense at the edges: the known arrangement of the beam of 6 by 6 columns along an edge
    for ax in range(3):
        o = [i for i in range(3) if i != ax]
        start = []
        for z in range(N[ax]):
            for (x, y, zz) in BEAMC:
                if zz == z % BEAMP:
                    c = [0, 0, 0]; c[o[0]] = x; c[o[1]] = y; c[ax] = z; start.append(tuple(c))
        A.append(("the beam of 6 by 6 along the edge of the axis %d, then filled" % ax, fill(N, start, rng)))
        four = []
        for f0 in (0, 1):
            for f1 in (0, 1):
                for c in start:
                    d = list(c)
                    if f0: d[o[0]] = N[o[0]] - 1 - d[o[0]]
                    if f1: d[o[1]] = N[o[1]] - 1 - d[o[1]]
                    four.append(tuple(d))
        A.append(("the beam of 6 by 6 along all four edges of the axis %d, then filled" % ax, fill(N, four, rng)))
    # what the searches of the sixth addendum wrote for the cube of this side
    if N[0] == N[1] == N[2]:
        best = sorted([d for d in plateau if d["m"] == N[0]], key=lambda d: -d["found"])[:6]
        for d in best: A.append(("the third search of the sixth addendum, %d centres" % d["found"], [tuple(c) for c in d["centres"]]))
    A.append(("empty", []))
    for name, C in A: assert valid(N, C), name
    OUT[arg] = [[name, [list(c) for c in C]] for name, C in A]
    sizes = sorted(len(C) for name, C in A)
    print("box %s: %d arrangements, each recounted; from %d to %d centres; a seventh of the cells %.2f; the six largest: %s" % (arg, len(A), sizes[0], sizes[-1], N[0] * N[1] * N[2] / 7, sizes[-6:]))
json.dump(OUT, open(out, "w"))
