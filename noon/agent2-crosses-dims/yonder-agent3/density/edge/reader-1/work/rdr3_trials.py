# Reader, third look: trials of the reckoning with two widths and the deal on arrangements of the reader's
# own making, in boxes with every side as long as the table needs (10 for the third addendum).  Whole numbers.
# usage: python -I -B rdr3_trials.py TABLE REFDIR WDA WDB [solver-json ...]     (WDA, WDB are used if the file has none)
import sys, os, json, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr3_boxlib as bl

tab = bl.Table(sys.argv[1], int(sys.argv[3]), int(sys.argv[4]))
REF = sys.argv[2]
EXTRA = sys.argv[5:]
S = tab.S
U63 = 63.0 * S
LO = tab.minside
print("table: WdA", tab.WDA, "WdB", tab.WDB, "S", S, "Lambda", tab.LAM, "S*g", tab.g2, "S*(largest Phi less the least)", tab.rng2, "S*K_face", tab.K2, "least side", LO)
print("allowed: Lemma 3 a face", tab.K2 / U63, "; Lemma 4", (6 * tab.K2 + S * 24 * 9 * 63) / U63, "; an edge's sum above Lambda times its positions", tab.rng2 / U63,
      "; (10) with Lambda = %s: 7|C| - mnh <= Lambda/63 * (4s - 24) + %s" % (tab.LAM / float(S), (12 * tab.rng2 + 6 * tab.K2 + S * 24 * 9 * 63) / U63))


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


def shuffled(dims, seed):
    rng = random.Random(seed)
    o = cells(dims)
    rng.shuffle(o)
    return o


def gen_random(dims, seed):
    return greedy(shuffled(dims, seed))


def gen_surface_first(dims, seed):
    o = shuffled(dims, seed)
    o.sort(key=lambda c: -nfaces(dims, c))
    return greedy(o)


def gen_inside_first(dims, seed):
    o = shuffled(dims, seed)
    o.sort(key=lambda c: min(min(c[k] - 1, dims[k] - c[k]) for k in range(3)), reverse=True)
    return greedy(o)


def gen_near_edges_first(dims, seed):
    o = shuffled(dims, seed)
    o.sort(key=lambda c: -sum(1 for k in range(3) if c[k] <= 6 or c[k] >= dims[k] - 5))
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
    return greedy(shuffled(dims, seed), Cs)


def gen_sparse(dims, seed, keep):
    rng = random.Random(seed)
    C = gen_random(dims, seed)
    return set(c for c in C if rng.random() < keep)


BEAM = json.load(open(os.path.join(REF, "beam66-period52.json")))


