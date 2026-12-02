"""agent3, 1 December 2026.  seven_walk.py made general: the planner's multiset of twenty-four elements on
Z_42525 = 3^5 * 5^2 * 7 (its count there is 3206100) with everything held except the residues modulo ONE of the
three prime powers 243, 25, 7 (the BLOCK).  A walk over those 24 residues alone, annealed.  Moves: one element to
another residue of the block (for 25 and 243 also: one digit of the residue changed, the others kept), a pair of
twins (two elements that are equal outside the block) together, or a swap of the block residues of two elements.
Counts by fastmulti2 (a test modulo a prime: at least the true count); the END is recounted exactly.
Starts: 'planner' (its own residues: must give 3206100) or 'random'.
usage: block_walk.py BLOCK START SEED SECONDS T0 T1"""
import json, sys, os, time, random, math, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four'))
from fastmulti2 import Counter
from exactmulti import count_multi
Q, START, SEED, SECONDS, T0, T1 = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
N = 42525; assert Q in (243, 25, 7); P = {243: 3, 25: 5, 7: 7}[Q]; DIG = {243: 5, 25: 2, 7: 1}[Q]; R = N // Q
Bfull = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four', 'final43.json')))['24']['elements']; assert len(Bfull) == 24
B = sorted(b % N for b in Bfull)
base = [b % R for b in B]                                    # what is held: the element modulo N / Q
idemQ = R * pow(R, -1, Q) % N; idemR = (1 - idemQ) % N       # idemQ = 1 mod Q, 0 mod R
def elem(i, r): return (base[i] * idemR + r * idemQ) % N
for i, b in enumerate(B): assert elem(i, b % Q) == b
tw = collections.defaultdict(list)
for i, x in enumerate(base): tw[x].append(i)
twins = [v for v in tw.values() if len(v) == 2]; groups = sorted(len(v) for v in tw.values())
cnt = Counter(N); rng = random.Random(SEED)
def value(res): return cnt.count([elem(i, r) for i, r in enumerate(res)])
def shape(res): return sorted(collections.Counter(res).values(), reverse=True)
if START == 'planner': res = [b % Q for b in B]
elif START == 'random': res = [rng.randrange(Q) for _ in base]
else: raise SystemExit('START is planner or random')
def newres(r):
    if DIG == 1 or rng.random() < 0.3: return rng.randrange(Q)
    d = rng.randrange(DIG); old = (r // P ** d) % P; return r + (rng.randrange(P) - old) * P ** d
cur = value(res); best = cur; bestres = list(res); made = 1; t0 = time.time(); values = collections.Counter([cur])
print('block %d start %s seed %d: %d; elements equal outside the block, by size of group: %s; classes of the block: %s' % (Q, START, SEED, cur, groups, shape(res)), flush=True)
while True:
    el = time.time() - t0
    if el > SECONDS: break
    T = T0 * (T1 / T0) ** (el / SECONDS)
    new = list(res); k = rng.random()
    if k < 0.4:
        i = rng.randrange(24); new[i] = newres(res[i])
    elif k < 0.7 and twins:
        a, b = rng.choice(twins); r = newres(res[a]); new[a] = r; new[b] = r
    else:
        i, j = rng.sample(range(24), 2); new[i], new[j] = new[j], new[i]
    if new == res: continue
    v = value(new); made += 1; values[v] += 1
    if v >= cur or rng.random() < math.exp((v - cur) / T):
        res, cur = new, v
        if cur > best:
            best = cur; bestres = list(res)
            print('BEST %d after %d counts, %.0f s; classes of the block: %s; elements %s' % (best, made, time.time() - t0, shape(res), sorted(elem(i, r) for i, r in enumerate(res))), flush=True)
M = sorted(elem(i, r) for i, r in enumerate(bestres))
ex = count_multi(sorted(collections.Counter(M).items()), N); ex = ex[0] if isinstance(ex, tuple) else ex
print('END best %d; EXACT %d (%s); counts made %d; different values %d; classes of the block: %s; elements %s' % (best, ex, 'EQUAL' if ex == best else 'DIFFERENT', made, len(values), shape(bestres), M), flush=True)
