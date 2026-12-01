"""agent3, 1 December 2026.  A search among multisets that need not be pairs: a start multiset on Z_n0 is carried to
Z_N (n0 | N; N has 5^2) and ONLY the second digit of 5 of single elements moves (the residue modulo 25 inside the class
modulo 5); the residues modulo the powers of 3, modulo 5, 7, 11 and 13 stay.  The move is the one by which the planner
for twenty-four elements built its multiset (round24/plan/plan24.md, its 3.3): elements that were a pair may part at
the second level of 5.  Moves: one element gets another second digit; or it and an equal element together; or it takes
the second digit of another element of its class modulo 5; or two elements of one class modulo 5 exchange theirs.
Counts by multimitm.py (a test modulo a prime near 2^55: upper bounds); the END is recounted exactly by exactmulti.py.
usage: msearch.py N SEED SECONDS T0 T1 n0:b1,...,bm [CYCLES]"""
import sys, time, math, random, collections
from multimitm import Counter
from exactmulti import count_multi
N = int(sys.argv[1]); SEED = int(sys.argv[2]); SECONDS = float(sys.argv[3]); T0 = float(sys.argv[4]); T1 = float(sys.argv[5])
n0, bs = sys.argv[6].split(':'); n0 = int(n0); B0 = [int(x) for x in bs.split(',')]; CYCLES = int(sys.argv[7]) if len(sys.argv) > 7 else 4
rng = random.Random(SEED); t_begin = time.time(); m = len(B0); assert N % n0 == 0 and N % 25 == 0 and N % 125 != 0
C = Counter(N); M = N // 25                    # the part of N prime to 5
# an element is (its residue modulo M, its residue modulo 5, its second digit of 5)
def lift(b):
    r25 = b % 25 if n0 % 25 == 0 else b % 5
    return [b % M, r25 % 5, r25 // 5]
eM = 25 * pow(25, -1, M) % N; e25 = M * pow(M, -1, 25) % N
def build(E): return [(r * eM + (c + 5 * d) * e25) % N for r, c, d in E]
E = [lift(b) for b in B0]
assert sorted(x % n0 for x in build(E)) == sorted(b % n0 for b in B0)
def move(E):
    E2 = [list(e) for e in E]; kind = rng.random(); i = rng.randrange(m)
    same = [t for t in range(m) if t != i and E2[t][1] == E2[i][1]]
    if kind < 0.3:
        E2[i][2] = (E2[i][2] + rng.randrange(1, 5)) % 5
    elif kind < 0.55:
        twins = [t for t in range(m) if t != i and E2[t] == E2[i]]; d = (E2[i][2] + rng.randrange(1, 5)) % 5; E2[i][2] = d
        if twins: E2[twins[0]][2] = d
    elif kind < 0.8 and same:
        E2[i][2] = E2[rng.choice(same)][2]
    elif same:
        t = rng.choice(same); E2[i][2], E2[t][2] = E2[t][2], E2[i][2]
    return E2
B = build(E); cur = C.count(B); start = cur
print('m', m, 'on Z_%d = %s' % (N, C.FAC), 'divisors', len(C.DIV) + 1, 'prime', C.P, 'seed', SEED, 'temperatures', T0, T1, 'cycles', CYCLES, flush=True)
print('start', sorted(B), 'count', cur, flush=True)
best = cur; bestB = sorted(B); evals = 0; nacc = 0
while time.time() - t_begin < SECONDS:
    frac = (time.time() - t_begin) / SECONDS; temp = T0 * (T1 / T0) ** ((frac * CYCLES) % 1.0)
    E2 = move(E)
    if sorted(map(tuple, E2)) == sorted(map(tuple, E)): continue
    B2 = build(E2); c2 = C.count(B2); evals += 1
    if c2 > best:
        best = c2; bestB = sorted(B2); print('BEST %d (+%d) at %.0f s (count %d): %d different values: %s' % (c2, c2 - start, time.time() - t_begin, evals, len(set(B2)), bestB), flush=True)
    if c2 >= cur or rng.random() < math.exp((c2 - cur) / temp): E, cur = E2, c2; nacc += 1
items = sorted(collections.Counter(bestB).items()); ex, first = count_multi(items, N)
print('seconds %.0f  counts made %d  moves accepted %d' % (time.time() - t_begin, evals, nacc))
print('END best %d; EXACT %d (%s); %d more than the start\'s %d; %d different values; elements %s' % (best, ex, 'EQUAL' if ex == best else 'DIFFERENT', ex - start, start, len(items), bestB))
print('   first bad at the divisor: ' + ', '.join('%d: %d' % kv for kv in sorted(first.items())))
