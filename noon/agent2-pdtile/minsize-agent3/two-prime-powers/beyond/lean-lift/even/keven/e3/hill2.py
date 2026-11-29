"""Hill-climb with a tail: objective J(D) = K_same(D) + the gain of an infinite chain of pairs of 3 attached below D
(elements = 0 modulo L): on the signings in which every slot not = 0 (mod 3^k) has sum 0, the chain is seen at the
deeper powers of 3 and gives one more value v_1 + 6 or v_1 - 6 (1/12 each), counted if it is not a value of D.
J is a lower bound for the supremum of K_same(D + chain of depth n) over n.  It removes the advantage that fours
have at the LAST level of 3 on a fixed modulus.  usage: hill2.py kind k 'q:m,..' seconds seed maxstates maxslots"""
import sys, time, random
from fractions import Fraction as Fr
import numpy as np
from kev import analyse, factor
from fam import build

kind, k = sys.argv[1], int(sys.argv[2])
qs = {int(a.split(':')[0]): int(a.split(':')[1]) for a in sys.argv[3].split(',')}
secs, seed, maxstates, maxslots = float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
random.seed(seed)
L, start = build(k, qs, 'F' if kind == 'X' else kind)


def fresh():
    """kind X: a random decoration of 3 to 8 groups of 2 or 4 (sometimes 1 or 3) elements at random residues."""
    if kind != 'X':
        return norm(start)
    while True:
        sl = norm([(random.randrange(L), random.choice((2, 2, 2, 4, 1, 3))) for _ in range(random.randint(3, 8))])
        if 2 <= len(sl) <= maxslots and nstates(sl) <= maxstates:
            return sl
pp = [p ** a for p, a in factor(L).items()]
P3 = 3 ** factor(L)[3]


def J(sl):
    ks, ko, per, (T, W, vals, newmask, ds) = analyse(L, sl, want_states=True)
    r = sum(m for b, m in sl)
    cols = [i for i, (b, m) in enumerate(sl) if b % P3]
    z = (T[:, cols] == 0).all(axis=1) if cols else np.ones(T.shape[0], dtype=bool)
    v1 = vals[:, 0]
    g = 0
    for off in (6, -6):
        hit = (vals == (v1 + off)[:, None]).any(axis=1)
        g += int(W[z & ~hit].sum())
    return ks + Fr(g, 12 * 2 ** r), ks, per


def nstates(sl):
    n = 1
    for b, m in sl:
        n *= m + 1
    return n


def norm(sl):
    d = {}
    for b, m in sl:
        d[b % L] = d.get(b % L, 0) + m
    return sorted((b, m) for b, m in d.items() if m > 0)


def neighbour(sl):
    sl = list(sl)
    mv = random.random()
    i = random.randrange(len(sl))
    b, m = sl[i]
    if mv < 0.45:
        q = random.choice(pp)
        sl[i] = ((b + (L // q) * pow(L // q, -1, q) * random.randrange(1, q)) % L, m)
    elif mv < 0.6:
        sl[i] = (random.randrange(L), m)
    elif mv < 0.75:
        nm = m + random.choice((-2, -1, 1, 2))
        if nm <= 0:
            sl.pop(i)
        else:
            sl[i] = (b, nm)
    elif mv < 0.9:
        if random.random() < 0.5:
            q = random.choice(pp)
            nb = (b + (L // q) * pow(L // q, -1, q) * random.randrange(1, q)) % L
        else:
            nb = random.randrange(L)
        sl.append((nb, 2))
    else:
        if len(sl) > 2:
            sl.pop(i)
    return norm(sl)


t0 = time.time()
cur = fresh()
jc, kc, per = J(cur)
best, jb = cur, jc
print(f"start Z_{L} J = {jc} = {float(jc):.10f}  K = {float(kc):.10f} slots={cur}", flush=True)
ev = fails = restarts = 0
seen = {}
while time.time() - t0 < secs:
    nb = neighbour(cur)
    if len(nb) > maxslots or nstates(nb) > maxstates or len(nb) < 2:
        continue
    key = tuple(nb)
    if key in seen:
        jn = seen[key]
    else:
        jn, kn, pern = J(nb)
        ev += 1
        if len(seen) < 200000:
            seen[key] = jn
    if jn >= jc:
        fails = 0 if jn > jc else fails + 1
        cur, jc = nb, jn
        if jn > jb:
            best, jb = nb, jn
            jn, kn, pern = J(nb)
            print(f"t={time.time() - t0:.0f}s ev={ev} NEW BEST J = {jb} = {float(jb):.10f} K = {float(kn):.10f} slots={best}", flush=True)
            print("    " + "; ".join(f"{d}:{s}" for d, (s, o) in pern.items() if s), flush=True)
    else:
        fails += 1
    if fails > 400:
        restarts += 1
        fails = 0
        cur = fresh() if (restarts % 2 or kind == 'X') else best
        for _ in range(random.randrange(1, 6)):
            c2 = neighbour(cur)
            if 2 <= len(c2) <= maxslots and nstates(c2) <= maxstates:
                cur = c2
        jc = J(cur)[0]
        ev += 1
print(f"done: {time.time() - t0:.0f}s evaluations={ev} restarts={restarts} best J = {jb} = {float(jb):.10f} slots={best}", flush=True)
