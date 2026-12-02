# Referee: climbs on the number of pairs inside the three top cases of Lemma P1210, from built starts.
# Every pair met is put through check_pair (all assertions of pairs_ref.py: its own case, the steps, Remark 9,
# the referee's clause).  A move changes one element of C or of K and is kept if the pair stays in the target case
# and the count does not fall.
import sys, time
import numpy as np
from reflib import Cls, split_of
import pairs_ref
from pairs_ref import check_pair, show, stats, steps_checked

target = sys.argv[1]; seed = int(sys.argv[2]); budget = float(sys.argv[3])
rng = np.random.default_rng(seed)
INF = 10 ** 9


def in_target(C, K):
    jc = INF if C.j is None else C.j
    jk = INF if K.j is None else K.j
    if target == "kfirst":
        return K.split == (6, 2, 2) and jk < jc
    if target == "cfirst":
        return C.split == (8, 2, 2) and jc < jk
    if target == "equal":
        return C.split == (10, 2) and K.split == (6, 2, 2) and jc == jk
    if target == "equal822":
        return C.split == (8, 2, 2) and K.split == (6, 2, 2) and jc == jk
    if target.startswith("kany:"):
        want = tuple(int(z) for z in target[5:].split("-"))
        return K.split == want and jk < jc
    raise SystemExit("target?")


def starts(n, K3):
    u = lambda t: 3 ** (t - 1)
    T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
    N1 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]
    out = []
    if target == "kfirst":
        for t in range(1, K3 - 1):
            for tc in range(t + 1, K3):
                for six in ([0] * 6, [0, 0, u(K3), u(K3), 2 * u(K3), 2 * u(K3)], [0, 0, u(t + 1), u(t + 1), 2 * u(t + 1), 2 * u(t + 1)]):
                    Kk = six + [u(t), u(t), 2 * u(t), 2 * u(t)]
                    for C in ([0] * 8 + [u(tc), u(tc), 2 * u(tc), 2 * u(tc)],
                              [0, 0, 0, 0, u(K3), u(K3), 2 * u(K3), 2 * u(K3), u(tc), u(tc), 2 * u(tc), 2 * u(tc)],
                              [(3 ** (tc - 1) * z) % n for z in T12], [0] * 12):
                        out.append((C, Kk))
            out.append(([(3 ** t * z) % n for z in T12], [(3 ** (t - 1) * z) % n for z in N1]))
    elif target.startswith("kany:"):
        want = tuple(int(z) for z in target[5:].split("-"))
        for t in range(1, K3 - 1):
            Ks = []
            for v in range(t + 1, K3 + 1):
                w = u(v)
                if want == (4, 4, 2):
                    Ks += [[0] * 4 + [u(t)] * 4 + [2 * u(t)] * 2, [0, 0, w, w] + [u(t)] * 4 + [2 * u(t)] * 2,
                           [0, 0, w, w, u(t), u(t), u(t) + w, u(t) + w, 2 * u(t), 2 * u(t)]]
                elif want == (4, 3, 3):
                    Ks += [[0] * 4 + [u(t), u(t) + w, u(t) + 2 * w, 2 * u(t), 2 * u(t) + w, 2 * u(t) + 2 * w],
                           [0, 0, w, w] + [u(t), u(t) + w, u(t) + 2 * w, 2 * u(t), 2 * u(t) + w, 2 * u(t) + 2 * w]]
                elif want == (7, 3):
                    Ks += [[0] * 7 + [u(t), u(t) + w, u(t) + 2 * w], [0, 0, 0, 0, 0, w, 2 * w] + [u(t), u(t) + w, u(t) + 2 * w],
                           [0, w, 2 * w, 0, w, 2 * w, 0] + [u(t), u(t) + w, u(t) + 2 * w]]
                elif want == (8, 2):
                    Ks += [[0] * 8 + [u(t)] * 2, [0, 0, 0, 0, w, w, 2 * w, 2 * w] + [u(t)] * 2]
                elif want == (5, 5):
                    Ks += [[0, 0, 0, w, 2 * w, u(t), u(t), u(t), u(t) + w, u(t) + 2 * w], [0, 0, w, w, 2 * w] + [u(t), u(t), u(t) + w, u(t) + w, u(t) + 2 * w]]
            if want == (4, 4, 2) and n == 405:
                Ks.append([171, 171, 171, 171, 285, 285, 291, 291, 366, 366])
            for Kk in Ks:
                for tc in range(t + 1, K3):
                    for C in ([0] * 8 + [u(tc), u(tc), 2 * u(tc), 2 * u(tc)],
                              [0, 0, 0, 0, u(K3), u(K3), 2 * u(K3), 2 * u(K3), u(tc), u(tc), 2 * u(tc), 2 * u(tc)],
                              [(3 ** (tc - 1) * z) % n for z in T12], [0] * 12, [0] * 4 + [u(tc)] * 4 + [2 * u(tc)] * 4):
                        out.append((C, Kk))
    elif target == "cfirst":
        for t in range(1, K3 - 1):
            for tk in range(t + 1, K3):
                for eight in ([0] * 8, [0, 0, 0, 0, u(K3), u(K3), 2 * u(K3), 2 * u(K3)], [0, 0, 0, 0, u(t + 1), u(t + 1), 2 * u(t + 1), 2 * u(t + 1)]):
                    C = eight + [u(t), u(t), 2 * u(t), 2 * u(t)]
                    for Kk in ([0] * 6 + [u(tk), u(tk), 2 * u(tk), 2 * u(tk)],
                               [0, 0, u(K3), u(K3), 2 * u(K3), 2 * u(K3), u(tk), u(tk), 2 * u(tk), 2 * u(tk)],
                               [(3 ** (tk - 1) * z) % n for z in N1], [0] * 10):
                        out.append((C, Kk))
            out.append(([(3 ** (t - 1) * z) % n for z in T12], [(3 ** t * z) % n for z in N1]))
    else:
        for t in range(1, K3):
            for six in ([0] * 6, [0, 0, u(K3), u(K3), 2 * u(K3), 2 * u(K3)]):
                Kk = six + [u(t), u(t), 2 * u(t), 2 * u(t)]
                if target == "equal":
                    Cl = [[0] * 10 + [u(t), u(t)], [(3 ** t * z) % n for z in N1] + [u(t), u(t)]]
                else:
                    Cl = [[0] * 8 + [u(t), u(t), 2 * u(t), 2 * u(t)], [0, 0, 0, 0, u(K3), u(K3), 2 * u(K3), 2 * u(K3), u(t), u(t), 2 * u(t), 2 * u(t)],
                          [(3 ** (t - 1) * z) % n for z in T12]]
                for C in Cl:
                    out.append((C, Kk))
    return out


