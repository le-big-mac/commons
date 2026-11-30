# (D2), (D3) of Lemma D17 against direct counts of the sixteen elements D = B without u_2, and Y_q formed through eta itself.
import sys, random, time
from collections import Counter
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t17b')
from rcount import bad_sets, signs, factor, divisors
import main17 as M

def run(seed, budget):
    rng = random.Random(seed)
    t = time.time(); ncase = 0; nfail = 0; npairs = 0; nonempty = 0
    kinds = Counter(); ymax = Counter(); gap = Counter()
    E17 = signs(17); E16 = signs(16)
    while time.time() - t < budget:
        r = rng.random()
        if r < 0.3:
            B, n, kind = M.gen_thm2(rng, 'fam')
        elif r < 0.5:
            B, n, kind = M.gen_thm2(rng, 'cor5')
        elif r < 0.75:
            B, n, kind = M.gen_target(rng)
        else:
            B, n, kind = M.gen_near(rng)
        f = factor(n); a3 = f.get(3, 0); mm = n // 3 ** a3
        j0, cls = M.split3(B, a3)
        if tuple(len(c) for c in cls) != (15, 1, 1):
            continue
        u1 = cls[1][0]; u2 = cls[2][0]
        Didx = [k for k in range(17) if k != u2]
        Dv = [B[k] for k in Didx]
        p1 = Didx.index(u1)
        t0 = 3 ** j0
        bsB = bad_sets(B, n, only=set(t0 * e for e in divisors(mm)))
        bsD = bad_sets(Dv, mm)
        ncase += 1; kinds[kind] += 1
        fails = []
        sumsD = E16.sum(axis=1)
        Y = {}
        for e in divisors(mm):
            w = bsB[t0 * e]
            rows = E17[w]
            if len(rows) and not (rows[:, u1] == rows[:, u2]).all():
                fails.append('(D2) signs of u1, u2 at e = %d' % e)
            eta = rows[:, Didx].copy()
            eta[:, p1] = -eta[:, p1]
            eta = eta * eta[:, :1]
            got = set(map(tuple, eta.tolist()))
            if (B[u1] - B[u2]) % e == 0:
                exp = set(map(tuple, E16[bsD[e]].tolist()))
            else:
                exp = set()
            npairs += 1
            if got or exp:
                nonempty += 1
            if got != exp or len(got) != len(rows):
                fails.append('(D2) at e = %d: %d against %d' % (e, len(got), len(exp)))
            Y[e] = got
        # (D3): Y(B) -> eta in N'(D) bad at some e > 1 with e | u1 - u2
        X = Y[1]
        yb = set()
        for e in Y:
            if e > 1:
                yb |= Y[e]
        yb -= X
        nd = set()
        for e in divisors(mm):
            if e > 1 and (B[u1] - B[u2]) % e == 0:
                rows = E16[bsD[e] & (sumsD != 0)]
                nd |= set(map(tuple, rows.tolist()))
        if yb != nd:
            fails.append('(D3) Y against N-prime(D) with e | u1 - u2: %d against %d' % (len(yb), len(nd)))
        # Y_q through eta, and N_q(D) outside F_0
        def alllive(e):
            return all(M.live(B, Didx, p, i) for p, i in factor(e).items())
        yq = {q: set() for q in (5, 7, 11, 13, 17)}; nqd = {q: set() for q in (5, 7, 11, 13, 17)}
        for e in divisors(mm):
            if e > 1 and alllive(e):
                q = max(factor(e))
                rows = E16[bsD[e] & (sumsD != 0)]
                s = set(map(tuple, rows.tolist()))
                nqd[q] |= s
                if (B[u1] - B[u2]) % e == 0:
                    yq[q] |= s
        un = set()
        for q in yq:
            un |= yq[q]
        if un != yb:
            fails.append('Y is not the union of the Y_q formed through eta')
        for q, bound in ((5, 128), (7, 70), (11, 8), (13, 2), (17, 0)):
            if 2 * len(nqd[q]) > bound:
                fails.append('Lemma C16 bound at %d: %d' % (q, 2 * len(nqd[q])))
            ymax['N_%d(D) outside F_0' % q] = max(ymax['N_%d(D) outside F_0' % q], 2 * len(nqd[q]))
            ymax['Y_%d' % q] = max(ymax['Y_%d' % q], 2 * len(yq[q]))
        if fails:
            nfail += 1
            print('FAILURE', fails, B, n, flush=True)
    print('d2test seed %d: %d multisets with 3-split (15,1,1), %d with a failed assertion; pairs (multiset, e): %d, of them with a signing: %d; %.0f seconds' % (seed, ncase, nfail, npairs, nonempty, time.time() - t))
    print('by generator:', sorted(kinds.items()))
    print('largest:', sorted(ymax.items()))

run(int(sys.argv[1]), float(sys.argv[2]))
