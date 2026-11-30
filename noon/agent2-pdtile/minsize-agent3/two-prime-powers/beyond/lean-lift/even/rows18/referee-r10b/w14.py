"""Referee r10b: a search AGAINST Lemma W (2): W(A) <= 170 for fourteen elements A = C u Y.
A lives on a modulus m prime to 3 (the residues modulo 3 only say which four elements are Y, so EVERY choice of four
of the fourteen elements as Y occurs in some multiset of the row).  For each A: N'(A) exactly (cnt.py), then
Wmax(A) = the largest W over all 1001 choices of Y.  Annealing on Wmax.  Asserted for every count: Wmax <= 170.
usage: w14.py SEED SECONDS"""
import sys, time, random
import numpy as np
from itertools import combinations
from cnt import divisors, bad_tab, signs

COMB = np.array(list(combinations(range(14), 4)))
WT = np.array([6, 0, 4, 0, 1])

def five_live(A, m):
    i = 1
    while m % 5 ** i == 0:
        gr = {}
        for b in A: gr.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
        if any(len(g) == 5 for g in gr.values()): return i
        i += 1
    return None

def wmax(A, m):
    divs = divisors(m); t = bad_tab(A, m)
    acc = np.zeros(1 << 13, dtype=bool)
    for d in divs:
        if d > 1: acc |= t[d]
    Np = acc & ~t[1]
    i1 = five_live(A, m); n5 = 0 if i1 is None else 2 * int((t[5 ** i1] & ~t[1]).sum())
    R = signs(14)[Np]                                  # half of N'(A); tau changes sign under negation, the weight does not
    if len(R) == 0: return 0, 0, n5, None
    tau = np.abs(R[:, COMB].sum(axis=2))               # k x 1001
    W = 2 * WT[tau].sum(axis=0)
    j = int(W.argmax())
    return int(W[j]), 2 * len(R), n5, tuple(COMB[j])

def main():
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    mods = [35, 55, 77, 385, 175, 245, 65, 91, 455, 1225, 275, 539, 1925]
    best = {}; cnt = 0; fails = []; starts = 0
    named = (385, [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345])
    w, k, n5, Y = wmax(named[1], named[0])
    print("T14's multiset of Remark N14' on Z_385: |N'| = %d, signings bad at the first live power of 5 outside sum 0: %d, largest W over the choices of Y: %d (Y at places %s)" % (k, n5, w, Y))
    def rec(m, A, w, k, n5, Y):
        key = "N_5(A) empty" if n5 == 0 else "N_5(A) not empty"
        if key not in best or w > best[key][0]: best[key] = (w, k, n5, m, list(A), Y)
        if w > 170: fails.append((m, list(A), w))
    while time.time() - t0 < secs:
        starts += 1; m = rng.choice(mods)
        if starts == 1: m, A = named[0], list(named[1])
        else:
            kk = rng.choice([3, 4, 5, 6, 8]); pool = [rng.randrange(m) for _ in range(kk)]
            A = sorted(rng.choice(pool) for _ in range(14)) if rng.random() < 0.5 else sorted(rng.randrange(m) for _ in range(14))
        w, k, n5, Y = wmax(A, m); cnt += 1; rec(m, A, w, k, n5, Y); stale = 0
        pp = [q for q in (5, 25, 7, 49, 11, 13) if m % q == 0 and (q in (11, 13) or True)]
        while stale < 150 and time.time() - t0 < secs:
            A2 = list(A); i = rng.randrange(14); q = rng.choice(pp)
            newr = rng.choice(A) % q if rng.random() < 0.6 else rng.randrange(q)
            x = A2[i]; step = (newr - x) % q
            # change the residue modulo q only (Chinese remainder)
            mq = m // q
            if mq % 5 == 0 and q in (5, 25): continue
            if mq % 7 == 0 and q in (7, 49): continue
            A2[i] = (x + step * mq * pow(mq, -1, q)) % m
            A2.sort()
            if A2 == A: continue
            w2, k2, n52, Y2 = wmax(A2, m); cnt += 1; rec(m, A2, w2, k2, n52, Y2)
            if (w2, k2) >= (w, k):
                stale = 0 if (w2, k2) > (w, k) else stale + 1
                A, w, k = A2, w2, k2
            else: stale += 1
    print("a search against W(A) <= 170: seed %d, %.0f seconds, %d starts, %d exact counts on %s" % (seed, secs, starts, cnt, mods))
    for key in sorted(best):
        w, k, n5, m, A, Y = best[key]
        print("  %s: largest W met %d (|N'(A)| = %d, %d at the first live power of 5), on Z_%d: %s, Y at places %s" % (key, w, k, n5, m, A, Y))
    print("  failures:", len(fails), fails[:5])

main()
