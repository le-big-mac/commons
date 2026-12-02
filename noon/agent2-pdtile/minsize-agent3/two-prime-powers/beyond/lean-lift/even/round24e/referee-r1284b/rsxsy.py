# rsxsy.py seed seconds -- can S_X and S_Y be large together?  A walk over multisets of the row on Z_(3m) (first digit of 3:
# X = 0, Y = 1, Z = 2; m = 175 or 35 or 385), which counts S_X, S_Y, S_ZD exactly from the definition by slices: a signing is bad at
# 3e (e | m) exactly if the three slices at a root of order e are equal (the integer vectors of the three class sums).
# The best multisets are then counted whole by rcount.pieces (all 16777216 signings) and must give the same numbers.
import sys, time, random
import numpy as np
import rcount

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
pc = rcount.popc(np.arange(4096))
SXs = 12 - 2 * pc
SYs = 8 - 2 * pc[:256]
SZs = 4 - 2 * pc[:16]


def sprime(m, rm):
    """rm: residues modulo m of the 24 elements (X twelve, Y eight, Z four); the sets S_X, S_Y, S_ZD as sets of triples"""
    es = [e for e in rcount.divisors(m) if e > 1]
    S = [set(), set(), set()]
    for e in es:
        U = rcount.rootmatrix(rm, e)
        HX = rcount.halfsums(U[:12]); HY = rcount.halfsums(U[12:20]); HZ = rcount.halfsums(U[20:])
        dz = {}
        for k in range(16):
            dz.setdefault(HZ[k].tobytes(), {}).setdefault(int(SZs[k]), []).append(k)
        dy = {}
        for j in range(256):
            key = HY[j].tobytes()
            if key in dz:
                dy.setdefault(key, {}).setdefault(int(SYs[j]), []).append(j)
        if not dy:
            continue
        dx = {}
        for i in range(4096):
            key = HX[i].tobytes()
            if key in dy:
                dx.setdefault(key, {}).setdefault(int(SXs[i]), []).append(i)
        for key, bx in dx.items():
            for sx, xs in bx.items():
                for sy, ys in dy[key].items():
                    for sz, zs in dz[key].items():
                        if sx == sy == sz or sx + sy + sz == 0:
                            continue
                        which = 0 if sy == sz else (1 if sx == sz else 2)
                        tgt = S[which]
                        for i in xs:
                            for j in ys:
                                for k in zs:
                                    tgt.add(i + (j << 12) + (k << 20))
    return len(S[0]), len(S[1]), len(S[2])


def score(v):
    return (min(v[0], v[1]), v[0] + v[1] + v[2])


def start(m):
    kind = rng.randrange(3)
    ps = [p for p in (5, 7, 11) if m % p == 0]
    r = []
    perm = list(range(5)); rng.shuffle(perm)
    for i in range(24):
        cls = 0 if i < 12 else (1 if i < 20 else 2)
        if kind == 0:      # the structure with S_X = 7168 at 5
            r5 = perm[0] if cls else perm[1 + [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 3][i]]
        elif kind == 1:    # the structure with S_Y = 6336 at 5
            r5 = perm[0] if cls != 1 else perm[1 + (i - 12) // 2]
        else:
            r5 = rng.randrange(5)
        x = r5
        mod = 5
        if m % 25 == 0:
            x = r5 + 5 * rng.choice([0, 0, 0, 1, 2, 3, 4]); mod = 25
        for q in (7, 11):
            if m % q == 0:
                rq = rng.choice([0, 0, 0] + list(range(q)))
                x = next(y for y in range(x, mod * q, mod) if y % q == rq); mod *= q
        r.append(x)
    return r


best_all = []
nev = 0
while time.time() - t0 < secs:
    m = rng.choice([175, 35, 35, 385])
    cur = start(m); vcur = sprime(m, cur); nev += 1
    stale = 0
    best = (score(vcur), vcur, list(cur))
    while stale < 150 and time.time() - t0 < secs:
        cand = list(cur)
        i = rng.randrange(24)
        mv = rng.random()
        if mv < 0.4:
            cand[i] = rng.randrange(m)
        elif mv < 0.8:
            j = rng.randrange(24); q = rng.choice([p for p in (5, 7, 11, 25) if m % p == 0])
            # element i takes the residue of element j modulo q, and keeps the rest
            rest = m // q if (q != 5 or m % 25) else None
            if rest is None:
                continue
            cand[i] = next(y for y in range(cand[i] % rest, m, rest) if y % q == cand[j] % q) if rest > 1 else cand[j] % q
        else:
            j = rng.randrange(24)
            cand[i], cand[j] = cand[j], cand[i]
        v = sprime(m, cand); nev += 1
        if score(v) >= score(vcur):
            if score(v) > score(vcur):
                stale = 0
            else:
                stale += 1
            cur, vcur = cand, v
            if score(v) > best[0]:
                best = (score(v), v, list(cand))
        else:
            stale += 1
    best_all.append((best[0], best[1], m, best[2]))
best_all.sort(reverse=True)
print("walks: %d, exact counts of S' by slices: %d; the ends with the largest min(|S_X|, |S_Y|):" % (len(best_all), nev))
seen = 0
for sc, v, m, rm in best_all[:4]:
    n = 3 * m
    B = [next(x for x in range(rm[i], n, m) if x % 3 == (0 if i < 12 else (1 if i < 20 else 2))) for i in range(24)]
    R = rcount.pieces(n, B, want_pi=False)
    same = (R['S_X'], R['S_Y'], R['S_ZD']) == tuple(v)
    print("   Z_%d: by slices S_X, S_Y, S_ZD = %s; whole count: %s; the two counts %s" % (n, v, rcount.line(R), "AGREE" if same else "DIFFER"))
    print("      multiset: %s" % sorted(B))
print("largest min(|S_X|, |S_Y|) over all walks: %d; %d s" % (best_all[0][0][0], time.time() - t0))
