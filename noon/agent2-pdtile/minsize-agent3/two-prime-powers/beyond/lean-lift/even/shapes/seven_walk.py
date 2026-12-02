"""agent3, 1 December 2026.  A small search in one frame: the planner's multiset of twenty-four elements, reduced to
Z_42525 = 3^5 * 5^2 * 7 (its count there is 3206100), with EVERYTHING held (the tree of 3, the residues modulo 25)
except the 24 residues modulo 7.  A walk over those residues alone, annealed: moves are one element to another
residue, a pair of twins (two elements equal modulo 6075) together, or a swap of the residues of two elements.
Counts by fastmulti2 (a test modulo a prime: at least the true count); the END is recounted exactly.
Starts: 'planner' (its own residues: the program's check, must give 3206100), 'z20' (the class of twenty with the
residues modulo 7 of Z20's Fact 8 (a), the two small pairs in one class: my try_seven24.py), 'random'.
usage: seven_walk.py START SEED SECONDS T0 T1"""
import json, sys, os, time, random, math, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four'))
from fastmulti2 import Counter
from exactmulti import count_multi
START, SEED, SECONDS, T0, T1 = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
N = 42525; M6 = N // 7
Bfull = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four', 'final43.json')))['24']['elements']; assert len(Bfull) == 24
B = sorted(b % N for b in Bfull)
base = [b % M6 for b in B]                                   # what is held: the element modulo 3^5 * 5^2
idem7 = M6 * pow(M6, -1, 7) % N; idem6 = (N - idem7 + 1) % N   # idem7 = 1 mod 7, 0 mod 6075
def elem(i, r): return (base[i] * idem6 + r * idem7) % N
for i, b in enumerate(B): assert elem(i, b % 7) == b
twins = collections.defaultdict(list)
for i, x in enumerate(base): twins[x].append(i)
twins = [v for v in twins.values() if len(v) == 2]
cnt = Counter(N); rng = random.Random(SEED)
def value(res): return cnt.count([elem(i, r) for i, r in enumerate(res)])
if START == 'planner': res = [b % 7 for b in B]
elif START == 'z20':
    Z = [10425, 53547, 76929, 76929, 109422, 127065, 127728, 127728, 151077, 167160, 177807, 179476, 179476, 293051, 293051, 319254, 319254, 390345, 396867, 436962, 438105, 446220, 451728, 451728]
    zb = collections.defaultdict(list)
    for z in Z: zb[z % M6].append(z % 7)
    res = [zb[x].pop() for x in base]; assert all(len(v) == 0 for v in zb.values())
elif START == 'random': res = [rng.randrange(7) for _ in base]
else: raise SystemExit('START is planner, z20 or random')
cur = value(res); best = cur; bestres = list(res); made = 1; t0 = time.time(); values = collections.Counter([cur])
print('start %s seed %d: %d; twins: %d pairs; classes at 7: %s' % (START, SEED, cur, len(twins), sorted(collections.Counter(res).values(), reverse=True)), flush=True)
while True:
    el = time.time() - t0
    if el > SECONDS: break
    T = T0 * (T1 / T0) ** (el / SECONDS)
    new = list(res); k = rng.random()
    if k < 0.4:
        i = rng.randrange(24); new[i] = rng.randrange(7)
    elif k < 0.7 and twins:
        a, b = rng.choice(twins); r = rng.randrange(7); new[a] = r; new[b] = r
    else:
        i, j = rng.sample(range(24), 2); new[i], new[j] = new[j], new[i]
    if new == res: continue
    v = value(new); made += 1; values[v] += 1
    if v >= cur or rng.random() < math.exp((v - cur) / T):
        res, cur = new, v
        if cur > best:
            best = cur; bestres = list(res)
            print('BEST %d after %d counts, %.0f s; classes at 7: %s; elements %s' % (best, made, time.time() - t0, sorted(collections.Counter(res).values(), reverse=True), sorted(elem(i, r) for i, r in enumerate(res))), flush=True)
M = sorted(elem(i, r) for i, r in enumerate(bestres))
ex = count_multi(sorted(collections.Counter(M).items()), N); ex = ex[0] if isinstance(ex, tuple) else ex
print('END best %d; EXACT %d (%s); counts made %d; different values %d; classes at 7: %s; elements %s' % (best, ex, 'EQUAL' if ex == best else 'DIFFERENT', made, len(values), sorted(collections.Counter(bestres).values(), reverse=True), M), flush=True)
