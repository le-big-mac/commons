# Reader, second look: trials of the reckoning with a corner region of width Wd on arrangements of the
# reader's own making, in boxes with every side 2 Wd - 2 or more.  Whole numbers.
# usage: python -I -B rdr2_trials.py TABLE REFDIR WD [solver-json ...]      (WD is used if the file has no "Wd")
import sys, os, json, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr2_boxlib as bl

tab = bl.Table(sys.argv[1], int(sys.argv[3]))
REF = sys.argv[2]
EXTRA = sys.argv[4:]
S = tab.S
U63 = 63.0 * S
print("table: Wd", tab.WD, "W", tab.W, "S", S, "Lambda", tab.LAM, "S*g", tab.g2, "S*(largest Phi less the least)", tab.rng2, "S*K_face", tab.K2, "least side", tab.minside)
print("allowed: Lemma 3 a face", tab.K2 / U63, "; Lemma 4", (6 * tab.K2 + S * 24 * 9 * 63) / U63, "; an edge above Lambda a position", tab.rng2 / U63)


def near(Cs, c):
    x, y, z = c
    for dx in range(-2, 3):
        for dy in range(-2 + abs(dx), 3 - abs(dx)):
            r = 2 - abs(dx) - abs(dy)
            for dz in range(-r, r + 1):
                if (x + dx, y + dy, z + dz) in Cs:
                    return True
    return False


def greedy(order, start=()):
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
    return greedy(o)


def gen_surface_first(dims, seed):
    rng = random.Random(seed)
    o = cells(dims)
    rng.shuffle(o)
    o.sort(key=lambda c: -nfaces(dims, c))
    return greedy(o)


def gen_inside_first(dims, seed):
    rng = random.Random(seed)
    o = cells(dims)
    rng.shuffle(o)
    o.sort(key=lambda c: min(min(c[k] - 1, dims[k] - c[k]) for k in range(3)), reverse=True)
    return greedy(o)


def gen_near_edges_first(dims, seed):
    """cells within four of two faces first (the corner regions), then the rest"""
    rng = random.Random(seed)
    o = cells(dims)
    rng.shuffle(o)
    o.sort(key=lambda c: -sum(1 for k in range(3) if c[k] <= 4 or c[k] >= dims[k] - 3))
    return greedy(o)


def gen_lex(dims, perm):
    o = cells(dims)
    o.sort(key=lambda c: (c[perm[0]], c[perm[1]], c[perm[2]]))
    return greedy(o)


def gen_tiling(dims, coef, t):
    return set(c for c in cells(dims) if (coef[0] * c[0] + coef[1] * c[1] + coef[2] * c[2] + t) % 7 == 0)


def gen_layer_faces(dims, seed, two):
    rng = random.Random(seed)
    Cs = set()
    faces = [(a, s) for a in range(3) for s in (0, 1)]
    rng.shuffle(faces)
    for (a, s) in faces:
        b, c = [k for k in range(3) if k != a]
        o = []
        for p in range(1, dims[b] + 1):
            for q in range(1, dims[c] + 1):
                for d in ((1, 2) if two else (1,)):
                    if (two and (p + 2 * q + 3 * d) % 6 == 0) or ((not two) and (p + 2 * q) % 5 == 0):
                        cell = [0, 0, 0]
                        cell[a] = d if s == 0 else dims[a] + 1 - d
                        cell[b] = p
                        cell[c] = q
                        o.append(tuple(cell))
        Cs = greedy(o, Cs)
    o = cells(dims)
    rng.shuffle(o)
    return greedy(o, Cs)


def gen_sparse(dims, seed, keep):
    rng = random.Random(seed)
    C = gen_random(dims, seed)
    return set(c for c in C if rng.random() < keep)


n_done = 0
n_fail = 0
ext = {}
kinds = {}
singles = {"windows": None, "cuts": None, "near": None, "on": None}


def trial(name, dims, C):
    global n_done, n_fail
    dims = tuple(dims)
    if min(dims) < tab.minside:
        return
    r = bl.analyse(tab, dims, C)
    n_done += 1
    kd = name.split(":")[0]
    kinds[kd] = kinds.get(kd, 0) + 1
    if r["fail"]:
        n_fail += 1
        print("FAILURE", name, dims, r["fail"][:6])
    for k in ("lemma3_gap", "lemma4_gap", "edge_excess", "nine_worst_left", "surplus7"):
        if k not in ext or r[k] > ext[k][0]:
            ext[k] = (r[k], name, dims)
    if "room10" not in ext or r["room10"] < ext["room10"][0]:
        ext["room10"] = (r["room10"], name, dims)
    for k in singles:
        if singles[k] is None or r["single"][k] > singles[k]:
            singles[k] = r["single"][k]
    # the theorem of the width: |C| <= mnh/7 + (4 Lambda/(63*7 S)) (m+n+h) + const ; for width 5: 4/175 and 228, for width 4: 4/21 and 159
    m, n, h = dims
    if tab.WD == 5:
        thm = 175 * r["centres"] <= 25 * m * n * h + 4 * (m + n + h) + 175 * 228
    else:
        thm = 21 * r["centres"] <= 3 * m * n * h + 4 * (m + n + h) + 21 * 159
    if not thm:
        n_fail += 1
        print("FAILURE of the theorem", name, dims)
    print("%-30s %-10s centres %5d  7|C|-mnh %6d  sum L %9.3f  gap4 %9.3f  gap3 %8.3f  edge above %7.3f  room in (10) %9.3f  %s" % (
        name, "x".join(map(str, dims)), r["centres"], r["surplus7"], r["sumL"], r["lemma4_gap"], r["lemma3_gap"], r["edge_excess"], r["room10"],
        "FAIL" if r["fail"] else "ok"))
    sys.stdout.flush()


