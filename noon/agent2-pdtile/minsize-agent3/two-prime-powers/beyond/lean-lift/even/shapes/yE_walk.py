"""agent3, 1 December 2026.  A walk inside the family in which the class of twenty has its two extra signings
(Z20's Proposition 5+, shape (A) at level 1 of 7): the planner's multiset of twenty-four elements on Z_42525 with the
tree of 3 and the residues modulo 25 held; the residues modulo 7 of the class of twenty are kept so that each of
K_8 u K_6 and K_8 u K_6' has two elements in every class modulo 7 (FORM(1)); the four elements of P and P' are free.
Moves that keep FORM(1): a swap of the residues of two elements of one part; an element of K_8 from class x to class
y together with an element of K_6 and one of K_6' from y to x; one element of P or P' to another class; the two of a
pair together.  Counts by fastmulti2; the END is recounted exactly, with the count by the least bad divisor.
usage: yE_walk.py SEED SECONDS T0 T1"""
import json, sys, os, time, random, math, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four'))
from fastmulti2 import Counter
from exactmulti import count_multi
SEED, SECONDS, T0, T1 = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
N = 42525; R = N // 7
Bfull = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four', 'final43.json')))['24']['elements']
B = sorted(b % N for b in Bfull); base = [b % R for b in B]
idem7 = R * pow(R, -1, 7) % N; idemR = (1 - idem7) % N
def elem(i, r): return (base[i] * idemR + r * idem7) % N
c3 = collections.Counter(b % 3 for b in B); big = max(c3, key=c3.get)
C = [i for i, b in enumerate(B) if b % 3 == big]; rest = [i for i in range(24) if i not in C]; assert len(C) == 20
d2 = collections.defaultdict(list)
for i in C: d2[(B[i] // 3) % 3].append(i)
parts = sorted(d2.values(), key=len, reverse=True); K8, K6, K6p = parts; assert (len(K8), len(K6), len(K6p)) == (8, 6, 6)
Pa = [i for i in rest if B[i] % 3 == B[rest[0]] % 3]; Pb = [i for i in rest if i not in Pa]; assert len(Pa) == 2 and len(Pb) == 2
def form1(res):
    for q in range(7):
        n8 = sum(1 for i in K8 if res[i] == q)
        if n8 + sum(1 for i in K6 if res[i] == q) != 2 or n8 + sum(1 for i in K6p if res[i] == q) != 2: return False
    return True
rng = random.Random(SEED); cnt = Counter(N)
def value(res): return cnt.count([elem(i, r) for i, r in enumerate(res)])
def shape(res, idx): return sorted(collections.Counter(res[i] for i in idx).values(), reverse=True)
# start: Z20's shape: the eight as pairs in four classes, each six as pairs in the three others; P, P' at random
res = [0] * 24; order8 = K8[:]; rng.shuffle(order8)
for k, i in enumerate(order8): res[i] = k // 2
for part in (K6, K6p):
    o = part[:]; rng.shuffle(o)
    for k, i in enumerate(o): res[i] = 4 + k // 2
for i in Pa + Pb: res[i] = rng.randrange(7)
assert form1(res)
cur = value(res); best = cur; bestres = list(res); made = 1; t0 = time.time(); values = collections.Counter([cur]); shapes_seen = collections.Counter()
print('seed %d start %d; C at 7: %s' % (SEED, cur, shape(res, C)), flush=True)
while True:
    el = time.time() - t0
    if el > SECONDS: break
    T = T0 * (T1 / T0) ** (el / SECONDS)
    new = list(res); k = rng.random()
    if k < 0.3:
        part = rng.choice((K8, K6, K6p)); i, j = rng.sample(part, 2); new[i], new[j] = new[j], new[i]
    elif k < 0.6:
        i = rng.choice(K8); x = res[i]; y = rng.randrange(7)
        a = [j for j in K6 if res[j] == y]; b = [j for j in K6p if res[j] == y]
        if y == x or not a or not b: continue
        new[i] = y; new[rng.choice(a)] = x; new[rng.choice(b)] = x
    elif k < 0.8:
        i = rng.choice(Pa + Pb); new[i] = rng.randrange(7)
    else:
        pr = rng.choice((Pa, Pb)); r = rng.randrange(7); new[pr[0]] = r; new[pr[1]] = r
    if new == res: continue
    assert form1(new)
    v = value(new); made += 1; values[v] += 1; shapes_seen[tuple(shape(new, C))] += 1
    if v >= cur or rng.random() < math.exp((v - cur) / T):
        res, cur = new, v
        if cur > best:
            best = cur; bestres = list(res)
            print('BEST %d after %d counts, %.0f s; C at 7: %s; all at 7: %s; K8 at 7: %s' % (best, made, time.time() - t0, shape(res, C), shape(res, range(24)), shape(res, K8)), flush=True)
M = sorted(elem(i, r) for i, r in enumerate(bestres))
ex = count_multi(sorted(collections.Counter(M).items()), N); ex = ex[0] if isinstance(ex, tuple) else ex
tot, first = cnt.count(M, by_divisor=True)
print('END best %d; EXACT %d (%s); against 3206100: %+d; counts made %d; different values %d; C at 7: %s; all at 7: %s; K8 at 7: %s; elements %s' % (best, ex, 'EQUAL' if ex == best else 'DIFFERENT', ex - 3206100, made, len(values), shape(bestres, C), shape(bestres, range(24)), shape(bestres, K8), M), flush=True)
print('   by the least bad divisor (fast count):', ', '.join('%d: %d' % kv for kv in sorted(first.items())), flush=True)
print('   shapes of C at 7 that were counted:', ', '.join('%s: %d' % (list(k), v) for k, v in sorted(shapes_seen.items(), reverse=True)), flush=True)
print('   the largest values met:', ', '.join('%d (%d times)' % (v, values[v]) for v in sorted(values, reverse=True)[:6]), flush=True)
