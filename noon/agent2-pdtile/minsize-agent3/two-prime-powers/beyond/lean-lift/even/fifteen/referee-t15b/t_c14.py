# Fourteen elements, Lemma C14.
# Part 1 (exhaustive): on a prime-power modulus p^a the set of signings bad at each divisor depends only on the
# unordered tree of class sizes; all trees of fourteen elements of depth a are gone through.
# Part 2 (not exhaustive): structured and random multisets on composite moduli prime to 3 and with 3.
# usage: t_c14.py seed seconds out
import sys, time, json, random, itertools
from functools import lru_cache
import rb
seed = int(sys.argv[1]); secs = float(sys.argv[2]); out = sys.argv[3]
rng = random.Random(seed)
def parts(n, k, mxp=None):
    if mxp is None: mxp = n
    if n == 0: yield (); return
    if k == 0: return
    for f in range(min(n, mxp), 0, -1):
        for r in parts(n - f, k - 1, f):
            yield (f,) + r
@lru_cache(None)
def shapes(n, p, depth):
    if depth == 0: return (n,)
    outl = []
    for part in parts(n, p):
        groups = [(s, len(list(g))) for s, g in itertools.groupby(part)]
        ch = [list(itertools.combinations_with_replacement(range(len(shapes(s, p, depth - 1))), c)) for s, c in groups]
        for combo in itertools.product(*ch):
            kids = []
            for (s, c), sel in zip(groups, combo):
                sub = shapes(s, p, depth - 1)
                kids += [sub[i] for i in sel]
            outl.append(tuple(kids))
    return tuple(outl)
def residues(shape, p, level):
    if isinstance(shape, int): return [0] * shape
    r = []
    for j, kid in enumerate(shape):
        r += [j * p ** level + x for x in residues(kid, p, level + 1)]
    return r
t0 = time.time()
res = {"exhaustive": {}, "failures": []}
st_all = {}
for p, a in ((5, 1), (7, 1), (11, 1), (13, 1), (5, 2), (7, 2), (11, 2), (13, 2), (5, 3)):
    n = p ** a
    sh = shapes(14, p, a)
    st = {}; done = 0; nf = 0; complete = True
    for s in sh:
        if time.time() - t0 > secs * 0.55:
            complete = False; break
        D = residues(s, p, 0)
        try:
            rb.analyse14(D, n, st)
        except rb.Fail as e:
            nf += 1; res["failures"].append(str(e))
        done += 1
    res["exhaustive"]["Z_%d" % n] = dict(trees=len(sh), done=done, complete=complete, failures=nf, stats=dict(sorted(st.items())))
    print("Z_%d" % n, len(sh), done, complete, nf, flush=True)
# Part 2
L5 = [[10,1,1,1,1],[4,4,2,2,2],[6,2,2,2,2],[9,2,1,1,1],[14],[3,3,3,3,2],[8,2,2,1,1],[5,5,2,1,1],[6,5,1,1,1],[7,4,1,1,1]]
L7 = [[8,1,1,1,1,1,1],[5,4,1,1,1,1,1],[6,3,1,1,1,1,1],[4,3,3,1,1,1,1],[2]*7,[7,2,1,1,1,1,1],[14],[4,4,2,1,1,1,1],[7]+[1]*6+[1]]
L11 = [[4]+[1]*10,[3,2]+[1]*9,[14],[2,2,2]+[1]*8]
L13 = [[2]+[1]*12,[14],[1]*13+[1]]
MODS = [35, 35, 175, 245, 385, 385, 55, 275, 77, 65, 91, 455, 5005, 5005, 1925, 105, 1155, 15015, 875, 715]
def gen(rng):
    n = rng.choice(MODS)
    cl = {}
    primes = [p for p, _ in rb.factor(n)]
    def lay(L, w0):
        s = L[0] if rng.random() < w0 else rng.choice(L)
        return s
    for p, L in ((7, L7), (11, L11), (13, L13)):
        if p in primes:
            s = lay(L, 0.3)
            if len(s) > p:      # p classes at most: fold the surplus class into the first
                s = [s[0] + s[-1]] + s[1:-1]
            cl[p] = rb.rand_classes(14, s, rng)
    if 3 in primes:
        cl[3] = rb.rand_classes(14, rng.choice([[14], [13, 1], [12, 1, 1], [10, 2, 2], [5, 5, 4]]), rng)
    if 5 in primes:
        r = rng.random()
        big = [c for q in (7, 11, 13) if q in cl for c in cl[q] if len(c) >= 4]
        if r < 0.55 and big:
            # coordinated: four single elements of 5 inside one large class of a larger prime
            S5 = rng.sample(rng.choice(big), 4)
            cl[5] = [[t for t in range(14) if t not in S5]] + [[t] for t in S5]
        elif r < 0.7 and big:
            # two full groups of 5 over two levels are not built here; a class of a larger prime spread over 5
            c = rng.choice(big); S5 = rng.sample(c, min(len(c), 5))
            cls = [[t] for t in S5]
            for t in range(14):
                if t not in S5: rng.choice(cls).append(t)
            cl[5] = cls
        else:
            cl[5] = rb.rand_classes(14, rng.choice(L5), rng)
    for p in primes:
        if p not in cl: cl[p] = None
    D = rb.build(n, 14, cl, rng)
    if rng.random() < 0.3: D = rb.perturb(D, n, rng, rng.choice([1, 1, 2]))
    return D, n
st = {}; nf = 0
while time.time() - t0 < secs:
    D, n = gen(rng)
    try:
        rb.analyse14(D, n, st)
        rb.bump(st, "14:modulus %d" % n)
    except rb.Fail as e:
        nf += 1; res["failures"].append(str(e))
        if nf > 100: break
res["structured"] = dict(failures=nf, stats=dict(sorted(st.items())))
res["seconds"] = round(time.time() - t0, 1)
json.dump(res, open(out, "w"), indent=1)
print(json.dumps(res, indent=1))
