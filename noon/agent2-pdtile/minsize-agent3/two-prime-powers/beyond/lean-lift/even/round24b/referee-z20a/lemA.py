# Referee z20a: a search against Lemma A.  U under (H): U lies in one class modulo 5^(i-1), meets at most four classes modulo 5^i,
# two of them (D, D') with at most six elements of U, the others with at most four; |U| even, 8 to 18.
# For every signing eta of N'(U) (outside F_0, bad at some divisor > 1 of the modulus, which is prime to 3) the program ASSERTS:
#   kind E (bad at some e > 1 prime to 15), or every clause of (ii); never both; a signing of the kind E has its sum in SigmaE(|U|);
#   and "more exactly": bad at some e* > 1 with all top levels live for U and 5 | e*  ==>  (ii).
# usage: lemA.py SEED SECONDS
import sys, time, random
import numpy as np
import zdef
from gen import crt, live

seed = int(sys.argv[1]); secs = float(sys.argv[2]); rnd = random.Random(seed); rng = np.random.default_rng(seed)
MODS = [(2, ()), (3, ()), (4, ()), (2, (7,)), (3, (7,)), (2, (11,)), (2, (13,)), (2, (7, 11)), (2, (49,)), (2, (7, 13)), (3, (11,)), (4, (7,))]
SIG = {14: {14, -14}, 16: {14, -14, 4, -4}, 18: {14, -14, 4, -4, 18, -18, 6, -6}}


def build():
    a, qs = rnd.choice(MODS)
    i = rnd.choice([1, 1, 1, 2]) if a >= 3 else 1
    while True:
        sz = [rnd.choice([5, 5, 5, 6, 6, 4, 3, 2]), rnd.choice([5, 5, 5, 6, 6, 4, 2, 0]), rnd.choice([0, 2, 2, 4, 4, 3, 1]), rnd.choice([0, 0, 2, 4, 4, 1])]
        if sum(sz) % 2 == 0 and 8 <= sum(sz) <= 18:
            break
    base = rnd.randrange(5 ** (i - 1))
    cls = rnd.sample(range(5), 4)
    r5 = []; lab = []
    for c, s in zip(cls, sz):
        low = base + 5 ** (i - 1) * c           # the class modulo 5^i
        pat = rnd.choice(['five', 'five', 'five', 'same', 'pairs', 'random', 'fivedeep']) if s >= 5 else rnd.choice(['same', 'pairs', 'random', 'same', 'pairs'])
        top = 5 ** (a - i)
        if pat == 'same':
            hs = [rnd.randrange(top)] * s
        elif pat == 'pairs':
            hs = []
            while len(hs) < s:
                h = rnd.randrange(top); hs += [h, h]
            hs = hs[:s]
        elif pat == 'random':
            hs = [rnd.randrange(top) for _ in range(s)]
        else:
            k = rnd.randrange(i + 1, a + 1) if pat == 'five' else a      # the level of the five subclasses
            pre = rnd.randrange(5 ** (k - 1 - i))                         # the class modulo 5^(k-1), above 5^i
            hs = []
            for t in range(5):
                hs.append(pre + 5 ** (k - 1 - i) * t + 5 ** (k - i) * rnd.randrange(5 ** (a - k)))
            if s == 6:
                kind = rnd.choice(['dup', 'other', 'random', 'dupclass'])
                if kind == 'dup':
                    hs.append(rnd.choice(hs))
                elif kind == 'dupclass':
                    hs.append(pre + 5 ** (k - 1 - i) * rnd.randrange(5) + 5 ** (k - i) * rnd.randrange(5 ** (a - k)))
                elif kind == 'other':
                    hs.append((pre + 1 + rnd.randrange(max(1, 5 ** (k - 1 - i) - 1))) % 5 ** (k - 1 - i) + 5 ** (k - 1 - i) * rnd.randrange(5 ** (a - k + 1)))
                else:
                    hs.append(rnd.randrange(top))
        for h in hs:
            r5.append(low + 5 ** i * h); lab.append(cls.index(c))
    m = len(r5)
    res = [[x] for x in r5]; ms = [5 ** a]
    for q in qs:
        pat = rnd.choice(['zero', 'pairs', 'tenequal', 'random', 'spread', 'pairs', 'big'])
        if pat == 'zero':
            v = [0] * m
        elif pat == 'random':
            v = [rnd.randrange(q) for _ in range(m)]
        elif pat == 'spread':
            v = [t % q for t in range(m)]; rnd.shuffle(v)
        elif pat == 'tenequal':
            v = [0 if lab[t] < 2 else rnd.randrange(q) for t in range(m)]
        elif pat == 'big':      # one large class and the rest spread
            big = rnd.choice([4, 6, 8, 10]); v = [0] * min(big, m) + [1 + (t % (q - 1)) for t in range(max(0, m - big))]; rnd.shuffle(v)
        else:
            v = []
            while len(v) < m:
                h = rnd.randrange(q); v += [h, h]
            v = v[:m]; rnd.shuffle(v)
        for t in range(m):
            res[t].append(v[t])
        ms.append(q)
    U = [crt(r, ms) for r in res]
    n = 1
    for x in ms:
        n *= x
    return U, lab, n, a, i


