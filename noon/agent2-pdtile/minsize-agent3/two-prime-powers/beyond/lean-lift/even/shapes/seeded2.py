"""agent3, 1 December 2026.  A SEEDED search for many bad signings: the pattern by which the planner for twenty-four
elements gained 288 signings (round24/plan/plan24.md, its 3.3 and 9.1) is put in by hand at one level of the tree of
classes modulo the powers of 3, and the rest is annealed.
The pattern, at the level where a class G parts into Ka, Kb, Kc (Ka the largest, at least eight elements): two classes
D1, D2 modulo 5, each with four elements of Ka in four different classes modulo 25 and, in the fifth, one element of Kb
and one of Kc.  These twelve elements keep their residues modulo 25 (FROZEN); their residues at the other primes move
one element at a time.  All other elements move as units (two elements of one leaf of the tree, as pairs): a unit gets
another first or second digit of 5 or another residue at 7 (11, 13), or two units exchange, or one copies another.
The residues modulo the power of 3 are those of the best tree of tree3.py below the first split given.
Counts by fastmulti.py (a test modulo a prime: upper bounds); the END is recounted exactly by exactmulti.py.
usage: seeded2.py m N FIRST LEVEL SEED SECONDS T0 T1 [CYCLES] [nopattern] [fixed] [cores=K1,K2,...] [star=K]
(seeded.py with more patterns; seeded.py is kept as the runs of jobsA.txt and jobsB.txt used it.)
FIRST: a,b,c or 'best';  LEVEL: 0 for the first split, 1 for the next parting in tree3's order, ...
nopattern: nothing frozen (the same moves on pairs only: the control).
cores=K1,K2,...: one number for each frozen class modulo 5, each 4, 2 or 0 (default 4,4): a class with the number k has k
single elements of Ka in k classes modulo 25 and, in each of the 5 - k others, one element of Kb and one of Kc.  By my own
reading of the criterion (by hand, read by nobody): a class that is full modulo 25 has signings of the new kind only if
its single columns lie in one part Ka with one sign t and every other column has parts of sizes (even, odd, odd); with
columns of at most two elements and an even class that leaves the three kinds 4, 2 and 0.
star=K: the part that plays Ka is the K-th largest (0, 1 or 2) instead of the largest.
fixed: the twelve frozen elements keep their places in the tree (the first form of this program, kept as seeded.first.py;
the second form, in which the free element kept its own residues after the exchange and pairs fell apart, is seeded.second.py);
without it a frozen element and a free one of the same part may exchange their places modulo the power of 3, so that
the pattern itself moves through the leaves."""
import sys, os, time, math, random, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four'))
from fastmulti2 import Counter
import tree3
m = int(sys.argv[1]); N = int(sys.argv[2]); FIRST = None if sys.argv[3] == 'best' else tuple(int(x) for x in sys.argv[3].split(',')); LEVEL = int(sys.argv[4]); SEED = int(sys.argv[5]); SECONDS = float(sys.argv[6]); T0 = float(sys.argv[7]); T1 = float(sys.argv[8])
rest = sys.argv[9:]; CYCLES = int(rest[0]) if rest and rest[0].isdigit() else 4; NOPAT = 'nopattern' in rest; RELABEL = 'fixed' not in rest
CORES = tuple(int(v) for v in next((x.split('=')[1] for x in rest if x.startswith('cores=')), '4,4').split(',')); STAR = int(next((x.split('=')[1] for x in rest if x.startswith('star=')), 0))
rng = random.Random(SEED); t_begin = time.time()
C = Counter(N); FAC = C.FAC; QS = [p ** a for p, a in FAC]; IDEM = [(N // q) * pow(N // q, -1, q) % N for q in QS]
def from_res(r): return sum(x * e for x, e in zip(r, IDEM)) % N
j3 = next(i for i, (p, a) in enumerate(FAC) if p == 3); a3 = FAC[j3][1]; j5 = next(i for i, (p, a) in enumerate(FAC) if p == 5); assert FAC[j5][1] >= 2
OTHER = [j for j in range(len(QS)) if j not in (j3, j5)]
TREE = tree3.order_of(m, FIRST); assert len(TREE) <= a3, (len(TREE), a3)
R = [[0] * len(QS) for _ in range(m)]; alive = [(list(range(m)), 0)]; lev = 0; PARTS = None
for size, sp in TREE:
    k = next(i for i, (mem, r) in enumerate(alive) if len(mem) == size); mem, r = alive.pop(k); pos = 0; parts = []
    for dg, part in enumerate(sp): parts.append(mem[pos:pos + part]); alive.append((mem[pos:pos + part], r + dg * 3 ** lev)); pos += part
    if lev == LEVEL: PARTS = sorted(parts, key=len, reverse=True)
    lev += 1
for mem, r in alive:
    for i in mem: R[i][j3] = r
LEAVES = [mem for mem, r in alive]
frozen = set()
if not NOPAT:
    PARTS = [PARTS[STAR]] + [x for k, x in enumerate(PARTS) if k != STAR]; Ka, Kb, Kc = PARTS
    need_a = sum(CORES); need_bc = sum(5 - k for k in CORES)
    assert all(k in (0, 2, 4) for k in CORES) and len(Ka) >= need_a and len(Kb) >= need_bc and len(Kc) >= need_bc, (CORES, [len(x) for x in PARTS])
    a_el = rng.sample(Ka, need_a); b_el = rng.sample(Kb, need_bc); c_el = rng.sample(Kc, need_bc); pa = pb = 0
    for d, k in enumerate(CORES):                          # the class D_d: k single elements of Ka in k classes modulo 25, and in each of the 5 - k others one element of Kb and one of Kc
        for dg in range(1, 1 + k):
            i = a_el[pa]; pa += 1; R[i][j5] = d + 5 * dg; frozen.add(i)
        for dg in [0] + list(range(1 + k, 5)):
            b, c = b_el[pb], c_el[pb]; pb += 1; R[b][j5] = d + 5 * dg; R[c][j5] = d + 5 * dg; frozen |= {b, c}
def build_units(R):
    by = collections.defaultdict(list)
    for i in range(m):
        if i not in frozen: by[R[i][j3]].append(i)
    out = []
    for r in sorted(by):
        free = by[r]
        for k in range(0, len(free), 2): out.append(free[k:k + 2])
    return out
UNITS = build_units(R)
PART_OF = {}
if not NOPAT:
    for name, part in zip('abc', PARTS):
        for i in part: PART_OF[i] = name
for u in UNITS:
    x5 = rng.randrange(5); 
    for i in u: R[i][j5] = x5
    for j in OTHER:
        x = rng.randrange(QS[j])
        for i in u: R[i][j] = x
for i in frozen:
    for j in OTHER: R[i][j] = rng.randrange(QS[j])
FROZ = sorted(frozen)
def move(R):
    R2 = [list(r) for r in R]; x = rng.random()
    if FROZ and RELABEL and x > 0.9:                       # the pattern moves in the tree: a frozen element and a free one of the same part exchange their places modulo the power of 3
        f = rng.choice(FROZ); cand = [i for i in range(m) if i not in frozen and PART_OF.get(i) == PART_OF[f] and R[i][j3] != R[f][j3]]
        if not cand: return R2
        e = rng.choice(cand); R2[f][j3], R2[e][j3] = R[e][j3], R[f][j3]
        # e now lies in f's old leaf: if a free element g of that leaf was alone there (f was its leaf-mate), e takes g's residues and the two are a pair again
        alone = [g for g in range(m) if g not in frozen and g != e and R[g][j3] == R[f][j3]]
        if len(alone) % 2 == 1:
            g = alone[-1]
            for j in range(len(QS)):
                if j != j3: R2[e][j] = R[g][j]
        return R2
    if FROZ and x < 0.2:                                   # a frozen element: its residue at 7, 11, 13 (alone, or copied from another element)
        i = rng.choice(FROZ); j = rng.choice(OTHER)
        R2[i][j] = R[rng.randrange(m)][j] if rng.random() < 0.4 else (R[i][j] + rng.randrange(1, QS[j])) % QS[j]
        return R2
    if x < 0.26:                                           # a unit of two elements that differ (after the pattern has moved): the second takes all residues of the first
        odd = [u for u in UNITS if len(u) == 2 and R[u[0]] != R[u[1]] and R[u[0]][j3] == R[u[1]][j3]]
        if odd:
            u = rng.choice(odd)
            for j in range(len(QS)):
                if j != j3: R2[u[1]][j] = R[u[0]][j]
            return R2
    u = rng.choice(UNITS); kind = rng.random(); slot = rng.random()
    if slot < 0.35: j, lev = j5, 0
    elif slot < 0.55: j, lev = j5, 1
    else: j, lev = rng.choice(OTHER), None
    def get(i): return (R[i][j] // 5 ** lev) % 5 if lev is not None else R[i][j]
    def put(i, v):
        if lev is None: R2[i][j] = v
        else: R2[i][j] += (v - (R2[i][j] // 5 ** lev) % 5) * 5 ** lev
    if kind < 0.5:
        q = 5 if lev is not None else QS[j]; v = (get(u[0]) + rng.randrange(1, q)) % q
        for i in u: put(i, v)
    elif kind < 0.8:
        u2 = rng.choice(UNITS); v1, v2 = get(u[0]), get(u2[0])
        for i in u: put(i, v2)
        for i in u2: put(i, v1)
    else:
        v = get(rng.randrange(m))
        for i in u: put(i, v)
    return R2
def lists(B):
    out = []
    for q in (3, 9, 5, 25, 7, 11, 13):
        if N % q == 0: out.append('%d: %s' % (q, tuple(sorted(collections.Counter(b % q for b in B).values(), reverse=True))))
    return '; '.join(out)
B = [from_res(r) for r in R]; cur = C.count(B)
print('m', m, 'on Z_%d = %s' % (N, FAC), 'seed', SEED, 'tree', TREE, 'level', LEVEL, 'no pattern' if NOPAT else 'pattern (cores %s, star %d) frozen in %d elements; parts at the level, Ka first: %s' % (CORES, STAR, len(FROZ), [len(x) for x in PARTS]), 'units', len(UNITS), 'temperatures', T0, T1, 'cycles', CYCLES, flush=True)
print('start count', cur, '|', lists(B), flush=True)
best = cur; bestB = sorted(B); evals = 0; nacc = 0
while time.time() - t_begin < SECONDS:
    frac = (time.time() - t_begin) / SECONDS; cyc = (frac * CYCLES) % 1.0; temp = T0 * (T1 / T0) ** cyc
    R2 = move(R)
    if R2 == R: continue
    B2 = [from_res(r) for r in R2]; c2 = C.count(B2); evals += 1
    if c2 > best: best = c2; bestB = sorted(B2); print('BEST %d at %.0f s (count %d), %d different values | %s | %s' % (c2, time.time() - t_begin, evals, len(set(B2)), lists(B2), bestB), flush=True)
    if c2 >= cur or rng.random() < math.exp((c2 - cur) / temp):
        relabel = any(R2[i][j3] != R[i][j3] for i in FROZ); R, cur = R2, c2; nacc += 1
        if relabel:
            for i in range(m):
                pass
            UNITS = build_units(R)
print('seconds %.0f  counts made %d  moves taken %d' % (time.time() - t_begin, evals, nacc), flush=True)
print('FOUND best %d (fast count, before the exact recount); elements %s' % (best, bestB), flush=True)
items_ = sorted(collections.Counter(bestB).items()); rows_ = 1
for b_, mu_ in items_: rows_ *= mu_ + 1
ex = None
if rows_ <= 5 * 10 ** 8:                                   # the exact recount here only while it takes minutes; larger ones are made afterwards for the ENDs that matter
    try:
        from exactmulti import count_multi
        ex = count_multi(items_, N); ex = ex[0] if isinstance(ex, tuple) else ex
    except MemoryError: ex = None
if ex is not None: print('END best %d; EXACT %d (%s); %d different values; elements %s' % (best, ex, 'EQUAL' if ex == best else 'DIFFERENT', len(set(bestB)), bestB), flush=True)
else: print('END best %d; EXACT not made here (%d rows of signs: too many for the exact recount inside the run, or no memory for it); %d different values; elements %s' % (best, rows_, len(set(bestB)), bestB), flush=True)
print('   classes ' + lists(bestB), flush=True)
try:
    tot, firstd = C.count(bestB, by_divisor=True) if rows_ <= 10 ** 8 else (best, None)
    print('   least bad divisor (fast count): ' + (', '.join('%d: %d' % kv for kv in sorted(firstd.items())) if firstd is not None else 'not made (too many rows)'))
except MemoryError: print('   least bad divisor (fast count): not made (no memory for it)')
