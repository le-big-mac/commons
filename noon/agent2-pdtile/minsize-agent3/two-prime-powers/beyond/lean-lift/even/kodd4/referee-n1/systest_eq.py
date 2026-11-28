"""systest.py -- exact N(S) on systems (referee's evaluator: a pass over the classes of elements), against
 (1) Lemma 1: N <= W_ind - LB for the lex order, the reversed lex order and one random order;
 (2) Theorem 1: K_fam - N >= W_non - X(G) >= W_non - 0.5351 W_3(G) >= 0.4649 W_non;
 (3) Corollary 2: N <= K_fam, equality iff W_non = 0; N <= K_fam - 0.4649 f_p f_q W_all(V minus {p,q}) for each edge.
usage: systest.py MODE SECONDS SEED p1,p2,...   MODE in all | rand"""
import sys, random, time, itertools
from fractions import Fraction as Fr
from core import *
mode, secs, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
primes = [int(x) for x in sys.argv[4].split(",")]; n = len(primes)
rng = random.Random(seed)
fw = [f(p) for p in primes]
KF = Kfam(n, primes, fw)
cache = {}
C = Fr(5351, 10000)
def Wall_of(mask):
    t = Fr(0)
    for T in submasks(mask):
        if popc(T) & 1:
            w = Fr(1)
            for v in bits(T): w *= fw[v]
            t += w
    return t
def info(adj):
    key = tuple(adj)
    if key in cache: return cache[key]
    r = analyse(n, primes, adj, fw)
    ind = r['ind']; mx = r['mx']
    Wall, Wind, W3 = weights(n, fw, adj, ind)
    X, X1, X2 = X_formula(n, primes, fw, adj, ind)
    LBrev = analyse(n, primes, adj, fw, mx=mx[::-1])['LB']
    rnd = mx[:]; rng.shuffle(rnd)
    LBrnd = analyse(n, primes, adj, fw, mx=rnd)['LB']
    edges = [(a, b) for a in range(n) for b in range(a + 1, n) if (adj[a] >> b) & 1]
    cor = [C and (1 - C) * fw[a] * fw[b] * Wall_of(((1 << n) - 1) & ~(1 << a) & ~(1 << b)) for a, b in edges]
    d = dict(Wall=Wall, Wind=Wind, W3=W3, Wnon=Wall - Wind, X=X, Loss=r['Loss'], LB=r['LB'], LBrev=LBrev, LBrnd=LBrnd,
             l3fail=r['fail'], EX=r['EX'], cor=max(cor) if cor else Fr(0), nedges=len(edges))
    assert KF == Wall - r['Loss'], "K_fam differs from W_all - Loss"
    cache[key] = d; return d
stats = dict(systems=0, shared=0, three=0, nested=0, at3=0, l1=0, l1rev=0, l1rnd=0, thm_a=0, thm_b=0, thm_c=0, aboveK=0, eq_wrong=0, cor=0,
             l3fail=0, l4diff=0, eqLB=0)
minratio = None; minat = None; maxXW3 = Fr(0); maxgap = None
seen = set()
def test(classes):
    global minratio, minat, maxXW3
    key = frozenset(classes.items())
    if key in seen: return
    seen.add(key)
    stats['systems'] += 1
    N, adj = exactN(n, primes, classes)
    d = info(adj)
    if not any(adj):
        assert N == KF, "family value differs"
        return
    stats['shared'] += 1
    if any(popc(S) >= 3 for S in classes): stats['three'] += 1
    Am = [0] * n   # nested: every element of A_p lies in A_q
    for a in range(n):
        for b in range(n):
            if a != b and all((S >> b) & 1 for S in classes if (S >> a) & 1): stats['nested'] += 1; break
        else: continue
        break
    if primes[0] == 3 and adj[0]: stats['at3'] += 1
    if N > d['Wind'] - d['LB']: stats['l1'] += 1; print("LEMMA 1 FAILS (lex)", primes, classes)
    if N == d['Wind'] - d['LB']: stats['eqLB'] += 1
    if N > d['Wind'] - d['LBrev']: stats['l1rev'] += 1; print("LEMMA 1 FAILS (reversed)", primes, classes)
    if N > d['Wind'] - d['LBrnd']: stats['l1rnd'] += 1; print("LEMMA 1 FAILS (random order)", primes, classes)
    if KF - N < d['Wnon'] - d['X']: stats['thm_a'] += 1; print("THEOREM 1 FAILS (first inequality)", primes, classes)
    if KF - N == d['Wnon'] - d['X']: stats['eqthm'] = stats.get('eqthm', 0) + 1
    if d['X'] > C * d['W3']: stats['thm_b'] += 1; print("LEMMA 5 FAILS", primes, adj)
    if KF - N < (1 - C) * d['Wnon']: stats['thm_c'] += 1; print("THEOREM 1 FAILS (0.4649 W_non)", primes, classes)
    if N > KF: stats['aboveK'] += 1; print("REFUTATION: N > K_fam", primes, classes, N, KF)
    if (N == KF) != (d['Wnon'] == 0): stats['eq_wrong'] += 1; print("EQUALITY CASE WRONG", primes, classes)
    if KF - N < d['cor']: stats['cor'] += 1; print("COROLLARY 2 (edge form) FAILS", primes, classes)
    if d['l3fail']: stats['l3fail'] += 1
    if d['EX'] != d['X']: stats['l4diff'] += 1
    if d['Wnon'] > 0:
        r = (KF - N) / d['Wnon']
        if minratio is None or r < minratio: minratio = r; minat = dict(classes)
    if d['W3'] > 0 and d['X'] / d['W3'] > maxXW3: maxXW3 = d['X'] / d['W3']