for dims in ((8, 8, 8), (9, 8, 11), (10, 11, 12), (8, 8, 20)):
    trial("empty", dims, set())
    trial("one-corner", dims, {(1, 1, 1)})
    trial("one-middle", dims, {(4, 4, 4)})
    trial("eight-corners", dims, set(itertools.product((1, dims[0]), (1, dims[1]), (1, dims[2]))))
    trial("corners-and-fourth-row", dims, greedy([(4, 4, 1), (1, 4, 4), (4, 1, 4)], set(itertools.product((1, dims[0]), (1, dims[1]), (1, dims[2])))))

coefs = [(1, 2, 3), (1, 3, 2), (2, 1, 3), (3, 2, 1), (1, -2, 3), (-1, 2, 3), (1, 2, -3), (2, 3, 1)]
for dims in ((8, 8, 8), (9, 9, 9), (8, 9, 10), (11, 8, 15), (14, 14, 14), (10, 17, 13)):
    for coef in coefs:
        for t in range(7):
            trial("tiling:%s+%d" % (",".join(map(str, coef)), t), dims, gen_tiling(dims, coef, t))

boxes = [(8, 8, 8), (8, 8, 9), (8, 9, 9), (9, 9, 9), (8, 9, 11), (8, 8, 14), (10, 8, 8), (9, 8, 12), (10, 10, 10), (8, 11, 10), (12, 9, 8),
         (8, 15, 8), (14, 8, 13), (13, 14, 15), (8, 8, 32), (32, 8, 8), (8, 32, 9), (18, 18, 18), (22, 11, 16)]
for dims in boxes:
    for seed in range(6):
        trial("random:%d" % seed, dims, gen_random(dims, seed))
    for seed in range(4):
        trial("surface-first:%d" % seed, dims, gen_surface_first(dims, seed))
        trial("inside-first:%d" % seed, dims, gen_inside_first(dims, seed))
        trial("near-edges-first:%d" % seed, dims, gen_near_edges_first(dims, seed))
        trial("two-layer-faces:%d" % seed, dims, gen_layer_faces(dims, seed, True))
        trial("one-layer-faces:%d" % seed, dims, gen_layer_faces(dims, seed, False))
    for perm in itertools.permutations(range(3)):
        trial("lex:%s" % "".join(map(str, perm)), dims, gen_lex(dims, perm))
    for seed in range(3):
        trial("sparse:%d" % seed, dims, gen_sparse(dims, seed, 0.5))
        trial("very-sparse:%d" % seed, dims, gen_sparse(dims, seed, 0.15))
for dims in ((24, 24, 24), (28, 28, 28), (31, 17, 23)):
    trial("random:0", dims, gen_random(dims, 0))
    trial("surface-first:0", dims, gen_surface_first(dims, 0))
    trial("near-edges-first:0", dims, gen_near_edges_first(dims, 0))

J = json.load(open(os.path.join(REF, "count3-7-8.json")))
C8 = set((x + 1, y + 1, z + 1) for (x, y, z) in J["8"]["centres"])
trial("cube-file:8", (8, 8, 8), C8)
trial("cube-file-turned:8", (8, 8, 8), set((z, 9 - x, y) for (x, y, z) in C8))
trial("cube-file-mirrored:8", (8, 8, 8), set((9 - x, y, z) for (x, y, z) in C8))

for fn in EXTRA:
    for rec in json.load(open(fn)):
        trial("solver:" + rec["name"], tuple(rec["dims"]), set(tuple(c) for c in rec["centres"]))

print()
print("arrangements tried:", n_done, " with a failure:", n_fail)
print("by kind:", kinds)
for k, v in sorted(ext.items()):
    print("extreme of", k, ":", v)
print("the single comparisons of Lemma 3, largest seen over the faces (true units):",
      " windows", singles["windows"], "of", 4 * tab.W * tab.W * 189, "; cut parts", singles["cuts"] / float(S), "of", 8 * tab.W * tab.g2 / float(S),
      "; centres near a wall", singles["near"], "of", 8 * 504, "; centres on a wall", singles["on"], "of 0")
