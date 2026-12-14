# Reader's trials of the reckoning on arrangements of the reader's own making.
# usage: python -I -B rdr_trials.py TABLE REFDIR [solver-json ...]
import sys, os, json, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr_boxlib as bl

tab = bl.Table(sys.argv[1])
REF = sys.argv[2]
EXTRA = sys.argv[3:]
print("table: S", tab.S, "Lambda", tab.LAM, "S*g", tab.g2, "S*f", tab.f2, "S*K_face", tab.K2)


def near(Cs, c):
    x, y, z = c
    for dx in range(-2, 3):
        for dy in range(-2 + abs(dx), 3 - abs(dx)):
            r = 2 - abs(dx) - abs(dy)
            for dz in range(-r, r + 1):
                if (x + dx, y + dy, z + dz) in Cs:
                    return True
    return False


def greedy(dims, order, start=()):
    Cs = set(start)
    for c in order:
        if not near(Cs, c):
            Cs.add(c)
    return Cs


def cells(dims):
    return [(x, y, z) for x in range(1, dims[0] + 1) for y in range(1, dims[1] + 1) for z in range(1, dims[2] + 1)]


def nfaces(dims, c):
    return sum((c[k] == 1) + (c[k] == dims[k]) for k in range(3))


def gen_random(dims, seed):
    rng = random.Random(seed)
    o = cells(dims)
    rng.shuffle(o)
    return greedy(dims, o)


def gen_surface_first(dims, seed):
    rng = random.Random(seed)
    o = cells(dims)
    rng.shuffle(o)
    o.sort(key=lambda c: -nfaces(dims, c))
    return greedy(dims, o)


def gen_inside_first(dims, seed):
    rng = random.Random(seed)
    o = cells(dims)
    rng.shuffle(o)
    o.sort(key=lambda c: min(min(c[k] - 1, dims[k] - c[k]) for k in range(3)), reverse=True)
    return greedy(dims, o)


def gen_lex(dims, perm):
    o = cells(dims)
    o.sort(key=lambda c: (c[perm[0]], c[perm[1]], c[perm[2]]))
    return greedy(dims, o)


def gen_tiling(dims, coef, t):
    return set(c for c in cells(dims) if (coef[0] * c[0] + coef[1] * c[1] + coef[2] * c[2] + t) % 7 == 0)


def gen_two_layer_faces(dims, seed):
    """the two-layer packing (x + 2y + 3z a multiple of 6) laid in the two outermost layers of the
    faces, one face after another where it still fits, then the rest filled at random"""
    rng = random.Random(seed)
    Cs = set()
    faces = [(a, s) for a in range(3) for s in (0, 1)]
    rng.shuffle(faces)
    for (a, s) in faces:
        b, c = [k for k in range(3) if k != a]
        o = []
        for p in range(1, dims[b] + 1):
            for q in range(1, dims[c] + 1):
                for d in (1, 2):
                    if (p + 2 * q + 3 * d) % 6 == 0:
                        cell = [0, 0, 0]
                        cell[a] = d if s == 0 else dims[a] + 1 - d
                        cell[b] = p
                        cell[c] = q
                        o.append(tuple(cell))
        Cs = greedy(dims, o, Cs)
    o = cells(dims)
    rng.shuffle(o)
    return greedy(dims, o, Cs)


def gen_one_layer_faces(dims, seed):
    """the one-layer packing (x + 2y a multiple of 5) on the faces, then the rest at random"""
    rng = random.Random(seed)
    Cs = set()
    faces = [(a, s) for a in range(3) for s in (0, 1)]
    rng.shuffle(faces)
    for (a, s) in faces:
        b, c = [k for k in range(3) if k != a]
        o = []
        for p in range(1, dims[b] + 1):
            for q in range(1, dims[c] + 1):
                if (p + 2 * q) % 5 == 0:
                    cell = [0, 0, 0]
                    cell[a] = 1 if s == 0 else dims[a]
                    cell[b] = p
                    cell[c] = q
                    o.append(tuple(cell))
        Cs = greedy(dims, o, Cs)
    o = cells(dims)
    rng.shuffle(o)
    return greedy(dims, o, Cs)


def gen_sparse(dims, seed, keep):
    rng = random.Random(seed)
    C = gen_random(dims, seed)
    return set(c for c in C if rng.random() < keep)


n_done = 0
n_fail = 0
worst = {}
kinds = {}


def trial(name, dims, C):
    global n_done, n_fail
    r = bl.analyse(tab, tuple(dims), C)
    n_done += 1
    kinds[name.split(":")[0]] = kinds.get(name.split(":")[0], 0) + 1
    if r["fail"]:
        n_fail += 1
        print("FAILURE", name, dims, r["fail"][:5])
    for k, v in r.items():
        if k in ("fail", "centres", "sumL"):
            continue
        if k == "thm6_room":
            if k not in worst or v < worst[k][0]:
                worst[k] = (v, name, tuple(dims))
        elif k not in worst or v > worst[k][0]:
            worst[k] = (v, name, tuple(dims))
    print("%-34s %-14s centres %5d  7|C|-mnh %5d  sum L %9.3f  gap4 %8.3f  worst gap3/126 %8.3f  worst edge excess/126 %8.3f  room in Thm 6 %8.3f  %s" % (
        name, "x".join(map(str, dims)), r["centres"], r["surplus7"], r["sumL"], r["lemma4_gap"],
        r["lemma3_worst_gap_x126"] / 126.0, r["edge_worst_excess_x126"] / 126.0, r["thm6_room"], "FAIL" if r["fail"] else "ok"))
    sys.stdout.flush()


