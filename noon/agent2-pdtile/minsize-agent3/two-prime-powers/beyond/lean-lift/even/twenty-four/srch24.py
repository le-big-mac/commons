# agent3, 1 December 2026.  A search for twenty-four elements on an odd modulus with many bad signings.
# The counter's method and the kinds of moves are those of srch41.py, the program of section 41's reader of the numbers
# (lean-lift/even/round22/readings/reader-n/): for a prime P = 1 mod N and an element g of order N modulo P, a signing
# that is bad at d has  sum eps_b g^((N/d) b) = 0  modulo P; the number of signings with such a sum 0 at some d | N is
# AT LEAST the number of bad signings, so every count here is an upper bound, to be recounted exactly for what matters.
# Twenty-four single elements; moves in the digits of the primes (one element at one prime power; a twin pair together;
# a swap of two elements' residues at one prime power).  The first split can be held.
# usage: srch24.py N SEED SECONDS START TEMP0 TEMP1 [HOLD]
#   START: rec24 | l20 | rec22 | pairs | random | file:PATH (a JSON list of 24 residues modulo a divisor N0 of N, with "n0")
#   HOLD:  a first split to keep, as 20,2,2 ; or - for none
import sys, time, json, math, random
import numpy as np

N = int(sys.argv[1]); SEED = int(sys.argv[2]); SECONDS = float(sys.argv[3]); START = sys.argv[4]
T0 = float(sys.argv[5]); T1 = float(sys.argv[6])
HOLD = tuple(int(x) for x in sys.argv[7].split(',')) if len(sys.argv) > 7 and sys.argv[7] != '-' else None
rng = random.Random(SEED)
t_begin = time.time()
m = 24
assert N % 2 == 1

def factor(n):
    out = []; p = 3
    while p * p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0: n //= p; a += 1
            out.append((p, a))
        p += 2
    if n > 1: out.append((n, 1))
    return out
def divisors(n):
    ds = [1]
    for p, a in factor(n): ds = [d * p ** i for d in ds for i in range(a + 1)]
    return sorted(ds)
def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

