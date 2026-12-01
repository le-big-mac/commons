"""agent3, 1 December 2026.  A search among multisets of K pairs on an odd modulus N for many bad signings, with the
fast count of pairsmitm.py (a test modulo a prime: every count is an upper bound, to be recounted exactly for what
matters).  Three ways of holding a shape:
  free        nothing held;
  a,b,c       the numbers of PAIRS in the three classes modulo 3 held (as in annealpairs.py);
  tree        the residues modulo the power of 3 are FIXED from the best tree of tree3.py for 2K elements (one class parts
              at each level of 3, in the order that tree3.py finds), and only the residues at the other primes move;
  tree=a,b,c  the same with the first split (a, b, c) (in elements) prescribed, the rest of the tree the best below it.
Moves: one pair gets another residue at one prime power (for a power of 3 or 5^2: one digit); or the residue of
another pair there; or two pairs exchange their residues there.  Annealing with a saw-tooth of CYCLES coolings from T0
to T1.   usage: psearch.py K N SEED SECONDS T0 T1 MODE [CYCLES] [start=b1,...,bK]"""
import sys, time, math, random, collections
import numpy as np
from pairsmitm import Setup, factor
import tree3

K = int(sys.argv[1]); N = int(sys.argv[2]); SEED = int(sys.argv[3]); SECONDS = float(sys.argv[4]); T0 = float(sys.argv[5]); T1 = float(sys.argv[6]); MODE = sys.argv[7]
CYCLES = int(sys.argv[8]) if len(sys.argv) > 8 and '=' not in sys.argv[8] else 6
START = [int(x) for x in a.split('=')[1].split(',')] if (a := next((x for x in sys.argv[8:] if x.startswith('start=')), None)) else None
rng = random.Random(SEED); t_begin = time.time(); m = 2 * K
S = Setup(N, K); FAC = S.FAC; QS = [p ** a for p, a in FAC]
IDEM = []
for q in QS:
    r = N // q; IDEM.append(r * pow(r, -1, q) % N)
def from_res(r): return sum(x * e for x, e in zip(r, IDEM)) % N
def to_res(b): return [b % q for q in QS]
j3 = [i for i, (p, a) in enumerate(FAC) if p == 3]; j3 = j3[0] if j3 else None
a3 = FAC[j3][1] if j3 is not None else 0
def split_pairs(R):
    c = collections.Counter(r[j3] % 3 for r in R); return tuple(sorted(c.values(), reverse=True)) + (0,) * (3 - len(c))
def first_split(B):
    for j in range(1, a3 + 1):
        c = collections.Counter(b % 3 ** j for b in B)
        if len(c) > 1: return tuple(sorted((2 * v for v in c.values()), reverse=True))
    return (m,)

TREE = None; HOLD = None
if MODE.startswith('tree'):
    first = tuple(int(x) for x in MODE.split('=')[1].split(',')) if '=' in MODE else None
    TREE = tree3.order_of(m, first); VAL = tree3.value_of(m, first)
    assert len(TREE) <= a3, 'the tree has %d levels and the modulus only 3^%d' % (len(TREE), a3)
    # the residues modulo 3^a3: one class parts at each level, in the order of the tree
    alive = [(list(range(K)), 0)]; lev = 0
    for size, sp in TREE:
        k = next(i for i, (members, r) in enumerate(alive) if 2 * len(members) == size)
        members, r = alive.pop(k); pos = 0
        for dg, part in enumerate(sp):
            alive.append((members[pos:pos + part // 2], r + dg * 3 ** lev)); pos += part // 2
        lev += 1
    R3 = [0] * K
    for members, r in alive:
        for i in members: R3[i] = r
    MOVABLE = [j for j in range(len(QS)) if j != j3]
elif MODE != 'free':
    HOLD = tuple(sorted((int(x) for x in MODE.split(',')), reverse=True)); MOVABLE = list(range(len(QS)))
else:
    MOVABLE = list(range(len(QS)))

if START:
    R = [to_res(b) for b in START]; assert len(R) == K
else:
    R = [[rng.randrange(q) for q in QS] for _ in range(K)]
    if TREE:
        for i in range(K): R[i][j3] = R3[i]
    elif HOLD:
        order = list(range(K)); rng.shuffle(order); pos = 0
        for c, size in enumerate(HOLD):
            for i in order[pos:pos + size]: R[i][j3] = R[i][j3] - R[i][j3] % 3 + c
            pos += size
if HOLD: assert split_pairs(R) == HOLD, split_pairs(R)

def move(R):
    R2 = [list(r) for r in R]; kind = rng.random(); i = rng.randrange(K); j = rng.choice(MOVABLE); p, a = FAC[j]; q = QS[j]
    if kind < 0.2:
        i2 = rng.randrange(K); R2[i][j], R2[i2][j] = R2[i2][j], R2[i][j]
    elif kind < 0.4:
        i2 = rng.randrange(K); R2[i][j] = R2[i2][j]
    elif a > 1:
        lev = rng.randrange(a); old = (R2[i][j] // p ** lev) % p; new = (old + rng.randrange(1, p)) % p; R2[i][j] += (new - old) * p ** lev
    else:
        R2[i][j] = (R2[i][j] + rng.randrange(1, q)) % q
    return R2

B = [from_res(r) for r in R]; cur = S.count(B)
print('K', K, 'pairs on Z_%d = %s' % (N, FAC), 'divisors', len(S.DIV) + 1, 'prime', S.P, 'seed', SEED, 'mode', MODE, 'temperatures', T0, T1, 'cycles', CYCLES, flush=True)
if TREE: print('the tree: %s; its part from the powers of 3, outside sum 0: %d; sum 0: %d' % ('; '.join('%d -> %s' % (n, sp) for n, sp in TREE), VAL, S.sum0), flush=True)
print('start', sorted(B), 'first split', first_split(B), 'count', cur, flush=True)
best = cur; bestB = sorted(B); evals = 0; nacc = 0; last_print = 0
while time.time() - t_begin < SECONDS:
    frac = (time.time() - t_begin) / SECONDS; cyc = (frac * CYCLES) % 1.0; temp = T0 * (T1 / T0) ** cyc
    R2 = move(R)
    if R2 == R: continue
    if HOLD and split_pairs(R2) != HOLD: continue
    B2 = [from_res(r) for r in R2]; c2 = S.count(B2); evals += 1
    if c2 > best:
        best = c2; bestB = sorted(B2)
        if time.time() - last_print > 20 or True:
            print('BEST %d at %.0f s (count %d): first split %s: %s' % (c2, time.time() - t_begin, evals, first_split(B2), bestB), flush=True); last_print = time.time()
    if c2 >= cur or rng.random() < math.exp((c2 - cur) / temp):
        R, cur = R2, c2; nacc += 1
tot, first = S.count(bestB, by_divisor=True); assert tot == best
def classes(B, q): return tuple(sorted((2 * v for v in collections.Counter(b % q for b in B).values()), reverse=True))
print('seconds %.0f  counts made %d  moves accepted %d' % (time.time() - t_begin, evals, nacc))
print('END best %d (an upper bound, by the test modulo %d)  first split %s  pairs at %s' % (best, S.P, first_split(bestB), bestB))
print('   classes of elements modulo ' + '; '.join('%d: %s' % (q, classes(bestB, q)) for q in (3, 9, 27, 5, 7, 11, 13, 25) if N % q == 0))
print('   first passing at the divisor: ' + ', '.join('%d: %d' % kv for kv in sorted(first.items())))