assert tab.S == 2

# 0. the empty box and a single centre
for dims in ((6, 6, 6), (7, 6, 9), (10, 11, 12)):
    trial("empty", dims, set())
    trial("one-corner", dims, {(1, 1, 1)})
    trial("one-middle", dims, {(3, 3, 3)})
    trial("eight-corners", dims, set(itertools.product((1, dims[0]), (1, dims[1]), (1, dims[2]))))

# 1. the tiling, turned and mirrored, in its shifts
boxes_t = [(6, 6, 6), (7, 7, 7), (6, 7, 8), (9, 6, 13), (14, 14, 14), (8, 15, 11)]
coefs = [(1, 2, 3), (1, 3, 2), (2, 1, 3), (3, 2, 1), (1, -2, 3), (-1, 2, 3), (1, 2, -3), (2, 3, 1)]
for dims in boxes_t:
    for coef in coefs:
        for t in range(7):
            trial("tiling:%s+%d" % (",".join(map(str, coef)), t), dims, gen_tiling(dims, coef, t))

# 2. greedy ones
boxes = [(6, 6, 6), (6, 6, 7), (6, 7, 7), (7, 7, 7), (6, 7, 9), (6, 6, 12), (8, 6, 6), (7, 6, 10), (8, 8, 8), (6, 9, 8), (9, 9, 9), (10, 7, 6),
         (10, 10, 10), (6, 13, 6), (12, 6, 11), (11, 12, 13), (6, 6, 30), (30, 6, 6), (6, 30, 7), (16, 16, 16), (20, 9, 14)]
for dims in boxes:
    for seed in range(6):
        trial("random:%d" % seed, dims, gen_random(dims, seed))
    for seed in range(4):
        trial("surface-first:%d" % seed, dims, gen_surface_first(dims, seed))
        trial("inside-first:%d" % seed, dims, gen_inside_first(dims, seed))
        trial("two-layer-faces:%d" % seed, dims, gen_two_layer_faces(dims, seed))
        trial("one-layer-faces:%d" % seed, dims, gen_one_layer_faces(dims, seed))
    for perm in itertools.permutations(range(3)):
        trial("lex:%s" % "".join(map(str, perm)), dims, gen_lex(dims, perm))
    for seed in range(3):
        trial("sparse:%d" % seed, dims, gen_sparse(dims, seed, 0.5))
for dims in ((24, 24, 24), (28, 28, 28), (31, 17, 23)):
    trial("random:0", dims, gen_random(dims, 0))
    trial("surface-first:0", dims, gen_surface_first(dims, 0))
    trial("two-layer-faces:0", dims, gen_two_layer_faces(dims, 0))

# 3. the three cubes of the files
for fn in ("count3-3-6.json", "count3-7-8.json"):
    J = json.load(open(os.path.join(REF, fn)))
    for side, rec in J.items():
        s = int(side)
        if s < 6:
            continue
        C = set((x + 1, y + 1, z + 1) for (x, y, z) in rec["centres"])
        trial("cube-file:%d" % s, (s, s, s), C)
        # mirrored and turned
        trial("cube-file-turned:%d" % s, (s, s, s), set((z, s + 1 - x, y) for (x, y, z) in C))

# 4. the beam as a box, along each of the three axes, 1 to 3 periods and cut at other lengths
J = json.load(open(os.path.join(REF, "beam66-period52.json")))
per = J["period"]
bc = [tuple(c) for c in J["centres"]]
assert J["m"] == 6 and J["n"] == 6
for (length, off) in ((52, 0), (104, 0), (156, 0), (364, 0), (52, 7), (40, 3), (6, 0), (17, 20)):
    C = set()
    for k in range(-1, length // per + 2):
        for (x, y, z) in bc:
            zz = z + k * per - off
            if 0 <= zz < length:
                C.add((x + 1, y + 1, zz + 1))
    trial("beam-z:%d+%d" % (length, off), (6, 6, length), C)
    if length <= 104:
        trial("beam-x:%d+%d" % (length, off), (length, 6, 6), set((z, x, y) for (x, y, z) in C))
        trial("beam-y:%d+%d" % (length, off), (6, length, 6), set((7 - y, z, x) for (x, y, z) in C))

# 5. arrangements from the solver (files written by rdr_solver.py)
for fn in EXTRA:
    for rec in json.load(open(fn)):
        trial("solver:" + rec["name"], tuple(rec["dims"]), set(tuple(c) for c in rec["centres"]))

print()
print("arrangements tried:", n_done, " with a failure:", n_fail)
print("by kind:", kinds)
for k, v in sorted(worst.items()):
    print("extreme of", k, ":", v)
print("allowed: lemma 3 gap x126 at most", tab.K2, " (", tab.K2 / 126.0, "); lemma 4 gap x126 at most", 6 * tab.K2 + 2 * 24 * 9 * 63,
      " (", (6 * tab.K2 + 2 * 24 * 9 * 63) / 126.0, "); edge excess x126 at most", 2 * tab.f2, " (", 2 * tab.f2 / 126.0, ")")
