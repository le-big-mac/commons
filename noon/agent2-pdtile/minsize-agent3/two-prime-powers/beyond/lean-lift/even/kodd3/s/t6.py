"""Check by exact counts of the referee's Lemma 4 (a'): D of shape (S11) on Z_(3M); q, y primes >= 5 of M with the single
structure (levels j_q, j_y), b_1 or b_2 a q-single (q of type 3).  Then for every e | M with exactly the primes q and y:
A_e = P(v_e(D°) new at e, v_e != r mod 2) = 0 and B_e = P(v_e(D*) new at e, v_e = r-1 mod 2) = 0  (B_e = 0 if e does not
divide L'' = gcd(M, b_1 - b_2)).  From the definitions, all signings (slib.py).  Control: the same decorations built with
q NOT of type 3 (b_1, b_2 no singles, b_1 = b_2 mod M) are counted too; there B_e may be positive (and A_e must still be 0
by the parity v_1 +- q +- y = r).   usage: t6.py seed seconds"""
import sys, time, random, math
import numpy as np
from fractions import Fraction as Fr
from slib import divisors, factor, values, crt
from t3 import newmask
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
n3 = nc = 0; pairs3 = pairsc = 0; bad = 0; exist3 = 0; ypos = {"3": 0, "good": 0}; shared = 0; Bpos_control = 0; Apos_control = 0; maxr = 0
while time.time() - t0 < secs:
    M = rng.choice([35, 55, 77, 175, 245, 385, 275, 35, 55])
    fac = factor(M); ps = sorted(fac)
    q, y = rng.sample(ps, 2) if len(ps) == 2 else rng.sample(ps, 2)
    if q + y > 20 and rng.random() < 0.7: continue
    control = rng.random() < 0.25
    j = {q: rng.randint(0, fac[q] - 1), y: rng.randint(0, fac[y] - 1)}
    r = rng.randint(max(q, y) + 1, 16)
    idx = list(range(r))
    if control:
        pool = idx[2:]
        if len(pool) < q - 1 + y - 1: continue
        rng.shuffle(pool); Aq = pool[:q - 1]; Ay = pool[q - 1:q - 1 + y - 1]
    else:
        first = rng.choice([[0], [1], [0, 1]])
        rest = [x for x in idx if x not in first]
        if len(rest) < q - 1 - len(first): continue
        Aq = first + rng.sample(rest, q - 1 - len(first))
        mode = rng.choice(["disjoint", "any", "any"])
        cand = [x for x in idx if x not in Aq] if mode == "disjoint" else idx
        if len(cand) < y - 1: continue
        Ay = rng.sample(cand, y - 1)
    rng.shuffle(Aq); rng.shuffle(Ay); A = {q: Aq, y: Ay}
    D = []
    for x in range(r):
        rm = [((1 if x == 0 else 2 if x == 1 else 0), 3)]
        for p in ps:
            m = p**fac[p]
            if p in A:
                top = max(1, m // p**(j[p] + 1))
                res = (A[p].index(x) + 1) * p**j[p] + p**(j[p] + 1) * rng.randrange(top) if x in A[p] else p**(j[p] + 1) * rng.randrange(top)
            else: res = rng.choice([0, 0, 0, rng.randrange(m)])
            rm.append((res % m, m))
        D.append(crt(rm))
    if control: D[1] = crt([(2, 3), (D[0] % M, M)])
    Do = [b % M for b in D]; M2 = math.gcd(M, D[0] - D[1]); Ds = [D[0] % M2] + [b % M2 for b in D[2:]]
    vo = {e: values(Do, e) for e in divisors(M)}; vs = {e: values(Ds, e) for e in divisors(M2)}
    maxr = max(maxr, r)
    if control: nc += 1
    else:
        n3 += 1; ypos["3" if (0 in Ay or 1 in Ay) else "good"] += 1
        if set(Aq) & set(Ay): shared += 1
    for e in divisors(M):
        if sorted(factor(e)) != sorted([q, y]): continue
        nw, v = newmask(vo, e); Ae = int((nw & (((v - r) % 2) != 0)).sum()); Be = 0
        if M2 % e == 0:
            nw2, v2 = newmask(vs, e); Be = int((nw2 & (((v2 - (r - 1)) % 2) == 0)).sum())
        if control:
            pairsc += 1; Bpos_control += Be > 0; Apos_control += Ae > 0
        else:
            pairs3 += 1
            if vo[e][0].any(): exist3 += 1
            if Ae or Be: bad += 1; print("FAILURE", M, q, y, j, A, D, e, Ae, Be, flush=True)
print("seed", seed, ": decorations with q of type 3:", n3, "(y of type 3 too:", ypos["3"], "; y good:", ypos["good"], "; q and y sharing a single:", shared, "); largest size", maxr)
print("pairs (decoration, e with exactly the primes q, y):", pairs3, "; D° has a value at e for some signing in", exist3, "; A_e or B_e positive (failures):", bad)
print("control (q, y good and compatible, b_1 = b_2 mod M):", nc, "decorations,", pairsc, "pairs; B_e positive in", Bpos_control, "; A_e positive in", Apos_control)
