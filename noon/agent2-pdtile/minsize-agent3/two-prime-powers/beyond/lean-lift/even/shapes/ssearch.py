"""agent3, 1 December 2026.  A search among multisets of m SINGLE elements on an odd modulus N for many bad signings,
with the fast count of fastmulti.py (a test modulo a prime: an upper bound; the END is recounted exactly by
exactmulti.py).  The residues modulo the power of 3 are FIXED (from the best tree of tree3.py, or from the start);
the residues at the other primes move, and pairs may break:
  one     one element gets another residue at one prime (for 5^2: one digit);
  twins   the same for all elements equal to one element;
  swap    two elements (or two groups of twins) exchange their residues at one prime, or one digit of them;
  copy    one element takes the residue of another at one prime;
  fan     all elements of one class modulo p (p^2 | N) get new second digits: the elements, or the groups of twins, are
          dealt over k digits;
  fan2    two classes at once, each dealt over all p digits when it has at least p elements.
Annealing with a saw-tooth of CYCLES coolings from T0 to T1; a move that does not lower the count is taken.
usage: ssearch.py m N SEED SECONDS T0 T1 MODE [CYCLES] [miss5] [list5=a,b,...] [start=n0:b1,...,bm]
MODE: tree | tree=a,b,c (the first split prescribed) | start (the residues modulo the power of 3 from the start)
miss5: no element in the class 4 modulo 5 (the class of m elements inside a larger multiset that misses a class).
list5=a,b,...: the sizes of the classes modulo 5 are held (a random start of pairs is dealt into such classes)."""
import sys, os, time, math, random, collections
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four'))
from fastmulti import Counter
from pairsmitm import factor
import tree3
m = int(sys.argv[1]); N = int(sys.argv[2]); SEED = int(sys.argv[3]); SECONDS = float(sys.argv[4]); T0 = float(sys.argv[5]); T1 = float(sys.argv[6]); MODE = sys.argv[7]
rest = sys.argv[8:]; CYCLES = int(rest[0]) if rest and rest[0].isdigit() else 6; MISS5 = 'miss5' in rest
START = next((x.split('=', 1)[1] for x in rest if x.startswith('start=')), None)
LIST5 = next((tuple(sorted((int(v) for v in x.split('=', 1)[1].split(',')), reverse=True)) for x in rest if x.startswith('list5=')), None)
rng = random.Random(SEED); t_begin = time.time()
C = Counter(N); FAC = C.FAC; QS = [p ** a for p, a in FAC]
IDEM = [(N // q) * pow(N // q, -1, q) % N for q in QS]
def from_res(r): return sum(x * e for x, e in zip(r, IDEM)) % N
j3 = next(i for i, (p, a) in enumerate(FAC) if p == 3); a3 = FAC[j3][1]; MOV = [j for j in range(len(QS)) if j != j3]
j5 = next((i for i, (p, a) in enumerate(FAC) if p == 5), None)
def ok_digit(j, r): return not (MISS5 and j == j5 and r % 5 == 4)
if START:
    n0, bs = START.split(':'); n0 = int(n0); B0 = [int(x) for x in bs.split(',')]; assert len(B0) == m
    R = []
    for b in B0:
        r = []
        for (p, a), q in zip(FAC, QS):
            a0 = 0
            while n0 % p ** (a0 + 1) == 0 and a0 < a: a0 += 1
            r.append(b % p ** a0 if a0 else 0)
        R.append(r)
else: R = [[0] * len(QS) for _ in range(m)]
if MODE.startswith('tree'):
    first = tuple(int(x) for x in MODE.split('=')[1].split(',')) if '=' in MODE else None
    TREE = tree3.order_of(m, first); VAL = tree3.value_of(m, first); assert len(TREE) <= a3, (len(TREE), a3)
    alive = [(list(range(m)), 0)]; lev = 0
    for size, sp in TREE:
        k = next(i for i, (mem, r) in enumerate(alive) if len(mem) == size); mem, r = alive.pop(k); pos = 0
        for dg, part in enumerate(sp): alive.append((mem[pos:pos + part], r + dg * 3 ** lev)); pos += part
        lev += 1
    for mem, r in alive:
        for i in mem: R[i][j3] = r
    if not START:
        for i in range(0, m, 2):                      # a start of pairs: two neighbours of one leaf get the same residues
            for j in MOV:
                while True:
                    x = rng.randrange(QS[j])
                    if ok_digit(j, x): break
                R[i][j] = x
                if i + 1 < m: R[i + 1][j] = x
else: assert MODE == 'start' and START
def list5(R): return tuple(sorted(collections.Counter(r[j5] % 5 for r in R).values(), reverse=True))
if LIST5 and not START:
    assert sum(LIST5) == m and all(v % 2 == 0 for v in LIST5); prs = list(range(0, m, 2)); rng.shuffle(prs); pos = 0
    for c, size in enumerate(LIST5):
        for i in prs[pos:pos + size // 2]:
            for k in (i, i + 1): R[k][j5] = R[k][j5] - R[k][j5] % 5 + c
        pos += size // 2
if LIST5: assert list5(R) == LIST5, list5(R)
def twins(R, i): return [k for k in range(m) if R[k] == R[i]]
def newres(j, old, level=None):
    p, a = FAC[j]
    for _ in range(50):
        if a > 1:
            lev = rng.randrange(a) if level is None else level; od = (old // p ** lev) % p; x = old + ((od + rng.randrange(1, p)) % p - od) * p ** lev
        else: x = (old + rng.randrange(1, QS[j])) % QS[j]
        if ok_digit(j, x): return x
    return old
def fan(R2, j, cls):
    p, a = FAC[j]; mem = [k for k in range(m) if R2[k][j] % p == cls]
    if len(mem) < 2: return
    if rng.random() < 0.5:
        seen = {}; units = []
        for k in mem: seen.setdefault(tuple(R2[k]), []).append(k)
        units = list(seen.values())
    else: units = [[k] for k in mem]
    rng.shuffle(units); kmax = min(p, len(units)); k = kmax if rng.random() < 0.5 else rng.randint(1, kmax)
    digs = rng.sample(range(p), k); assign = digs + [rng.choice(digs) for _ in range(len(units) - k)]; rng.shuffle(assign)
    for u, dg in zip(units, assign):
        for i in u: R2[i][j] = R2[i][j] % p + dg * p + (R2[i][j] // p ** 2) * p ** 2
def move(R):
    R2 = [list(r) for r in R]; x = rng.random(); i = rng.randrange(m); j = rng.choice(MOV); p, a = FAC[j]
    if x < 0.22: R2[i][j] = newres(j, R2[i][j])
    elif x < 0.42:
        new = newres(j, R2[i][j])
        for k in twins(R, i): R2[k][j] = new
    elif x < 0.62:
        i2 = rng.randrange(m); g1 = twins(R, i) if rng.random() < 0.5 else [i]; g2 = twins(R, i2) if len(g1) > 1 else [i2]
        if set(g1) & set(g2): return R2
        if a > 1 and rng.random() < 0.6:
            lev = rng.randrange(a); d1 = (R[i][j] // p ** lev) % p; d2 = (R[i2][j] // p ** lev) % p
            for k in g1: R2[k][j] += (d2 - d1) * p ** lev
            for k in g2: R2[k][j] += (d1 - d2) * p ** lev
        else:
            r1, r2 = R[i][j], R[i2][j]
            for k in g1: R2[k][j] = r2
            for k in g2: R2[k][j] = r1
    elif x < 0.72: R2[i][j] = R[rng.randrange(m)][j]
    else:
        js = [jj for jj in MOV if FAC[jj][1] > 1]
        if not js: return R2
        j = rng.choice(js); p = FAC[j][0]; classes = collections.Counter(r[j] % p for r in R)
        if x < 0.86: fan(R2, j, rng.choice(list(classes)))
        else:
            big = [c for c, v in classes.items() if v >= p]
            for c in (rng.sample(big, 2) if len(big) >= 2 else rng.sample(list(classes), min(2, len(classes)))): fan(R2, j, c)
    return R2
def lists(B):
    out = []
    for q in (3, 9, 27, 5, 25, 7, 11, 13):
        if N % q == 0: out.append('%d: %s' % (q, tuple(sorted(collections.Counter(b % q for b in B).values(), reverse=True))))
    return '; '.join(out)
B = [from_res(r) for r in R]; cur = C.count(B)
print('m', m, 'on Z_%d = %s' % (N, FAC), 'divisors', len(C.DIV) + 1, 'prime', C.P, 'seed', SEED, 'mode', MODE, 'miss5' if MISS5 else '', ('list5 %s' % (LIST5,)) if LIST5 else '', 'temperatures', T0, T1, 'cycles', CYCLES, flush=True)
print('start', sorted(B), 'count', cur, '| classes', lists(B), flush=True)
best = cur; bestB = sorted(B); evals = 0; nacc = 0
while time.time() - t_begin < SECONDS:
    frac = (time.time() - t_begin) / SECONDS; cyc = (frac * CYCLES) % 1.0; temp = T0 * (T1 / T0) ** cyc
    R2 = move(R)
    if R2 == R: continue
    if LIST5 and list5(R2) != LIST5: continue
    B2 = [from_res(r) for r in R2]; c2 = C.count(B2); evals += 1
    if c2 > best:
        best = c2; bestB = sorted(B2); print('BEST %d at %.0f s (count %d), %d different values | %s' % (c2, time.time() - t_begin, evals, len(set(B2)), lists(B2)), flush=True)
    if c2 >= cur or rng.random() < math.exp((c2 - cur) / temp): R, cur = R2, c2; nacc += 1
print('seconds %.0f  counts made %d  moves taken %d' % (time.time() - t_begin, evals, nacc), flush=True)
from exactmulti import count_multi
items = sorted(collections.Counter(bestB).items()); ex = count_multi(items, N); ex = ex[0] if isinstance(ex, tuple) else ex
tot, firstd = C.count(bestB, by_divisor=True)
print('END best %d; EXACT %d (%s); start %d; %d different values; elements %s' % (best, ex, 'EQUAL' if ex == best else 'DIFFERENT', C.count(B0) if START else -1, len(set(bestB)), bestB), flush=True)
print('   classes ' + lists(bestB)); print('   least bad divisor (fast count): ' + ', '.join('%d: %d' % kv for kv in sorted(firstd.items())))
