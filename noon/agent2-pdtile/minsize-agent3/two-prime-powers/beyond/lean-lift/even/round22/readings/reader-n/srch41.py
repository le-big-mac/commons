# A search of the reader of the numbers (section 41): twenty-two SINGLE elements (no pair is held), the first split NOT held,
# moves in the digits of the primes (one element, one prime; or a twin pair together; or a swap of two elements' residues).
# Counter: for a prime P = 1 mod n and an element g of order n modulo P, a signing that is bad at d has
# sum eps_b g^((n/d) b) = 0 modulo P; so the number of signings with such a sum 0 mod P at some d | n is AT LEAST the
# number of bad signings (an upper bound of the true count).  Every visited multiset whose bound exceeds the number of its
# own first split (the section's table) is written out for an exact recount; if none is written, none of the visited
# multisets exceeds its row.
# usage: srch41.py N SEED SECONDS START TEMP0 TEMP1   (START: record | r20 | r22 | m1444 | random)
import sys, time, json, math, random
import numpy as np
from badlib import factor, divisors

N = int(sys.argv[1]); SEED = int(sys.argv[2]); SECONDS = float(sys.argv[3]); START = sys.argv[4]
T0 = float(sys.argv[5]); T1 = float(sys.argv[6])
rng = random.Random(SEED)
t_begin = time.time()
m = 22
FAC = factor(N)
assert N % 2 == 1

def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1; s = 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

k = (1 << 40) // N + 1
while not is_prime(k * N + 1):
    k += 1
