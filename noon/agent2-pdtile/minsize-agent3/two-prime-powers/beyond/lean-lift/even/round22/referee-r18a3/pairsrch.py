# Referee's search among multisets of eleven pairs with first split (18,2,2):  exact counts over all divisors.
# A multiset of eleven pairs: the pair sums v in {-2,0,2}^11, weight 2^(number of zeros).
# usage: pairsrch.py MODE SECONDS SEED K QS...   MODE = alpha (one full group (6,4,4,4,4) at 5, P u P' a class of four) or free
import sys, time, random
import numpy as np
import cnt22 as L

mode = sys.argv[1]
secs = float(sys.argv[2])
seed = int(sys.argv[3])
K = int(sys.argv[4])
QS = [int(x) for x in sys.argv[5:]]
n = 3 ** K
for q in QS:
    n *= q
divs = L.divisors(n)
rng = random.Random(seed)


def tern(k):
    idx = np.arange(3 ** k)
    return ((idx[:, None] // 3 ** np.arange(k)[None, :]) % 3 - 1).astype(np.int64)


VL, VR = tern(5), tern(6)
WT = (2 ** (VL == 0).sum(axis=1))[:, None] * (2 ** (VR == 0).sum(axis=1))[None, :]


def total(Bp):
    bad = np.zeros((243, 729), dtype=bool)
    for d in divs:
        M = L.Mmat(Bp, d)
        KL = VL @ M[:, :5].T
        KR = -(VR @ M[:, 5:].T)
        allk = np.ascontiguousarray(np.concatenate([KL, KR], axis=0).astype(np.int16))
        v = allk.view(np.dtype((np.void, 2 * allk.shape[1]))).ravel()
        _, inv = np.unique(v, return_inverse=True)
        inv = inv.ravel()
        bad |= inv[:243, None] == inv[None, 243:]
    return int((WT * bad).sum())


# CRT coefficients
mods = [3 ** K] + QS
coef = []
for mm in mods:
    o = n // mm
    coef.append(o * pow(o, -1, mm) % n)


def elem(st):
    dig, rs = st
    x = sum(dg * 3 ** k for k, dg in enumerate(dig)) * coef[0]
    for c, r in zip(coef[1:], rs):
        x += c * r
    return x % n


def elems(state):
    return [elem(s) for s in state]


def from_elems(E):
    # nine pairs of the class of eighteen first
    cl = {}
    for e in E:
        cl.setdefault(e % 3, []).append(e)
    big = max(cl.values(), key=len)
    rest = [e for e in E if e not in big]
    order = big + rest
    sh = (-big[0]) % 3
    st = []
    for t, e in enumerate(order):
        x = e % 3 ** K
        dig = [(x // 3 ** k) % 3 for k in range(K)]
        dig[0] = 0 if t < 9 else (1 if t == 9 else 2)
        st.append((dig, [e % q for q in QS]))
    return st


REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]


def random_state():
    st = []
    r5 = None
    if 5 in QS:
        if mode == 'alpha':
            lst = [1, 1, 1, 2, 2, 3, 3, 4, 4]
            rng.shuffle(lst)
            r5 = lst + [0, 0]
        else:
            r5 = [rng.randrange(5) for _ in range(11)]
    for t in range(11):
        dig = [0 if t < 9 else (1 if t == 9 else 2)] + [rng.randrange(3) for _ in range(K - 1)]
        rs = []
        for q in QS:
            rs.append(r5[t] if q == 5 else rng.randrange(q))
        st.append((dig, rs))
    return st


def mutate(state):
    st = [(list(d), list(r)) for d, r in state]
    kind = rng.random()
    t = rng.randrange(11)
    if kind < 0.45:
        k = rng.randrange(1, K)
        st[t][0][k] = rng.randrange(3)
    elif kind < 0.55:
        # copy the 3-adic digits of another pair up to a level (makes classes)
        u = rng.randrange(9)
        if t < 9:
            k = rng.randrange(1, K)
            st[t][0][1:k + 1] = st[u][0][1:k + 1]
    elif kind < 0.9:
        qi = rng.randrange(len(QS))
        q = QS[qi]
        if q == 5 and mode == 'alpha':
            a, b = rng.sample(range(9), 2)
            st[a][1][qi], st[b][1][qi] = st[b][1][qi], st[a][1][qi]
        else:
            if rng.random() < 0.5:
                st[t][1][qi] = rng.randrange(q)
            else:
                u = rng.randrange(11)
                st[t][1][qi] = st[u][1][qi]
    else:
        a, b = rng.sample(range(9), 2)
        st[a], st[b] = (st[a][0], st[b][1]), (st[b][0], st[a][1])
    return st


t0 = time.time()
best = 0
bestE = None
nev = 0
hits = {}
starts = 0
if n % 93555 == 0 and K == 5 and QS == [5, 7, 11]:
    c = total(REC)
    print('the record by this counter:', c, flush=True)
    assert c == 836930
while time.time() - t0 < secs:
    starts += 1
    if n % 93555 == 0 and K == 5 and QS == [5, 7, 11] and starts % 2 == 1:
        state = from_elems(REC)
        # a few random moves away from the record
        for _ in range(rng.randrange(1, 6)):
            state = mutate(state)
    else:
        state = random_state()
    cur = total(elems(state))
    nev += 1
    T = 400.0
    it = 0
    while time.time() - t0 < secs and it < 1500:
        it += 1
        new = mutate(state)
        E = elems(new)
        c = total(E)
        nev += 1
        if c >= cur - rng.expovariate(1.0 / T) if T > 1e-9 else c >= cur:
            state, cur = new, c
        T *= 0.997
        if c > best:
            best, bestE = c, E
            print('best', best, 'out0', best - 705432, E, 'start', starts, 'eval', nev, 'sec', round(time.time() - t0), flush=True)
        if c >= 836930:
            key = tuple(sorted(E))
            if key not in hits:
                hits[key] = c
                if c > 836930:
                    print('RECORD BEATEN', c, E, flush=True)
print('done: mode', mode, 'n', n, 'starts', starts, 'evaluations', nev, 'best', best, 'out0', best - 705432, 'multisets with >= 836930:', len(hits),
      'above:', sum(1 for v in hits.values() if v > 836930), 'seconds', round(time.time() - t0))
# the structure of the multisets that have 836930: P u P' a class modulo 7?  three different split levels?
for key in list(hits)[:400]:
    E = list(key)
    cl = {}
    for e in E:
        cl.setdefault(e % 3, []).append(e)
    big = max(cl.values(), key=len)
    rest = [e for e in E if e not in big]
    j1 = 2
    while len(set(e % 3 ** j1 for e in big)) == 1:
        j1 += 1
    cc = {}
    for e in big:
        cc.setdefault(e % 3 ** j1, []).append(e)
    lev = []
    for v in cc.values():
        j = j1 + 1
        while j <= K and len(set(e % 3 ** j for e in v)) == 1:
            j += 1
        lev.append(j)
    info = dict(split=sorted(len(v) for v in cc.values()), levels=sorted(lev),
                same5=(rest[0] % 5 == rest[1] % 5) if 5 in QS else None,
                same7=(rest[0] % 7 == rest[1] % 7) if 7 in QS else None,
                sizes5=sorted([sum(1 for e in E if e % 5 == r) for r in range(5)]) if 5 in QS else None,
                sizes7=sorted([sum(1 for e in E if e % 7 == r) for r in range(7)]) if 7 in QS else None,
                sizes11=sorted([sum(1 for e in E if e % 11 == r) for r in range(11)]) if 11 in QS else None)
    print('hit', hits[key], info)
