# Referee's test of T19's Lemma K and Lemma K' as the text on twenty-one elements uses them:
# B = twenty-one elements with the single structure at 3, 5, 7 (built by chkm.build), A a sub-multiset (2 to 12 elements),
# the exact sets of the signings of A bad at a divisor (xbad.bad_at) against the statements (K1) to (K4), K' (a), (b), (c).
# usage: chkk.py SEED SECONDS
import sys, time, random
from math import prod
from itertools import combinations, product
from collections import Counter
import numpy as np
import chkm, xbad


def bad_sub(B, A, d, fd):
    return xbad.bad_at([B[b] for b in A], d, sorted(fd))


def main(seed, secs):
    rng = random.Random(seed)
    st = Counter()
    t0 = time.time()
    while time.time() - t0 < secs:
        B, n, plan = chkm.build(rng, rng.choice(['mix', 'eleven']), 300)
        fac = xbad.factorize(n)
        ss = {p: chkm.single_structure(B, p, fac[p]) for p in (3, 5, 7)}
        ip = {p: ss[p][0] for p in ss}
        S = {p: ss[p][2] for p in ss}
        T = {p: ss[p][1] for p in ss}
        ds = xbad.divisors(fac)
        ctx = (B, n)
        st['multisets'] += 1
        for _ in range(12):
            kind = rng.random()
            size = rng.randint(2, 12)
            if kind < 0.3:
                A = rng.sample(range(21), size)
            elif kind < 0.75:
                base = set()
                for p in rng.sample([3, 5, 7], rng.choice([1, 1, 2, 2, 3])):
                    base |= set(S[p])
                rest = [b for b in range(21) if b not in base]
                A = list(base) + rng.sample(rest, rng.randint(0, max(0, 12 - len(base))))
            elif kind < 0.85:
                A = list(S[rng.choice([3, 5, 7])])
            else:
                # no single element of 3, 5, 7 at all, or one of them cut
                rest = [b for b in range(21) if all(b not in S[p] for p in (3, 5, 7))]
                A = rng.sample(rest, min(len(rest), rng.randint(2, 9)))
                if rng.random() < 0.5:
                    A.append(rng.choice(S[rng.choice([5, 7])]))
            A = sorted(set(A))
            if len(A) < 1 or len(A) > 13:
                continue
            st['sub-multisets'] += 1
            m = len(A)
            pos = {b: i for i, b in enumerate(A)}
            allA = np.arange(1 << m, dtype=np.int64)
            totA = np.bitwise_count(allA).astype(np.int64) * 2 - m

            def D(P):
                return prod(p ** ip[p] for p in P), {p: ip[p] for p in P}

            def mk(items):
                return sum(1 << pos[b] for b in items)
            # ----- Lemma K' -----
            for r in (1, 2, 3):
                for P in combinations((3, 5, 7), r):
                    d, fd = D(P)
                    ex = bad_sub(B, A, d, fd)
                    Pp = [p for p in P if set(S[p]) <= set(A)]
                    cut = any(set(S[p]) & set(A) and not set(S[p]) <= set(A) for p in P)
                    if cut:
                        chkm.check(len(ex) == 0, "K' (a): A cuts S_p", ctx + (A, P))
                        st["K' (a): A cuts some S_p, no signing"] += 1
                        continue
                    d2, fd2 = D(Pp)
                    ex2 = bad_sub(B, A, d2, fd2)
                    chkm.check(np.array_equal(ex, ex2), "K' (a), (c): bad at D(P) = bad at D(P')", ctx + (A, P))
                    st["K' (a), (c) asserted"] += 1
                    # (b) for P' = Pp
                    disj = all(not (set(S[p]) & set(S[r2])) for p, r2 in combinations(Pp, 2))
                    pred = np.zeros(1 << m, dtype=bool)
                    if disj:
                        for e in product((1, -1), repeat=len(Pp)):
                            cond = totA == sum(ee * p for ee, p in zip(e, Pp))
                            for ee, p in zip(e, Pp):
                                k = mk(S[p])
                                cond &= (allA & k) == (k if ee == 1 else 0)
                            pred |= cond
                    chkm.check(np.array_equal(np.nonzero(pred)[0], ex2), "K' (b)", ctx + (A, Pp))
                    st["K' (b) asserted"] += 1
                    if len(ex2):
                        st["K' (b): with signings, |P'| = %d" % len(Pp)] += 1
                    if not disj:
                        st["K' (b): the sets S_p inside A not pairwise disjoint"] += 1
            # ----- Lemma K -----
            for p in (3, 5, 7):
                for _2 in range(3):
                    k = rng.randint(1, fac[p])
                    d1, fd1 = rng.choice([t for t in ds if p not in t[1]])
                    if rng.random() < 0.5:
                        # a cofactor from 3, 5, 7 at the levels of the single structures: more signings
                        Q = [r2 for r2 in (3, 5, 7) if r2 != p and rng.random() < 0.6]
                        d1, fd1 = D(Q)
                    d = d1 * p ** k
                    fd = dict(fd1)
                    fd[p] = k
                    ex = bad_sub(B, A, d, fd)
                    ex1 = bad_sub(B, A, d1, fd1)
                    sp = set(S[p]) & set(A)
                    if k < ip[p]:
                        chkm.check(bool(np.all(np.isin(ex, ex1))), "(K1)", ctx + (A, d))
                        st['(K1) asserted'] += 1
                        st['(K1) with signings'] += len(ex) > 0
                    elif k > ip[p]:
                        if sp:
                            chkm.check(len(ex) == 0, "(K2)", ctx + (A, d))
                            st['(K2) asserted'] += 1
                    else:
                        if not sp:
                            chkm.check(np.array_equal(ex, ex1), "(K3), (K4): A misses S_p", ctx + (A, d))
                            st['(K3), (K4) asserted, A misses S_p'] += 1
                            st['(K3), (K4), A misses S_p, with signings'] += len(ex) > 0
                        elif len(sp) < p - 1 or not (set(T[p]) & set(A)):
                            chkm.check(len(ex) == 0, "(K3): A cuts S_p or A = S_p", ctx + (A, d))
                            st['(K3) asserted, A cuts S_p or misses T_p'] += 1
                        else:
                            At = [b for b in A if b in T[p]]
                            b0 = S[p][0]
                            A2 = At + [b0]
                            pred = set()
                            if len(set(B[b] % d1 for b in S[p])) == 1:
                                ex2 = bad_sub(B, A2, d1, fd1)
                                for z in ex2.tolist():
                                    e = -1 if (z >> len(At)) & 1 else 1
                                    s = 0
                                    for i, b in enumerate(At):
                                        if (z >> i) & 1:
                                            s |= 1 << pos[b]
                                    if e == 1:
                                        s |= mk(S[p])
                                    pred.add(s)
                            chkm.check(pred == set(ex.tolist()), "(K3), (K4): S_p inside A", ctx + (A, d, len(pred), len(ex)))
                            st['(K3), (K4) asserted, S_p inside A'] += 1
                            st['(K3), (K4), S_p inside A, with signings'] += len(ex) > 0
    print("seed %d, %.0f s: multisets of twenty-one elements in the setting M: %d; sub-multisets A: %d; failures: %d" % (
        seed, time.time() - t0, st['multisets'], st['sub-multisets'], len(chkm.FAILS)))
    for k in sorted(st):
        print("  %s: %d" % (k, st[k]))
    for f in chkm.FAILS[:10]:
        print("FAILED:", f)


if __name__ == '__main__':
    main(int(sys.argv[1]), float(sys.argv[2]))