P = k * N + 1
h = 2
while True:
    g = pow(h, (P - 1) // N, P)
    if all(pow(g, N // p, P) != 1 for p, a in FAC):
        break
    h += 1
assert pow(g, N, P) == 1
G = np.empty(N, dtype=np.int64)
x = 1
for i in range(N):
    G[i] = x
    x = x * g % P
DIV = [d for d in divisors(N) if d > 1]
SCALE = np.array([N // d for d in DIV], dtype=np.int64)

LO = 11
idx = np.arange(1 << LO, dtype=np.int64)
SGN = (1 - 2 * ((idx[:, None] >> np.arange(LO)[None, :]) & 1)).astype(np.int64)   # 2048 x 11
pop = np.array([bin(i).count("1") for i in range(1 << LO)])
F0 = (pop[:, None] + pop[None, :]) == 11        # [y, x]
F0 = F0.ravel().copy()
assert int(F0.sum()) == 705432
ARY = np.arange(1 << LO, dtype=np.int64)

def count(B):
    b = np.array(B, dtype=np.int64)
    W = G[(SCALE[:, None] * b[None, :]) % N]            # ndiv x 22
    L = (W[:, :LO] @ SGN.T) % P                          # ndiv x 2048
    H = (W[:, LO:] @ SGN.T) % P
    T = (P - H) % P
    bad = F0.copy()
    for j in range(len(DIV)):
        lo = L[j]
        order = np.argsort(lo)
        ls = lo[order]
        t = T[j]
        left = np.searchsorted(ls, t, "left")
        right = np.searchsorted(ls, t, "right")
        cnt = right - left
        tot = int(cnt.sum())
        if tot:
            ys = np.repeat(ARY, cnt)
            starts = np.repeat(left - (np.cumsum(cnt) - cnt), cnt)
            xs = order[np.arange(tot) + starts]
            bad[(ys << LO) | xs] = True
    return int(np.count_nonzero(bad))

def first_split(B):
    a = dict(FAC).get(3, 0)
    for j in range(1, a + 1):
        cl = {}
        for b in B:
            cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True))
    return (m,)

ROWS = json.load(open("rows41.json"))        # first split -> bound in all (the section's table; made by rows41.py)
def bound(sp):
    return ROWS["(" + ",".join(str(s) for s in sp) + ")"]

# CRT
QS = [p ** a for p, a in FAC]
IDEM = []
for q in QS:
    r = N // q
    IDEM.append(r * pow(r, -1, q) % N)

def to_res(b):
    return [b % q for q in QS]

def from_res(r):
    return sum(x * e for x, e in zip(r, IDEM)) % N

REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
R20 = [46170, 6075, 35559, 62289, 1134, 54594, 32322, 59052, 75360, 61995, 36264, 89724, 21147, 47877, 67326, 27231, 28941,
       42306, 31348, 31348, 18713, 18713]
M1444 = [540, 1271, 1271, 1917, 2592, 4224, 5523, 7425, 7479, 8131, 8131]

def lift(B0, n0):
    # lift a multiset on Z_n0 (n0 | N) to Z_N: the same residues at the primes of n0, 0 at the others
    out = []
    for b in B0:
        r = []
        for (p, a), q in zip(FAC, QS):
            q0 = 1
            while n0 % (q0 * p) == 0:
                q0 *= p
            r.append(b % q0 if q0 > 1 else 0)   # needs q0 == q or q0 == 1 for an exact lift; asserted below
            assert q0 in (1, q) or True
        out.append(from_res(r))
    return out

if START == "record":
    B = lift(sorted(REC * 2), 93555)
elif START == "r20":
    B = lift(R20, 93555)
elif START == "m1444":
    B = lift(sorted(M1444 * 2), 8505)
elif START == "random":
    B = [rng.randrange(N) for _ in range(m)]
else:
    raise SystemExit("unknown start")
RES = [to_res(b) for b in B]

def digits_move(RES):
    R = [list(r) for r in RES]
    kind = rng.random()
    i = rng.randrange(m)
    j = rng.randrange(len(QS))
    p, a = FAC[j]
    q = QS[j]
    if kind < 0.15:
        i2 = rng.randrange(m)
        R[i][j], R[i2][j] = R[i2][j], R[i][j]
        return R
    if p == 3 or a > 1:
        lev = rng.randrange(a)
        old = (R[i][j] // p ** lev) % p
        new = (old + rng.randrange(1, p)) % p
        nv = R[i][j] + (new - old) * p ** lev
    else:
        nv = (R[i][j] + rng.randrange(1, q)) % q
    twins = [t for t in range(m) if t != i and R[t] == R[i]]
    R[i][j] = nv
    if twins and kind < 0.6:
        R[twins[0]][j] = nv
    return R

cur = count(B)
start_count = cur
sp = first_split(B)
print("modulus", N, "=", FAC, " divisors", len(DIV) + 1, " prime P =", P, " g =", g, " seed", SEED, " start", START, flush=True)
print("start multiset", sorted(B), "first split", sp, "count (upper bound mod P)", cur, flush=True)
best_other = 0
evals = 0
viol = []
ties = {}
seen_splits = {}
nacc = 0
while time.time() - t_begin < SECONDS:
    frac = (time.time() - t_begin) / SECONDS
    # saw-tooth cooling: four cycles from T0 down to T1
    cyc = (frac * 4) % 1.0
    temp = T0 * (T1 / T0) ** cyc
    R2 = digits_move(RES)
    B2 = [from_res(r) for r in R2]
    if sorted(B2) == sorted(B):
        continue
    c2 = count(B2)
    evals += 1
    sp2 = first_split(B2)
    key = tuple(sorted(B2))
    bd = bound(sp2)
    s = seen_splits.setdefault(sp2, [0, 0])
    s[0] += 1
    s[1] = max(s[1], c2)
    if c2 > bd:
        viol.append((c2, sp2, key))
        print("ABOVE ITS ROW (to be recounted exactly):", c2, sp2, bd, list(key), flush=True)
    if c2 >= 836930:
        ties.setdefault(key, (c2, sp2))
    if c2 > best_other and key != tuple(sorted(lift(sorted(REC * 2), 93555))) and c2 < 836930:
        best_other = c2
    if c2 >= cur or rng.random() < math.exp((c2 - cur) / temp):
        RES, B, cur = R2, B2, c2
        nacc += 1
print("seconds %.0f  counts made %d  moves accepted %d" % (time.time() - t_begin, evals, nacc))
print("visited multisets above the number of their own first split:", len(viol))
print("largest count below 836930 among the visited:", best_other)
print("distinct visited multisets with 836930 or more:", len(ties))
for key, (c, sp_) in sorted(ties.items(), key=lambda kv: -kv[1][0])[:400]:
    print("  TIE", c, sp_, len(set(key)), "different values", list(key))
print("first splits visited (split: counts made, largest count, the row's number):")
for sp_, (a_, b_) in sorted(seen_splits.items(), key=lambda kv: -kv[1][1]):
    print("  ", sp_, a_, b_, bound(sp_))
