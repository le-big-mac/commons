# Corollary D from outside: decorations of ANY shape on Z_L (primes 3, 5, 7 only), K_other from the definition;
# is anything above 337/512?  Random starts and climbing with plateau moves.   usage: rany.py L seconds seed
import sys, time, random
from fractions import Fraction
from rlib import *

L = int(sys.argv[1]); BUDGET = float(sys.argv[2]); rnd = random.Random(int(sys.argv[3]))
P = primes_of(L)
TOP = Fraction(337, 512)


def shape(D, M):
    D = list(D)
    while M % 3 == 0 and all(x % 3 == 0 for x in D):
        D = [x // 3 for x in D]; M //= 3
    if M % 3: return 'N'
    n1 = sum(1 for x in D if x % 3 == 1); n2 = sum(1 for x in D if x % 3 == 2)
    a, b = sorted((n1, n2))
    if (a, b) == (1, 1): return 'S11'
    if a == 1 and b % 2 == 1: return 'S1n'
    if a % 2 == 1 and b % 2 == 1: return 'OO'
    if a == 0 and b % 2 == 1: return 'M0'
    if a == 0: return 'E0'
    if a % 2 == 0 and b % 2 == 0: return 'EE'
    return 'M2'


def rows(D):
    n = 1
    for c in Counter(D).values(): n *= c + 1
    return n


def start():
    k = rnd.randrange(4)
    if k == 0:
        return [rnd.randrange(L) for _ in range(rnd.randrange(2, 12))]
    if k == 1:
        pool = [rnd.randrange(L) for _ in range(rnd.randrange(2, 6))]
        return [rnd.choice(pool) for _ in range(rnd.randrange(2, 14))]
    D = []
    for p in P:        # singles of some primes, lifted, with extras
        if rnd.random() < 0.8:
            j = rnd.randrange(vp(L, p))
            for t in range(1, p):
                x = (L // p ** vp(L, p)) * ((p ** j * t) % p ** vp(L, p)) * rnd.choice([1, 2, 4])
                if rnd.random() < 0.3: x += (L // p) * rnd.randrange(p)
                D.append(x % L)
    for _ in range(rnd.randrange(0, 4)):
        D.append(rnd.choice(D) if D and rnd.random() < 0.5 else rnd.randrange(L))
    return D or [1, 2]


def mutate(D):
    D = list(D)
    for _ in range(rnd.choice([1, 1, 2, 3])):
        k = rnd.randrange(4)
        if k == 0: D.append(rnd.randrange(L))
        elif k == 1 and len(D) > 2: D.pop(rnd.randrange(len(D)))
        elif k == 2: D.append(rnd.choice(D))
        else:
            i = rnd.randrange(len(D)); p = rnd.choice(P)
            D[i] = (D[i] + (L // p ** vp(L, p)) * rnd.randrange(1, p ** vp(L, p))) % L
    return D


best = {}; n = {}; above = []
t0 = time.time()
while time.time() - t0 < BUDGET:
    D = start()
    if rows(D) > 2 ** 16: continue
    K = K_other(D, L)
    for step in range(80):
        s = shape(D, L)
        n[s] = n.get(s, 0) + 1
        if s not in best or K > best[s][0]: best[s] = (K, sorted(D))
        if K > TOP: above.append((K, sorted(D))); print('ABOVE 337/512', K, sorted(D), flush=True)
        if time.time() - t0 > BUDGET: break
        E = mutate(D)
        if len(E) > 18 or rows(E) > 2 ** 15: continue
        KE = K_other(E, L)
        if KE >= K or rnd.random() < 0.03: D, K = E, KE
print('modulus', L, 'seconds', round(time.time() - t0), 'decorations counted (with repetitions along the climbs)', sum(n.values()))
for s in sorted(best):
    print(s, 'n =', n[s], 'largest K_other', best[s][0], float(best[s][0]), best[s][1])
print('above 337/512:', len(above))
