"""Hill-climbing among overlays on Z_(3^k * 25 * 7): the chain of 3 is fixed (a pair at t*3^(j-1) mod 3^k for
j = 1..k, t = 1, 2); what moves is the residue modulo 25 and modulo 7 of each pair, and up to four further groups at
0 mod 3^k (multiplicity 0, 2 or 4) with their residues modulo 25 and 7.  Exact K_same by kmult.analyse.
usage: slothill.py k seconds seed [v25]     ("v25": the first climb starts from the pattern of fam25.v25)
"""
import sys, time, random
from fractions import Fraction
from kmult import analyse

k = int(sys.argv[1]); secs = float(sys.argv[2]); seed = int(sys.argv[3]); start_v25 = len(sys.argv) > 4
rng = random.Random(seed)
L = 3 ** k * 175
_crt = {}


def crt(a, q, u):
    key = (a, q, u)
    if key not in _crt:
        for x in range(a % 3 ** k, L, 3 ** k):
            if x % 25 == q and x % 7 == u:
                _crt[key] = x
                break
    return _crt[key]


chain = [t * 3 ** (j - 1) for j in range(1, k + 1) for t in (1, 2)]
NB = 4


def decoration(S):
    D = [(crt(a, q, u), 2) for a, (q, u) in zip(chain, S[:2 * k])]
    D += [(crt(0, q, u), m) for (q, u, m) in S[2 * k:] if m > 0 and (q, u) != (0, 0)]
    return D


def value(S):
    return analyse(L, decoration(S))[0]


def rnd():
    return [(rng.randrange(25), rng.randrange(7)) for _ in chain] + [(rng.randrange(25), rng.randrange(7), rng.choice((0, 0, 2, 4))) for _ in range(NB)]


def v25():
    q = [4, 4, 1, 2, 3, 5, 10, 15, 20] + [0] * 40
    return [(q[i], (i // 2 + 1) if i // 2 < 6 else 0) for i in range(2 * k)] + [(0, 0, 0)] * NB


def move(S):
    S = list(S)
    i = rng.randrange(len(S))
    x = list(S[i])
    c = rng.random()
    if i >= 2 * k and c < 0.3:
        x[2] = rng.choice((0, 2, 4))
    elif c < 0.65:
        x[0] = rng.randrange(25) if rng.random() < 0.6 else 5 * rng.randrange(5)
    else:
        x[1] = rng.randrange(7)
    S[i] = tuple(x)
    if rng.random() < 0.3 and i < 2 * k:              # move the partner of the layer along
        j = i ^ 1
        S[j] = (S[i][0], S[i][1]) if rng.random() < 0.5 else (S[j][0], S[i][1])
    return S


t0 = time.time(); best = (Fraction(0), None); evals = 0; restarts = 0
while time.time() - t0 < secs:
    S = v25() if (start_v25 and restarts == 0) else rnd()
    restarts += 1
    cur = value(S); evals += 1; fails = 0
    while fails < 400 and time.time() - t0 < secs:
        S2 = move(S)
        v = value(S2); evals += 1
        if v > cur or (v == cur and rng.random() < 0.3):
            fails = 0 if v > cur else fails + 1
            S, cur = S2, v
        else:
            fails += 1
    if cur > best[0]:
        best = (cur, S)
        ks, ko, per = analyse(L, decoration(S))
        print(f"record k={k} K_same={ks}={float(ks):.8f} slots (q25,u7[,m])={S}", flush=True)
        print("   D=" + ",".join(f"{b}^{m}" for b, m in sorted(decoration(S))) + " | " + "; ".join(f"{d}:{s}" for d, (s, o) in per.items() if s), flush=True)
print(f"END k={k} Z_{L} seed={seed} secs={secs} restarts={restarts} evaluations={evals} best={best[0]}={float(best[0]):.8f}")