def mutate(A, n, K3, m):
    A2 = list(A)
    i = int(rng.integers(0, len(A2)))
    kind = int(rng.integers(0, 4))
    if kind == 0:
        A2[i] = A2[int(rng.integers(0, len(A2)))]
    elif kind == 1:
        A2[i] = (A2[i] + int(rng.integers(1, 3)) * 3 ** int(rng.integers(0, K3))) % n
    elif kind == 2 and m > 1:
        A2[i] = (A2[i] + 3 ** K3 * int(rng.integers(1, m))) % n
    else:
        # move a pair of equal elements together
        js = [k for k in range(len(A2)) if A2[k] == A2[i]]
        d = int(rng.integers(1, 3)) * 3 ** int(rng.integers(0, K3)) if rng.random() < 0.6 or m == 1 else 3 ** K3 * int(rng.integers(1, m))
        for k in js[:2]:
            A2[k] = (A2[k] + d) % n
    return A2


t0 = time.time()
best_all = None
evals = 0
mods = [(4, 5), (5, 5), (4, 35)] if len(sys.argv) < 5 else [tuple(int(z) for z in sys.argv[4].split(","))]
cache = {}


def cls(A, n):
    key = (n, tuple(sorted(a % n for a in A)))
    if key not in cache:
        if len(cache) > 20000:
            cache.clear()
        cache[key] = Cls(A, n)
    return cache[key]


per_mod = budget / len(mods)
for (K3, m) in mods:
    n = 3 ** K3 * m
    tm = time.time()
    st = []
    for (C, Kk) in starts(n, K3):
        c, k = cls(C, n), cls(Kk, n)
        if in_target(c, k):
            rec = check_pair(c, k, "[built start]"); evals += 1
            st.append((rec[0], C, Kk))
    st.sort(key=lambda z: -z[0])
    st = st[:6]
    print(f"   Z_{n}: {len(st)} starts kept; the built starts' counts: {[z[0] for z in st]}")
    while time.time() - tm < per_mod and st:
        cur, C, Kk = st[int(rng.integers(0, len(st)))]
        for step in range(60):
            if time.time() - tm > per_mod:
                break
            if rng.random() < 0.5:
                C2, K2 = mutate(C, n, K3, m), Kk
            else:
                C2, K2 = C, mutate(Kk, n, K3, m)
            c, k = cls(C2, n), cls(K2, n)
            if not in_target(c, k):
                continue
            rec = check_pair(c, k, "[climb]"); evals += 1
            if rec[0] >= cur:
                cur, C, Kk = rec[0], C2, K2
                if best_all is None or rec[0] > best_all[0]:
                    best_all = rec
        st.append((cur, C, Kk))
        st.sort(key=lambda z: -z[0])
        st = st[:8]

print(f"climb_ref.py {target}: seed {seed}: {evals} pairs counted in {time.time() - t0:.0f} seconds; no assertion failed")
print("   pairs whose STEPS were asserted, by case:", steps_checked)
for key, s in sorted(stats.items()):
    print(f"   case ({key}): {s['n']} pairs; the largest count: {show(s['best'])}")
    print(f"      nearest to the number of its own case: {show(s['near'])}")
