# Referee's second search among multisets of eleven pairs on Z_93555 with first split (18,2,2), with the list of the
# classes modulo 5 held fixed (in pairs), starting from the record's residues modulo 243, 7, 11.  Exact counts.
# usage: pairsrch2.py MODE SECONDS SEED
#   MODE = beta        : (6,4,4,4,4), both pairs P, P' in the class of six (moves keep them there)
#          L:abcde     : a, b, c, d, e pairs in the five classes modulo 5 (swaps among all eleven pairs)
import sys, time, random
import numpy as np
import cnt22 as L

mode = sys.argv[1]
secs = float(sys.argv[2])
rng = random.Random(int(sys.argv[3]))
K = int(sys.argv[5]) if len(sys.argv) > 5 else 5
Q3 = int(sys.argv[4]) if len(sys.argv) > 4 else 11
QS = [5, 7, Q3]
n = 3 ** K * 5 * 7 * Q3
divs = L.divisors(n)
REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]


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


mods = [3 ** K] + QS
coef = []
for mm in mods:
    o = n // mm
    coef.append(o * pow(o, -1, mm) % n)


def elems(state):
    out = []
    for dig, rs in state:
        x = sum(dg * 3 ** k for k, dg in enumerate(dig)) * coef[0]
        for c, r in zip(coef[1:], rs):
            x += c * r
        out.append(x % n)
    return out


# the record, the nine pairs of the class of eighteen first, then P, P'
order = [e for e in REC if e % 3 == 2] + [e for e in REC if e % 3 != 2]
state0 = []
for e in order:
    x = e % 3 ** K
    state0.append(([(x // 3 ** k) % 3 for k in range(K)], [e % 5, e % 7, e % 11 if Q3 == 11 else order.index(e) % Q3]))
print("modulus", n, "start (the record with its residues modulo 3^K, 5, 7 kept):", total(elems(state0)), flush=True)


def start_state():
    st = [(list(d), list(r)) for d, r in state0]
    if mode == 'alpha':
        return st
    if mode == 'beta':
        lst = [0, 1, 1, 2, 2, 3, 3, 4, 4]
        rng.shuffle(lst)
        r5 = lst + [0, 0]
    else:
        sizes = [int(c) for c in mode[2:]]
        assert sum(sizes) == 11
        r5 = [c for c, s in enumerate(sizes) for _ in range(s)]
        rng.shuffle(r5)
    for t in range(11):
        st[t][1][0] = r5[t]
    return st


def mutate(state):
    st = [(list(d), list(r)) for d, r in state]
    kind = rng.random()
    t = rng.randrange(11)
    if kind < 0.3:
        k = rng.randrange(1, K)
        st[t][0][k] = rng.randrange(3)
    elif kind < 0.4:
        a, b = rng.sample(range(9), 2)
        st[a], st[b] = (st[a][0], st[b][1]), (st[b][0], st[a][1])
    elif kind < 0.7:
        lim = 9 if mode in ('beta', 'alpha') else 11
        a, b = rng.sample(range(lim), 2)
        st[a][1][0], st[b][1][0] = st[b][1][0], st[a][1][0]
    else:
        qi = rng.randrange(1, len(QS))
        q = QS[qi]
        if rng.random() < 0.5:
            st[t][1][qi] = rng.randrange(q)
        else:
            u = rng.randrange(11)
            st[t][1][qi] = st[u][1][qi]
    return st


def case_of(state):
    r5 = [s[1][0] for s in state]
    sizes = sorted((2 * r5.count(c) for c in range(5)), reverse=True)
    if sizes != [6, 4, 4, 4, 4]:
        return ''.join(str(s) for s in sizes)
    a, b = r5[9], r5[10]
    sa, sb = 2 * r5.count(a), 2 * r5.count(b)
    if a == b:
        return 'alpha' if sa == 4 else 'beta'
    if sa == 6 or sb == 6:
        return 'beta1'
    return 'gamma'


t0 = time.time()
best = {}
nev = 0
starts = 0
while time.time() - t0 < secs:
    starts += 1
    state = start_state()
    cur = total(elems(state))
    nev += 1
    T = 120.0
    it = 0
    while time.time() - t0 < secs and it < 700:
        it += 1
        new = mutate(state)
        E = elems(new)
        c = total(E)
        nev += 1
        cs = case_of(new)
        if c > best.get(cs, (0, None))[0]:
            best[cs] = (c, E)
            print('best', cs, c, 'out0', c - 705432, E, 'start', starts, 'eval', nev, 'sec', round(time.time() - t0), flush=True)
        if c > 836930:
            print('RECORD BEATEN', c, E, flush=True)
        if c >= cur - rng.expovariate(1.0 / T):
            state, cur = new, c
        T = max(T * 0.994, 2.0)
print('done: mode', mode, 'starts', starts, 'evaluations', nev, 'seconds', round(time.time() - t0))
for cs in sorted(best):
    print('   largest count met in case', cs, ':', best[cs][0], 'out0', best[cs][0] - 705432, best[cs][1])
