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
usage: seeded.py m N FIRST LEVEL SEED SECONDS T0 T1 [CYCLES] [nopattern]
FIRST: a,b,c or 'best';  LEVEL: 0 for the first split, 1 for the next parting in tree3's order, ...
nopattern: nothing frozen (the same moves on pairs only: the control)."""
import sys, os, time, math, random, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four'))
from fastmulti import Counter
import tree3
m = int(sys.argv[1]); N = int(sys.argv[2]); FIRST = None if sys.argv[3] == 'best' else tuple(int(x) for x in sys.argv[3].split(',')); LEVEL = int(sys.argv[4]); SEED = int(sys.argv[5]); SECONDS = float(sys.argv[6]); T0 = float(sys.argv[7]); T1 = float(sys.argv[8])
rest = sys.argv[9:]; CYCLES = int(rest[0]) if rest and rest[0].isdigit() else 4; NOPAT = 'nopattern' in rest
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
    Ka, Kb, Kc = PARTS; assert len(Ka) >= 8 and len(Kb) >= 2 and len(Kc) >= 2, [len(x) for x in PARTS]
    a8 = rng.sample(Ka, 8); b2 = rng.sample(Kb, 2); c2 = rng.sample(Kc, 2)
    for d, (four, b, c) in enumerate(((a8[:4], b2[0], c2[0]), (a8[4:], b2[1], c2[1]))):
        for k, i in enumerate(four): R[i][j5] = d + 5 * (k + 1)
        R[b][j5] = d; R[c][j5] = d
        frozen |= set(four) | {b, c}
UNITS = []
for mem in LEAVES:
    free = [i for i in mem if i not in frozen]
    for k in range(0, len(free), 2): UNITS.append(free[k:k + 2])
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
    if FROZ and x < 0.2:                                   # a frozen element: its residue at 7, 11, 13 (alone, or copied from another element)
        i = rng.choice(FROZ); j = rng.choice(OTHER)
        R2[i][j] = R[rng.randrange(m)][j] if rng.random() < 0.4 else (R[i][j] + rng.randrange(1, QS[j])) % QS[j]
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
print('m', m, 'on Z_%d = %s' % (N, FAC), 'seed', SEED, 'tree', TREE, 'level', LEVEL, 'no pattern' if NOPAT else 'pattern frozen in %d elements; parts at the level %s' % (len(FROZ), [len(x) for x in PARTS]), 'units', len(UNITS), 'temperatures', T0, T1, 'cycles', CYCLES, flush=True)
print('start count', cur, '|', lists(B), flush=True)
best = cur; bestB = sorted(B); evals = 0; nacc = 0
while time.time() - t_begin < SECONDS:
    frac = (time.time() - t_begin) / SECONDS; cyc = (frac * CYCLES) % 1.0; temp = T0 * (T1 / T0) ** cyc
    R2 = move(R)
    if R2 == R: continue
    B2 = [from_res(r) for r in R2]; c2 = C.count(B2); evals += 1
    if c2 > best: best = c2; bestB = sorted(B2); print('BEST %d at %.0f s (count %d), %d different values | %s' % (c2, time.time() - t_begin, evals, len(set(B2)), lists(B2)), flush=True)
    if c2 >= cur or rng.random() < math.exp((c2 - cur) / temp): R, cur = R2, c2; nacc += 1
print('seconds %.0f  counts made %d  moves taken %d' % (time.time() - t_begin, evals, nacc), flush=True)
from exactmulti import count_multi
ex = count_multi(sorted(collections.Counter(bestB).items()), N); ex = ex[0] if isinstance(ex, tuple) else ex
tot, firstd = C.count(bestB, by_divisor=True)
print('END best %d; EXACT %d (%s); %d different values; elements %s' % (best, ex, 'EQUAL' if ex == best else 'DIFFERENT', len(set(bestB)), bestB), flush=True)
print('   classes ' + lists(bestB)); print('   least bad divisor (fast count): ' + ', '.join('%d: %d' % kv for kv in sorted(firstd.items())))
