# Referee's test of Statement 1 (Fact O13): thirteen elements, divisors whose primes are at least 7. Own code.
# Also (O+) for 9 and 11 elements, Fact E (even r <= 12) and Fact E14 (fourteen) at divisors prime to 15, as the proofs use them.
# usage: o13chk.py SEED SECONDS
import sys, time, random
from collections import Counter
from rcount import bad_sets, divisors, factor, sums_all
from chk20 import resq, crt, comp

ALLOWED = {7: {7}, 9: {7}, 11: {7, 11}, 13: {7, 11, 13}, 8: {0}, 10: {0}, 12: {0}, 14: {0, 14}, 6: {0}, 5: set(), 4: {0}}
STAT = Counter(); FAIL = []

def check(B, n):
    m = len(B)
    bs = bad_sets(B, n); sig = sums_all(m)
    for d in divisors(n):
        for idx in bs[d]:
            s = abs(int(sig[idx]))
            if d == 1 and s == 0: continue
            STAT[(m, s, "prime power" if len(factor(d)) == 1 else "primes " + "*".join(str(p) for p, _ in factor(d)))] += 1
            if s not in ALLOWED[m]: FAIL.append((m, s, d, n, B, int(idx)))
            if m == 14 and s == 14 and idx != 0: FAIL.append(("fourteen: sum 14 without equal signs?", n, B))
    STAT[("multisets", m)] += 1

def planned13(rnd):
    n = rnd.choice([1001, 77, 7007, 539])
    k7 = 2 if n % 49 == 0 else 1
    idx = list(range(13)); rnd.shuffle(idx)
    r11 = [0] * 13; r7 = [0] * 13
    o7 = rnd.randrange(7**k7)
    kind = rnd.choice(["11+2", "3,1^10", "2,2,1^9", "2,1^10+1", "1^13?"])
    if kind == "11+2":
        for j, i in enumerate(idx[:11]): r11[i] = j; r7[i] = o7
        c = rnd.randrange(11); u = rnd.randrange(7**k7)
        for i in idx[11:]: r11[i] = c; r7[i] = u
        if rnd.random() < 0.2: r11[idx[12]] = (c + 1) % 11
    elif kind == "3,1^10":
        for j, i in enumerate(idx[:10]): r11[i] = 1 + j; r7[i] = o7
        T = idx[10:]
        u = rnd.randrange(7**k7)
        r7[T[0]] = u; r7[T[1]] = o7; r7[T[2]] = u if rnd.random() < 0.8 else rnd.randrange(7**k7)
    elif kind == "2,2,1^9":
        for j, i in enumerate(idx[:9]): r11[i] = 2 + j; r7[i] = o7
        r11[idx[9]] = r11[idx[10]] = 0; r11[idx[11]] = r11[idx[12]] = 1
        for i in idx[9:]: r7[i] = rnd.choice([o7, rnd.randrange(7**k7)])
    elif kind == "2,1^10+1":
        for j, i in enumerate(idx[:10]): r11[i] = 1 + j; r7[i] = o7
        for i in idx[10:]: r7[i] = rnd.choice([o7, rnd.randrange(7**k7)])
    else:
        r11 = [rnd.randrange(11) for _ in range(13)]
        r7 = resq(rnd, 7, [idx[:7], idx[7:]], 13)
    mods = [7**k7] + ([11] if n % 11 == 0 else []) + ([13] if n % 13 == 0 else [])
    res = [r7] + ([r11] if n % 11 == 0 else []) + ([resq(rnd, 13, [idx[:7], idx[7:]], 13)] if n % 13 == 0 else [])
    if n % 13 == 0 and rnd.random() < 0.3:
        res[-1] = list(range(13))
    return n, [crt([res[t][i] for t in range(len(mods))], mods) for i in range(13)]

def structured(rnd, m):
    n = rnd.choice([1001, 77, 91, 143, 7007, 539, 637, 49, 343, 121 * 7, 169 * 7])
    mods = [p**k for p, k in factor(n)]
    idx = list(range(m)); rnd.shuffle(idx)
    c = comp(rnd, m, rnd.randint(2, 4), 1); blocks = []; u = 0
    for s in c: blocks.append(idx[u:u + s]); u += s
    res = []
    for q in mods:
        p = factor(q)[0][0]; r = resq(rnd, p, blocks, m); mult = p
        while mult < q:
            r2 = resq(rnd, p, blocks, m) if rnd.random() < 0.7 else [0] * m
            r = [x + mult * y for x, y in zip(r, r2)]; mult *= p
        res.append(r)
    return n, [crt([res[t][i] for t in range(len(mods))], mods) for i in range(m)]

if __name__ == "__main__":
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
    while time.time() - t0 < secs:
        u = rnd.random()
        if u < 0.35: n, B = planned13(rnd)
        elif u < 0.7: n, B = structured(rnd, 13)
        else: n, B = structured(rnd, rnd.choice([7, 9, 11, 8, 10, 12, 14, 14]))
        check(B, n)
    print("seed", seed, ":", "NO FAILURE" if not FAIL else "FAILURES")
    for f in FAIL[:20]: print("  FAIL:", f)
    for k in sorted(STAT, key=str): print("  ", k, STAT[k])