def gen_beam_in_corner(dims, axis, seed, rest):
    """the beam of 6 by 6 columns (the one that gains, period 52) laid along one edge of the box, in the six by six
    columns next to that edge; then the rest filled: by the tiling where it still fits (rest = 't') or at random"""
    a, b = [k for k in range(3) if k != axis]
    Cs = set()
    for k in range(0, dims[axis] // BEAM["period"] + 2):
        for (x, y, z) in BEAM["centres"]:
            zz = z + k * BEAM["period"]
            if zz < dims[axis]:
                cell = [0, 0, 0]
                cell[a] = x + 1
                cell[b] = y + 1
                cell[axis] = zz + 1
                Cs.add(tuple(cell))
    if rest == "t":
        o = [c for c in cells(dims) if (c[0] + 2 * c[1] + 3 * c[2] + seed) % 7 == 0]
        Cs = greedy(o, Cs)
    return greedy(shuffled(dims, seed), Cs)


n_done = 0
n_fail = 0
ext = {}
kinds = {}
singles = {"windows": None, "cuts": None, "near": None, "on": None}
long_edges = []


def trial(name, dims, C):
    global n_done, n_fail
    dims = tuple(dims)
    if min(dims) < LO:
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
    m, n, h = dims
    if (tab.WDA, tab.WDB) == (6, 5):
        thm = 7 * r["centres"] <= m * n * h + 7 * 268
    elif (tab.WDA, tab.WDB) == (5, 5):
        thm = 175 * r["centres"] <= 25 * m * n * h + 4 * (m + n + h) + 175 * 228
    else:
        thm = 21 * r["centres"] <= 3 * m * n * h + 4 * (m + n + h) + 21 * 159
    if not thm:
        n_fail += 1
        print("FAILURE of the theorem", name, dims)
    for (run, length, esum) in r["edge_sums"]:
        long_edges.append((length, esum / U63, name, dims))
    print("%-34s %-11s centres %5d  7|C|-mnh %6d  sum L %9.3f  gap4 %9.3f  gap3 %8.3f  largest edge sum less Lambda*positions %7.3f  room in (10) %9.3f  %s" % (
        name, "x".join(map(str, dims)), r["centres"], r["surplus7"], r["sumL"], r["lemma4_gap"], r["lemma3_gap"], r["edge_excess"], r["room10"],
        "FAIL" if r["fail"] else "ok"))
    sys.stdout.flush()


A0 = LO
for dims in ((A0, A0, A0), (A0 + 1, A0, A0 + 3), (A0 + 2, A0 + 3, A0 + 4), (A0, A0, A0 + 12)):
    trial("empty", dims, set())
    trial("one-corner", dims, {(1, 1, 1)})
    trial("one-middle", dims, {(5, 5, 5)})
    trial("eight-corners", dims, set(itertools.product((1, dims[0]), (1, dims[1]), (1, dims[2]))))
    trial("corners-and-rows-5-6", dims, greedy([(5, 5, 1), (1, 5, 5), (5, 1, 5), (6, 3, 1), (1, 6, 3), (3, 1, 6)], set(itertools.product((1, dims[0]), (1, dims[1]), (1, dims[2])))))

coefs = [(1, 2, 3), (1, 3, 2), (2, 1, 3), (3, 2, 1), (1, -2, 3), (-1, 2, 3), (1, 2, -3), (2, 3, 1)]
for dims in ((A0, A0, A0), (A0 + 1, A0 + 1, A0 + 1), (A0, A0 + 1, A0 + 2), (A0 + 3, A0, A0 + 7), (A0 + 4, A0 + 4, A0 + 4), (A0 + 2, A0 + 9, A0 + 5)):
    for coef in coefs:
        for t in range(7):
            trial("tiling:%s+%d" % (",".join(map(str, coef)), t), dims, gen_tiling(dims, coef, t))

boxes = [(A0, A0, A0), (A0, A0, A0 + 1), (A0, A0 + 1, A0 + 1), (A0 + 1, A0 + 1, A0 + 1), (A0, A0 + 1, A0 + 3), (A0, A0, A0 + 6), (A0 + 2, A0, A0), (A0 + 1, A0, A0 + 4),
         (A0 + 2, A0 + 2, A0 + 2), (A0, A0 + 3, A0 + 2), (A0 + 4, A0 + 1, A0), (A0, A0 + 7, A0), (A0 + 6, A0, A0 + 5), (A0 + 5, A0 + 6, A0 + 7), (A0, A0, A0 + 24), (A0 + 24, A0, A0),
         (A0, A0 + 24, A0 + 1), (A0 + 8, A0 + 8, A0 + 8)]
for dims in boxes:
    for seed in range(5):
        trial("random:%d" % seed, dims, gen_random(dims, seed))
    for seed in range(3):
        trial("surface-first:%d" % seed, dims, gen_surface_first(dims, seed))
        trial("inside-first:%d" % seed, dims, gen_inside_first(dims, seed))
        trial("near-edges-first:%d" % seed, dims, gen_near_edges_first(dims, seed))
        trial("two-layer-faces:%d" % seed, dims, gen_layer_faces(dims, seed, True))
        trial("one-layer-faces:%d" % seed, dims, gen_layer_faces(dims, seed, False))
    for perm in itertools.permutations(range(3)):
        trial("lex:%s" % "".join(map(str, perm)), dims, gen_lex(dims, perm))
    for seed in range(2):
        trial("sparse:%d" % seed, dims, gen_sparse(dims, seed, 0.5))
        trial("very-sparse:%d" % seed, dims, gen_sparse(dims, seed, 0.15))
for dims in ((24, 24, 24), (28, 28, 28), (31, 17, 23)):
    trial("random:0", dims, gen_random(dims, 0))
    trial("surface-first:0", dims, gen_surface_first(dims, 0))
    trial("near-edges-first:0", dims, gen_near_edges_first(dims, 0))

# long boxes: does anything along an edge grow with its length?
for L in (20, 52, 104, 208, 416):
    for axis in range(3):
        dims = [A0, A0, A0]
        dims[axis] = L
        dims = tuple(dims)
        trial("long-tiling:%d" % axis, dims, gen_tiling(dims, (1, 2, 3), axis))
        trial("long-random:%d" % axis, dims, gen_random(dims, L + axis))
        trial("long-surface-first:%d" % axis, dims, gen_surface_first(dims, L + axis))
        trial("long-near-edges-first:%d" % axis, dims, gen_near_edges_first(dims, L + axis))
        if A0 >= 7:
            trial("long-beam66-in-corner-then-tiling:%d" % axis, dims, gen_beam_in_corner(dims, axis, 0, "t"))
            trial("long-beam66-in-corner-then-random:%d" % axis, dims, gen_beam_in_corner(dims, axis, 1, "r"))

for fn in EXTRA:
    for rec in json.load(open(fn)):
        trial("solver:" + rec["name"], tuple(rec["dims"]), set(tuple(c) for c in rec["centres"]))

print()
print("arrangements tried:", n_done, " with a failure:", n_fail)
print("by kind:", kinds)
for k, v in sorted(ext.items()):
    print("extreme of", k, ":", v)
print("the single comparisons of Lemma 3, largest seen over the faces (true units):",
      " windows", singles["windows"], "of", 4 * tab.WA * tab.WB * 189, "; cut parts", singles["cuts"] / float(S), "of", 4 * (tab.WA + tab.WB) * tab.g2 / float(S),
      "; centres near a wall", singles["near"], "of", 8 * 504, "; centres on a wall", singles["on"], "of 0")
# the sum along a single edge against its length
by_len = {}
for (length, es, name, dims) in long_edges:
    b = by_len.setdefault(length, [None, None, 0])
    b[2] += 1
    if b[0] is None or es > b[0]:
        b[0], b[1] = es, (name, dims)
print("the largest sum of L along a single edge, by the edge's length (allowed whatever the length, when Lambda = 0: %.3f):" % (tab.rng2 / U63))
for length in sorted(by_len):
    print("   length %4d: %5d edges, largest sum %8.3f  (%s)" % (length, by_len[length][2], by_len[length][0], by_len[length][1]))
