"""Role K23.  Lemma H by itself, for SUB-multisets: B a multiset of twenty-three elements in the setting M (built by
setm23, random structures at 11 and 13), A a sub-multiset of B of 6 to 17 elements (often with one element of every
class of a full group of q, so that A has a full group; often with whole sets S_p), q = 11 or 13, a = 1 or 2,
P any subset of {3, 5, 7}:  the exact set of the signings of A bad at q^a * D(P) (lib23.bad_at, which takes any
number of elements) against the set of the signings with (H0), (H1), (H2), (H3), evaluated here on every signing
of A (first sign +) from the classes of A.      usage: test_h.py SEED SECONDS"""
import sys, time, random
import numpy as np
import lib23, setm23
M = 23
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time()
def plans(Ss, exps):
    qp = {}
    for q in (11, 13):
        a = exps[q]; level = 2 if (a >= 2 and rng.random() < 0.5) else 1
        r = rng.random()
        if q == 11 and r < 0.15:                 # a full group of 11 without a single element, sizes (3,2^10)
            els = list(range(M)); rng.shuffle(els); S3 = list(Ss[0]); rest = [x for x in els if x not in S3]
            tr = S3 + [rest[0]] if rng.random() < 0.6 else els[:3]; others = [x for x in els if x not in tr]
            qp[q] = (level, [[tr] + [others[2 * i:2 * i + 2] for i in range(10)]], False); continue
        if q == 11 and r < 0.3 and a >= 2:        # two full groups
            els = list(range(M)); rng.shuffle(els); S3 = list(Ss[0]); pair = S3 if rng.random() < 0.6 else els[:2]; rest = [x for x in els if x not in pair]
            qp[q] = (2, [[[x] for x in rest[:11]], [list(pair)] + [[x] for x in rest[11:]]], False); continue
        k, Ts, Us = setm23.random_structure(rng, q, M, level == 2)
        npc = len(Ts) + len(Us)
        want = tuple(rng.randrange(npc) if (npc and rng.random() < 0.7) else None for _ in range(3))
        pT, pU, singles = setm23.choose_elements(rng, M, Ts, Us, k, Ss, want)
        qp[q] = (level, setm23.std_groups(rng, q, pT, pU, singles), False)
    return qp
n_B = n_cases = n_pos = n_fullA = n_nosingleA = n_twofullA = n_PA_less = n_h0_fail = 0; bad_total = 0; sizesA = {}
while time.time() - t0 < SECS:
    exps = {3: rng.choice([1, 1, 2]), 5: 1, 7: 1, 11: rng.choice([1, 2, 2]), 13: rng.choice([1, 2])}
    Ss = setm23.pick_S(rng, M, rng.random() < 0.7)
    try: B, n = setm23.assemble(rng, M, exps, Ss, plans(Ss, exps))
    except AssertionError: continue
    ss = {p: setm23.single_structure(B, n, p) for p in (3, 5, 7)}; assert all(s is not None for s in ss.values())
    Sp = {p: ss[p][1] for p in (3, 5, 7)}; lev = {p: ss[p][0] for p in (3, 5, 7)}; n_B += 1
    for trial in range(6):
        q = rng.choice([11, 13]); a = rng.randint(1, exps[q])
        # the sub-multiset A
        size = rng.randint(6, 16); A = set()
        if rng.random() < 0.7:                   # one element (sometimes all) of every class of a group at level a with many classes
            groups = {}
            for t in range(M): groups.setdefault(B[t] % q ** (a - 1), {}).setdefault(B[t] % q ** a, []).append(t)
            g = max(groups.values(), key=len)
            for c in g.values(): A |= set(c) if (len(c) <= 3 and rng.random() < 0.6) else {rng.choice(c)}
        for p in (3, 5, 7):
            if rng.random() < 0.5 and len(A | Sp[p]) <= 16: A |= Sp[p]
        rest = [t for t in range(M) if t not in A]; rng.shuffle(rest)
        while len(A) < size and rest: A.add(rest.pop())
        if len(A) > 17: continue
        A = sorted(A); m = len(A); BA = [B[t] for t in A]; pos = {t: i for i, t in enumerate(A)}
        N = 1 << (m - 1); idx = np.arange(N, dtype=np.int64)
        sg = np.ones((N, m), dtype=np.int64); sg[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
        groupsA = {}
        for t in A: groupsA.setdefault(B[t] % q ** (a - 1), {}).setdefault(B[t] % q ** a, []).append(t)
        fulls = [g for g in groupsA.values() if len(g) == q]
        n_fullA += bool(fulls); n_twofullA += len(fulls) >= 2; n_nosingleA += any(all(len(c) >= 2 for c in g.values()) for g in fulls)
        sizesA[m] = sizesA.get(m, 0) + 1
        for P in ((), (3,), (5,), (7,), (3, 5), (3, 7), (5, 7), (3, 5, 7)):
            d = q ** a
            for p in P: d *= p ** lev[p]
            exact = np.zeros(N, bool); exact[lib23.bad_at(BA, d)] = True
            # Lemma H
            pred = np.ones(N, bool); PA = [p for p in P if Sp[p] <= set(A)]
            if any((Sp[p] & set(A)) and p not in PA for p in P): pred[:] = False; n_h0_fail += 1          # (H0)
            n_PA_less += len(PA) < len(P)
            home = {}
            for p in PA:                                                                                  # (H1)
                cls = {B[t] % q ** a for t in Sp[p]}
                if len(cls) != 1: pred[:] = False
                home[p] = cls.pop() if len(cls) == 1 else None
                s0 = sg[:, pos[min(Sp[p])]]
                for t in Sp[p]: pred &= sg[:, pos[t]] == s0
            if any(Sp[p] & Sp[p2] for p in PA for p2 in PA if p < p2): pred[:] = False
            for g in groupsA.values():                                                                    # (H2), (H3)
                vals = []
                for cres, c in g.items():
                    v = sg[:, [pos[t] for t in c]].sum(axis=1)
                    for p in PA:
                        if home[p] == cres: v = v - p * sg[:, pos[min(Sp[p])]]
                    vals.append(v)
                if len(g) == q:
                    for v in vals[1:]: pred &= v == vals[0]
                else:
                    for v in vals: pred &= v == 0
            assert (pred == exact).all(), ('Lemma H', B, n, A, q, a, P)
            n_cases += 1; n_pos += bool(exact.any()); bad_total += int(exact.sum())
print('seed %s, %d s: multisets B of twenty-three elements in the setting M: %d; cases (A, q, a, P) with the exact set of the signings of A bad at q^a D(P) EQUAL to the set of Lemma H (ASSERTED): %d, of them with a bad signing: %d (signings with first sign +, in all: %d)' % (sys.argv[1], int(time.time() - t0), n_B, n_cases, n_pos, bad_total))
print('  sub-multisets A (each with the eight sets P): with a full group at the level: %d cases of (A, q, a); with two full groups: %d; with a full group without a single element: %d; cases (A, q, a, P) in which some S_p (p in P) is not inside A: %d, of them with an S_p cut by A, where (H0) fails: %d; by the number of elements of A: %s' % (n_fullA, n_twofullA, n_nosingleA, n_PA_less, n_h0_fail, sorted(sizesA.items())))