FAC = factor(N)
k = (1 << 40) // N + 1
while not is_prime(k * N + 1): k += 1
P = k * N + 1
h = 2
while True:
    g = pow(h, (P - 1) // N, P)
    if all(pow(g, N // p, P) != 1 for p, a in FAC): break
    h += 1
assert pow(g, N, P) == 1
G = np.empty(N, dtype=np.int64); x = 1
for i in range(N): G[i] = x; x = x * g % P
DIV = [d for d in divisors(N) if d > 1]
SCALE = np.array([N // d for d in DIV], dtype=np.int64)
LO = 12
idx = np.arange(1 << LO, dtype=np.int64)
SGN = (1 - 2 * ((idx[:, None] >> np.arange(LO)[None, :]) & 1)).astype(np.int64)      # 4096 x 12
pop = np.array([bin(i).count("1") for i in range(1 << LO)])
F0 = ((pop[:, None] + pop[None, :]) == 12).ravel().copy()
NF0 = int(F0.sum()); assert NF0 == 2704156
ARY = np.arange(1 << LO, dtype=np.int64)

def count(B):
    b = np.array(B, dtype=np.int64)
    W = G[(SCALE[:, None] * b[None, :]) % N]            # ndiv x 24
    L = (W[:, :LO] @ SGN.T) % P                          # ndiv x 4096
    H = (W[:, LO:] @ SGN.T) % P
    T = (P - H) % P
    bad = F0.copy()
    for j in range(len(DIV)):
        lo = L[j]; order = np.argsort(lo); ls = lo[order]; t = T[j]
        left = np.searchsorted(ls, t, "left"); right = np.searchsorted(ls, t, "right")
        cnt = right - left; tot = int(cnt.sum())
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
        for b in B: cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1: return tuple(sorted(cl.values(), reverse=True))
    return (m,)

QS = [p ** a for p, a in FAC]
IDEM = []
for q in QS:
    r = N // q; IDEM.append(r * pow(r, -1, q) % N)
def to_res(b): return [b % q for q in QS]
def from_res(r): return sum(x * e for x, e in zip(r, IDEM)) % N
def lift(B0, n0):
    """a multiset on Z_n0 (n0 | N) to Z_N: at each prime the residue modulo the power of it in n0, read as a number below that power"""
    assert N % n0 == 0
    out = []
    for b in B0:
        r = []
        for (p, a) in FAC:
            q0 = 1
            while n0 % (q0 * p) == 0: q0 *= p
            r.append(b % q0)
        out.append(from_res(r))
    return out

REC24 = [479, 479, 617, 617, 625, 625, 625, 625, 881, 881, 1232, 1232, 1395, 1395, 1395, 1395, 1826, 1826, 2063, 2063, 2243, 2243, 2804, 2804]   # on Z_2835: 3204966, first split (16,4,4)
A20 = [7, 7, 697, 697, 1060, 1060, 1504, 1504, 1540, 1540, 1878, 1878, 1954, 1954, 2101, 2101, 2228, 2228, 2371, 2371]                             # on Z_2835: 219190 (section 36's box)
REC22 = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]                                                              # pairs on Z_93555: 836930
if START == "rec24":
    B = lift(REC24, 2835)
elif START == "l20":
    # the class of twenty: 3a for a in the twenty of section 36's box (on Z_8505), and two pairs in the two other classes modulo 3
    assert N % 8505 == 0
    C = lift([3 * a for a in A20], 8505)
    p1 = rng.randrange(N); p1 += (1 - p1) % 3; p2 = rng.randrange(N); p2 += (2 - p2) % 3
    B = C + [p1 % N, p1 % N, p2 % N, p2 % N]
    assert first_split(B) == (20, 2, 2), first_split(B)
elif START == "rec22":
    assert N % 93555 == 0
    p1 = rng.randrange(N); B = lift(sorted(REC22 * 2), 93555) + [p1, p1]
elif START == "pairs":
    B = [rng.randrange(N) for _ in range(12)]; B = B + B
elif START == "random":
    B = [rng.randrange(N) for _ in range(m)]
elif START.startswith("file:"):
    J = json.load(open(START[5:])); B = lift(J["B"], J["n0"])
else:
    raise SystemExit("unknown start")
assert len(B) == m
if HOLD and first_split(B) != HOLD:
    # make the start fit the held split: put the elements into the classes modulo 3 in the held sizes
    j3 = [i for i, (p, a) in enumerate(FAC) if p == 3][0]; R = [to_res(b) for b in B]; order = list(range(m)); rng.shuffle(order); pos = 0
    for c, size in enumerate(HOLD):
        for i in order[pos:pos + size]: R[i][j3] = R[i][j3] - R[i][j3] % 3 + c
        pos += size
    B = [from_res(r) for r in R]; assert first_split(B) == HOLD, first_split(B)
RES = [to_res(b) for b in B]

def digits_move(RES):
    R = [list(r) for r in RES]
    kind = rng.random(); i = rng.randrange(m); j = rng.randrange(len(QS)); p, a = FAC[j]; q = QS[j]
    if kind < 0.15:
        i2 = rng.randrange(m); R[i][j], R[i2][j] = R[i2][j], R[i][j]; return R
    if a > 1:
        lev = rng.randrange(a); old = (R[i][j] // p ** lev) % p; new = (old + rng.randrange(1, p)) % p
        nv = R[i][j] + (new - old) * p ** lev
    else:
        nv = (R[i][j] + rng.randrange(1, q)) % q
    twins = [t for t in range(m) if t != i and R[t] == R[i]]
    R[i][j] = nv
    if twins and kind < 0.6: R[twins[0]][j] = nv
    return R

cur = count(B); sp = first_split(B)
print("modulus", N, "=", FAC, " divisors", len(DIV) + 1, " prime P =", P, " seed", SEED, " start", START, " hold", HOLD, " temperatures", T0, T1, flush=True)
print("start multiset", sorted(B), "first split", sp, "count (upper bound mod P)", cur, flush=True)
best = cur; bestB = sorted(B); bestsp = sp
evals = 0; nacc = 0; by_split = {sp: [1, cur, sorted(B)]}
while time.time() - t_begin < SECONDS:
    frac = (time.time() - t_begin) / SECONDS
    cyc = (frac * 6) % 1.0; temp = T0 * (T1 / T0) ** cyc          # saw-tooth cooling: six cycles from T0 down to T1
    R2 = digits_move(RES); B2 = [from_res(r) for r in R2]
    if sorted(B2) == sorted(B): continue
    sp2 = first_split(B2)
    if HOLD and sp2 != HOLD: continue
    c2 = count(B2); evals += 1
    s = by_split.setdefault(sp2, [0, 0, None]); s[0] += 1
    if c2 > s[1]: s[1] = c2; s[2] = sorted(B2)
    if c2 > best:
        best = c2; bestB = sorted(B2); bestsp = sp2
        print("BEST %d at %.0f s (count %d): first split %s, %d different values: %s" % (c2, time.time() - t_begin, evals, sp2, len(set(B2)), bestB), flush=True)
    if c2 >= cur or rng.random() < math.exp((c2 - cur) / temp):
        RES, B, cur = R2, B2, c2; nacc += 1
print("seconds %.0f  counts made %d  moves accepted %d" % (time.time() - t_begin, evals, nacc))
print("END best (upper bound mod P) %d  first split %s  multiset %s" % (best, bestsp, bestB))
print("first splits visited (split: counts made, largest count, a multiset with it):")
for sp_, (a_, b_, B_) in sorted(by_split.items(), key=lambda kv: -kv[1][1])[:12]:
    print("  ", sp_, a_, b_, B_)