def from_sets(A): return classes_of(n, A)
t0 = time.time()
if mode == "all":
    multi = [S for S in range(1, 1 << n) if popc(S) >= 2]
    cap = [p - 1 for p in primes]
    def rec(i, rem, cur):
        if time.time() - t0 > secs: raise TimeoutError
        if i == len(multi):
            cl = dict(cur)
            for v in range(n):
                if rem[v]: cl[1 << v] = rem[v]
            test(cl); return
        S = multi[i]; bs = bits(S)
        for c in range(0, min(rem[v] for v in bs) + 1):
            if c:
                for v in bs: rem[v] -= 1
                cur[S] = c
            rec(i + 1, rem, cur)
        c = cur.pop(S, 0)
        for v in bs: rem[v] += c
    complete = True
    try: rec(0, cap[:], {})
    except TimeoutError: complete = False
    print("primes", primes, ": EVERY system (class counts)" if complete else ": enumeration STOPPED by the clock (incomplete)")
else:
    kinds = {}
    while time.time() - t0 < secs:
        kind = rng.choice(["pool", "pool", "tight", "nested", "core", "sparse", "sparse", "at_smallest"])
        if kind == "pool":
            pool = rng.randint(max(primes) - 1, sum(p - 1 for p in primes))
            A = [set(rng.sample(range(pool), p - 1)) for p in primes]
        elif kind == "tight":
            pool = max(primes) - 1 + rng.randint(0, 3)
            A = [set(rng.sample(range(pool), p - 1)) for p in primes]
        elif kind == "nested":
            A = [set(range(s, s + p - 1)) for p, s in zip(primes, [rng.choice([0, 0, 0, 1, 2, 5]) for _ in primes])]
        else:
            A = [set((v, i) for i in range(p - 1)) for v, p in enumerate(primes)]
            if kind == "core":
                k = rng.randint(2, n); grp = rng.sample(range(n), k); c = rng.randint(1, min(primes[v] for v in grp) - 1)
                for v in grp:
                    A[v] = set(list(A[v])[:primes[v] - 1 - c]) | set(("c", i) for i in range(c))
            for _ in range(rng.randint(0 if kind == "core" else 1, 6)):
                a, b = rng.sample(range(n), 2)
                if kind == "at_smallest": a = 0
                x = rng.choice(sorted(A[a], key=str))
                if x in A[b]: continue
                y = rng.choice(sorted(A[b] - A[a], key=str)) if A[b] - A[a] else None
                if y is None: continue
                A[b].remove(y); A[b].add(x)
        assert all(len(A[v]) == primes[v] - 1 for v in range(n))
        before = stats['systems']
        test(from_sets(A))
        if stats['systems'] > before: kinds[kind] = kinds.get(kind, 0) + 1
    print("primes", primes, ": random systems, different ones by generator:", sorted(kinds.items()))
print("  K_fam =", KF, "; different systems:", stats['systems'], "; with a shared element:", stats['shared'], "; sharing graphs with an edge:", sum(1 for k in cache if any(k)),
      "; with an element in 3 or more primes:", stats['three'], "; with some A_p inside another A_q:", stats['nested'], "; with an edge at the smallest prime (3):", stats['at3'])
print("  failures: Lemma 1 lex %d, reversed %d, random order %d ; Theorem 1 first ineq. %d ; X > 0.5351 W_3 %d ; K_fam - N < 0.4649 W_non %d ; N > K_fam %d ; equality case %d ; edge form of Cor. 2 %d ; graphs with a Lemma 3 failure %d ; Lemma 4 formula differs %d"
      % (stats['l1'], stats['l1rev'], stats['l1rnd'], stats['thm_a'], stats['thm_b'], stats['thm_c'], stats['aboveK'], stats['eq_wrong'], stats['cor'], stats['l3fail'], stats['l4diff']))
print("  equality K_fam - N = W_non - X(G) (first inequality of Theorem 1) in", stats.get('eqthm', 0), "systems with a shared element")
print("  N = W_ind - LB_lex in", stats['eqLB'], "; smallest (K_fam - N)/W_non = %s at %s ; largest X/W_3 = %.6f ; seconds %.0f" % (("%.6f" % float(minratio)) if minratio is not None else "-", minat, float(maxXW3), time.time() - t0))
