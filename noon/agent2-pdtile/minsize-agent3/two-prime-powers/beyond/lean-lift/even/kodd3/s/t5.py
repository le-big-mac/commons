"""Test of the case rule of Theorem 6 (2.4) against exact values.  For a random system on {3} u S_k (shared singles at
random; by sysdec.py its E[N] is K_other of a decoration on Z_(3 prod S_k), where P = S_k and every divisor is a
V-divisor), read off its configuration: q is of type '3' if it shares an element with A_3, else 'good'; H = the
incompatible pairs of good primes.  The rule says  E[N] <= SQ(S_k) - max over S' of [SQ(S') - U(H[S']) + deficits].
Checked exactly (E[N] by sys2.EN).  usage: t5.py p1,p2,.. seconds seed      (the primes of S_k, all >= 5)"""
import sys, time, random, itertools
from fractions import Fraction as Fr
from sys2 import EN
args = sys.argv[1:]; sys.argv = sys.argv[:1]
from num2 import f, K, SQ
Sk = tuple(int(x) for x in args[0].split(",")); secs = float(args[1]); rng = random.Random(int(args[2]))
memoU = {}
def U(S, E):
    key = (S, E)
    if key in memoU: return memoU[key]
    if not E: memoU[key] = K((3,) + S); return memoU[key]
    best = None
    for q in S:
        nb = {a if b == q else b for (a, b) in E if q in (a, b)}
        if not nb: continue
        R = tuple(x for x in S if x != q); ER = frozenset(e for e in E if q not in e)
        R0 = tuple(x for x in R if x not in nb); ER0 = frozenset(e for e in ER if e[0] in R0 and e[1] in R0)
        low = max(K((3,) + I) for k in range(len(R0) + 1) for I in itertools.combinations(R0, k)
                  if not any((a, b) in ER0 for a, b in itertools.combinations(I, 2)))
        val = U(R, ER) + U(tuple(sorted(R0 + (q,))), ER0) - low
        if best is None or val < best: best = val
    memoU[key] = best; return best
def rule(types, E):
    good = tuple(q for q in Sk if types[q] == "good"); best = None
    for k in range(len(good) + 1):
        for Sp in itertools.combinations(good, k):
            Ein = frozenset(e for e in E if e[0] in Sp and e[1] in Sp)
            tot = SQ(Sp) - U(Sp, Ein); out = [q for q in Sk if q not in Sp]
            for i, q in enumerate(out):
                if types[q] == "3": tot += f(q) / 4 * sum(f(x) for x in list(Sp) + out[:i])
                else:
                    nb = {a if b == q else b for (a, b) in E if q in (a, b)} & set(Sp)
                    tot += sum(f(q) * f(x) / 2 for x in nb)
                    tot += sum(f(q) * f(x) * f(y) for x, y in itertools.combinations(Sp, 2) if x in nb or y in nb)
            if best is None or tot > best: best = tot
    return best
V = [3] + list(Sk); t0 = time.time(); n = 0; fails = 0; kinds = {}; least = None; eq = 0
while time.time() - t0 < secs:
    th = rng.choice([0.02, 0.05, 0.2, 0.5, 0.9]); pool = []; A = {}; order = V[:]; rng.shuffle(order); c = 0
    for p in order:
        mine = []
        for _ in range(p - 1):
            cand = [x for x in pool if x not in mine]
            if cand and rng.random() < th: mine.append(rng.choice(cand))
            else: mine.append(c); pool.append(c); c += 1
        A[p] = mine
    types = {q: ("3" if set(A[q]) & set(A[3]) else "good") for q in Sk}
    E = frozenset((a, b) for a, b in itertools.combinations(Sk, 2) if types[a] == types[b] == "good" and set(A[a]) & set(A[b]))
    bound = SQ(Sk) - rule(types, E); en = EN(V, A); n += 1
    key = "type 3: %d, edges: %d" % (sum(t == "3" for t in types.values()), len(E)); kinds[key] = kinds.get(key, 0) + 1
    if en > bound: fails += 1; print("FAILURE", A, types, sorted(E), en, bound, flush=True)
    if en == bound: eq += 1
    if (types, E) != ({q: "good" for q in Sk}, frozenset()) and (least is None or bound - en < least[0]): least = (bound - en, dict(types), sorted(E))
print("S_k =", Sk, "systems", n, "failures", fails, "; equality", eq)
print("by configuration:", dict(sorted(kinds.items())))
print("least slack among the configurations with a defect:", least[0], "=", float(least[0]), least[1:])