def check_ii(U, lab, sg, a, i):
    m = len(U)
    D = [t for t in range(m) if lab[t] == 0]; D2 = [t for t in range(m) if lab[t] == 1]
    if len(D) != 5 or len(D2) != 5:
        return False
    v = sg[D[0]]
    if any(sg[t] != v for t in D + D2):
        return False
    if int(sum(sg)) != 10 * v:
        return False
    for k in range(i + 1, a + 1):
        ok = True
        for X in (D, D2):
            if len(set(U[t] % 5 ** (k - 1) for t in X)) != 1 or len(set(U[t] % 5 ** k for t in X)) != 5:
                ok = False
        if not ok:
            continue
        Vs = {}
        for t in range(m):
            if lab[t] >= 2:
                Vs.setdefault(U[t] % 5 ** k, []).append(t)
        if all(len(V) in (2, 4) and sum(int(sg[t]) for t in V) == 0 for V in Vs.values()):
            return True
    return False


t0 = time.time()
st = dict(multisets=0, withN=0, N=0, E=0, two=0, both=0, fail=0, starlive5=0)
bysize = {}
while time.time() - t0 < secs:
    U, lab, n, a, i = build()
    m = len(U)
    ds = [d for d in zdef.divisors(n) if d > 1]
    bs = zdef.bad_sets(U, n, rng, ds=[1] + ds)
    F0 = set(bs[1].tolist())
    st['multisets'] += 1
    Np = set()
    for d in ds:
        Np |= set(bs[d].tolist())
    Np -= F0
    if not Np:
        continue
    st['withN'] += 1
    isbad = {d: set(bs[d].tolist()) for d in ds}
    liveE = []   # divisors e* > 1 with all top levels live for U and 5 | e*
    for d in ds:
        if d % 5 == 0 and all(live(U, p, l) for p, l in zdef.factor(d)):
            liveE.append(d)
    for c in Np:
        sg = zdef.signs_of([c], m)[0]
        st['N'] += 1
        kE = any((c in isbad[d]) for d in ds if d % 5)
        k2 = check_ii(U, lab, sg, a, i)
        s = int(sg.sum())
        if kE:
            st['E'] += 1
            if not (m >= 14 and s in SIG[m]):
                st['fail'] += 1; print("FAILURE (kind E with a sum outside SigmaE): n=%d U=%s lab=%s signs=%s" % (n, U, lab, sg.tolist()), flush=True)
        if k2:
            st['two'] += 1
        if kE and k2:
            st['both'] += 1
        if not kE and not k2:
            st['fail'] += 1; print("FAILURE (neither): n=%d i=%d U=%s lab=%s signs=%s" % (n, i, U, lab, sg.tolist()), flush=True)
        if any(c in isbad[d] for d in liveE):
            st['starlive5'] += 1
            if not k2:
                st['fail'] += 1; print("FAILURE (more exactly): n=%d i=%d U=%s lab=%s signs=%s" % (n, i, U, lab, sg.tolist()), flush=True)
        key = (m, 'E' if kE else 'ii')
        bysize[key] = bysize.get(key, 0) + 1
print("seed %d, %d s: %s; signings of N'(U) by (|U|, kind): %s" % (seed, time.time() - t0, st, sorted(bysize.items())), flush=True)
