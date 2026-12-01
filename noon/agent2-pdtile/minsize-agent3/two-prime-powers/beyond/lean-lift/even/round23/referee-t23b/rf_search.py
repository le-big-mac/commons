# Referee's neighbourhood test of Theorem 2 (and of the bound 947100): from multisets with (i) to (x),
# every change of one element modulo one prime power (mode 'all'), or random changes of one or two elements on
# moduli with 9, 25, 49, 121 (mode 'rand').  Each neighbour is counted exactly; the conditions (i) to (x) are READ
# from the multiset by a reader written from Theorem 2's words.
# ASSERTED: count <= 947100; count == 947100 exactly when the reader says (i) to (x); otherwise count <= 947098.
import sys, random, time
from rf_exact import Counter, crt, factorize
from rf_tests import top_sets, level1, general, M

C = Counter(M)


def classes_mod(B, m, idx=None):
    d = {}
    for i in (range(len(B)) if idx is None else idx):
        d.setdefault(B[i] % m, []).append(i)
    return d


def single_structure(B, n, p):
    """the set S_p and T_p if B has the single structure at p, else None."""
    e = 0
    while n % p ** (e + 1) == 0:
        e += 1
    for i in range(1, e + 1):
        cl = classes_mod(B, p ** i)
        if len(cl) == 1:
            continue
        sizes = sorted(len(v) for v in cl.values())
        if len(cl) == p and sizes[:-1] == [1] * (p - 1) and sizes[-1] >= 2:
            S = set(v[0] for v in cl.values() if len(v) == 1)
            T = set(max(cl.values(), key=len))
            return S, T
        return None
    return None


def first_live(B, n, q):
    """first live level of q: returns (level, list of groups as dicts residue -> elements) or None."""
    e = 0
    while n % q ** (e + 1) == 0:
        e += 1
    for a in range(1, e + 1):
        groups = classes_mod(B, q ** (a - 1))
        full = False
        gs = []
        for g in groups.values():
            sub = classes_mod(B, q ** a, g)
            gs.append(sub)
            if len(sub) == q:
                full = True
        if full:
            return a, gs
    return None


def one_class_structure(B, n, q, big):
    """True and T_q if the first live level of q is one full group, all of B, with sizes (big, 1^(q-1))."""
    fl = first_live(B, n, q)
    if fl is None:
        return None
    a, gs = fl
    if len(gs) != 1:
        return None
    sub = gs[0]
    sizes = sorted(len(v) for v in sub.values())
    if len(sub) == q and sizes == [1] * (q - 1) + [big]:
        return set(max(sub.values(), key=len))
    return None


def conditions(B, n):
    s3 = single_structure(B, n, 3); s5 = single_structure(B, n, 5); s7 = single_structure(B, n, 7)
    if s3 is None or s5 is None or s7 is None:
        return 'outside M'
    S3, S5, S7 = s3[0], s5[0], s7[0]
    if len(S3) != 2 or len(S5) != 4 or len(S7) != 6:
        return 'outside M'
    if S3 & S5 or S3 & S7 or S5 & S7:
        return 'not (iv)'
    T11 = one_class_structure(B, n, 11, 13)
    if T11 is None or not (S3 | S5 | S7) <= T11:
        return 'not (v)'
    T13 = one_class_structure(B, n, 13, 11)
    if T13 is None or not (S3 | S5) <= T13:
        return 'not (vi)'
    T17 = one_class_structure(B, n, 17, 7)
    if T17 is None or not (S3 | S5) <= T17:
        return 'not (vii)'
    T19 = one_class_structure(B, n, 19, 5)
    if T19 is None:
        return 'not (viii)'
    y = (T11 - S3 - S5 - S7).pop()
    if y in T13 or len(T13 & S7) > 1:
        return 'not (ix)'
    if S3 <= T19 or len(T19 & (S7 | {y})) > 1:
        return 'not (x)'
    return 'all'


def run(mode, seed, budget):
    rnd = random.Random(seed)
    t0 = time.time()
    ts = top_sets(rnd, rnd.choice([0, 1]), 0, rnd.choice([0, 1]), False)
    res = {p: level1(rnd, p, ts[p]) for p in (3, 5, 7, 11, 13, 17, 19)}
    if mode == 'rand':
        # 9, 25, 49, 121 in the modulus: second digits random where they do not matter for the first level
        for p in (3, 5, 7, 11):
            if rnd.random() < 0.6:
                r = res.pop(p)
                res[p * p] = [x + p * rnd.randrange(p) for x in r]
        if rnd.random() < 0.5:
            res[23] = rnd.sample(range(23), 23)
    mods = sorted(res)
    B, n = general(res)
    c0 = C.count(B, n)
    assert c0 == 947100 and conditions(B, n) == 'all', (c0, conditions(B, n))
    hist = {}
    by_cond = {}
    worst = (0, None)
    nn = 0
    if mode == 'all':
        moves = [(i, q, r) for i in range(M) for q in mods for r in range(q) if r != res[q][i]]
    else:
        moves = None
    k = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    while time.time() - t0 < budget:
        cur = {q: list(res[q]) for q in mods}
        if mode == 'all':
            if k >= len(moves):
                break
            i, q, r = moves[k]
            k += 1
            cur[q][i] = r
        else:
            for _ in range(rnd.choice([1, 1, 2])):
                i = rnd.randrange(M); q = rnd.choice(mods)
                r = rnd.randrange(q)
                cur[q][i] = r
        B, n = general(cur)
        got = C.count(B, n)
        cond = conditions(B, n)
        assert got <= 947100, ('REFUTATION', B, n, got)
        if cond == 'all':
            assert got == 947100, ('(i) to (x) read, count not 947100', got, B, n)
        else:
            assert got <= 947098, ('count 947100 without (i) to (x)', cond, B, n)
            if got > worst[0]:
                worst = (got, cond)
        hist[got] = hist.get(got, 0) + 1
        d = by_cond.setdefault(cond, [0, 0])
        d[0] += 1
        d[1] = max(d[1], got)
        nn += 1
    print('mode %s, seed %d, modulus %d: %d neighbours counted%s; ASSERTED: none above 947100; 947100 exactly when the reader finds (i) to (x); otherwise at most 947098' % (mode, seed, n if mode == 'all' else 0, nn, (' (all %d single changes)' % len(moves)) if mode == 'all' and k >= len(moves) else ''))
    print('   by what the reader finds (number, largest count):', sorted(by_cond.items()))
    print('   the largest counts:', sorted(hist.items(), reverse=True)[:6], '; seconds %.0f' % (time.time() - t0))


if __name__ == '__main__':
    run(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]))
