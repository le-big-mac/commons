"""Hill-climb around a structured start, exact K_same by kev.analyse.
usage: hill.py kind k 'q:m,q:m' seconds seed maxstates [maxslots]
Moves: change one coordinate (modulo one prime power) of a slot; move a slot anywhere; change a multiplicity;
add a pair; remove a slot.  Accept if K_same >= current (ties accepted); report every strict improvement."""
import sys, time, random
from fractions import Fraction as Fr
from kev import analyse, factor
from fam import build

kind, k = sys.argv[1], int(sys.argv[2])
qs = {int(a.split(':')[0]): int(a.split(':')[1]) for a in sys.argv[3].split(',')}
secs, seed, maxstates = float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
maxslots = int(sys.argv[7]) if len(sys.argv) > 7 else 12
random.seed(seed)
L, start = build(k, qs, kind)
pp = [p ** a for p, a in factor(L).items()]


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
        nb = (b + (L // q) * pow(L // q, -1, q) * random.randrange(1, q)) % L
        sl[i] = (nb, m)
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
cur = norm(start)
kc = analyse(L, cur)[0]
best, kb = cur, kc
print(f"start Z_{L} {kc} = {float(kc):.10f} slots={cur}", flush=True)
ev = 0
fails = 0
restarts = 0
seen = {}
while time.time() - t0 < secs:
    nb = neighbour(cur)
    if len(nb) > maxslots or nstates(nb) > maxstates or len(nb) < 2:
        continue
    key = tuple(nb)
    if key in seen:
        kn = seen[key]
    else:
        kn = analyse(L, nb)[0]
        ev += 1
        if len(seen) < 200000:
            seen[key] = kn
    if kn >= kc:
        if kn > kc:
            fails = 0
        else:
            fails += 1
        cur, kc = nb, kn
        if kn > kb:
            best, kb = nb, kn
            per = analyse(L, nb)[2]
            print(f"t={time.time() - t0:.0f}s ev={ev} NEW BEST {kb} = {float(kb):.10f} slots={best}", flush=True)
            print("    " + "; ".join(f"{d}:{s}" for d, (s, o) in per.items() if s), flush=True)
    else:
        fails += 1
    if fails > 400:
        restarts += 1
        fails = 0
        # restart: from the start, or from the best, with a few random moves
        cur = norm(start) if restarts % 2 else best
        for _ in range(random.randrange(1, 5)):
            c2 = neighbour(cur)
            if 2 <= len(c2) <= maxslots and nstates(c2) <= maxstates:
                cur = c2
        kc = analyse(L, cur)[0]
        ev += 1
print(f"done: {time.time() - t0:.0f}s evaluations={ev} restarts={restarts} best {kb} = {float(kb):.10f} slots={best}", flush=True)
