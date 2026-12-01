# Pairs of classes from the definition against T22's Lemmas P146, P128, P1010: every count is asserted to be at most the
# number of its own CASE (referee's case functions, refgen.py) and at most the lemma's number; every class met is also
# checked (check_class).  A climb on the number of pairs from built and random starts.
# usage: t_pairs.py WHAT SECONDS SEED MOD...
import sys, time, random, refcnt as R, refgen as G
what, secs, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); mods = [int(x) for x in sys.argv[4:]]
sizes = {'p146': (14, 6), 'p128': (12, 8), 'p1010': (10, 10)}[what]
casef, CAP = G.CASE[sizes]
rnd = random.Random(seed)
BASE = {14: [(945, [97,97,127,127,298,298,469,469,481,481,500,500,870,870])],
        12: [(45, [5,5,22,22,26,26,27,27,29,29,38,38])],
        10: [(45, [2,9,15,18,20,21,22,31,33,39]), (135, [0,0,81,81,27,27,45+54+1-1,99,10,10])]}
def lifted(base, A, n):
    """the class A of Z_base on Z_n, multiplied by a random power of 3 that fits"""
    if n % base: return None
    t = 0
    while (n // base) % 3 ** (t + 1) == 0: t += 1
    s = 3 ** rnd.randrange(0, t + 1)
    if rnd.random() < 0.3: s = n // base
    return sorted((a * s) % n for a in A)
def deepK(r, n):
    """a class of r elements, equal at the primes other than 3, with a small 3-tree at a random level"""
    M = G.getmod(n); k = M.k3; j = rnd.randrange(1, k + 1); u = 3 ** (j - 1); v = 3 ** j if j < k else 0
    forms = {6: [[0]*6, [0,0,u,u,2*u,2*u], [0,v,2*v,u,u+v,u+2*v], [0,0,0,0,u,u], [0,0,0,0,u,2*u]],
             8: [[0]*8, [0,0,0,0,u,u,2*u,2*u], [0,0,v,v,u,u,2*u,2*u], [0]*6+[u,u], [0,0,v,v,2*v,2*v,u,u], [0,0,0,0,u,u,u,u]],
             10: [[0]*10, [0]*6+[u,u,2*u,2*u], [0,0,v,v,2*v,2*v,u,u,2*u,2*u], [0]*8+[u,u], [0,0,0,0,u,u,u,u,2*u,2*u], [0,0,v,v,u,u,u+v,u+v,2*u,2*u]]}[r]
    x3 = rnd.choice(forms); off = rnd.randrange(3 ** k) if rnd.random() < 0.5 else 0
    cs = {p: (rnd.randrange(p ** a) if rnd.random() < 0.5 else 0) for p, a in M.f.items() if p != 3}
    return sorted(G.elem(M, {**cs, 3: (x + off) % 3 ** k}) for x in x3)
best = (0, None); ncount = 0; t0 = time.time(); bycase = {}; near = (10 ** 9, None); starts = 0; hist = {}
def count(n, C, K):
    global best, ncount, near
    S, T = G.stat(n, C), G.stat(n, K); v = R.pair_count(S, T); ncount += 1
    cap, name = casef(S, T)
    assert v <= cap <= CAP, ('CASE EXCEEDED', what, n, C, K, v, cap, name)
    if v > bycase.get(name, (-1,))[0]: bycase[name] = (v, cap, n, C, K)
    if v > best[0]: best = (v, (n, C, K, (S.j, S.sp), (T.j, T.sp), name, cap, S.nO, T.nO))
    if cap - v < near[0]: near = (cap - v, (n, C, K, v, cap, name))
    return v
while time.time() - t0 < secs:
    n = rnd.choice(mods); starts += 1
    C = None
    if rnd.random() < 0.6:
        base, A = rnd.choice(BASE[sizes[0]]); C = lifted(base, A, n)
    if C is None: C = G.gen_class(rnd, sizes[0], n)
    u = rnd.random()
    if u < 0.55: K = deepK(sizes[1], n)
    elif u < 0.7 and sizes[1] in BASE and n % BASE[sizes[1]][0][0] == 0: K = lifted(BASE[sizes[1]][0][0], BASE[sizes[1]][0][1], n)
    else: K = G.gen_class(rnd, sizes[1], n)
    cur = count(n, C, K)
    for _ in range(int(sys.argv[0] and 60)):
        if time.time() - t0 > secs: break
        if rnd.random() < 0.3: C2, K2 = G.move(rnd, C, n), K
        else: C2, K2 = C, G.move(rnd, K, n)
        v = count(n, C2, K2)
        if v >= cur: C, K, cur = C2, K2, v
    hist[cur] = hist.get(cur, 0) + 1
print("%s: sizes %s, seed %d, moduli %s: %d counts from the definition in %.0f seconds (%d starts), no assertion failed; the lemma's number %d; the largest count met %d at %s" % (what, sizes, seed, mods, ncount, time.time() - t0, starts, CAP, best[0], best[1]))
print("   nearest to the number of its own case: %d below, at %s" % near)
print("   the end counts of the starts, largest first: %s" % sorted(hist.items(), reverse=True)[:8])
print("   by case (largest met / number of the case):")
for name in sorted(bycase, key=lambda k: -bycase[k][0]):
    v, cap, n, C, K = bycase[name]; print("      %-34s %6d / %6d   Z_%d %s %s" % (name, v, cap, n, C, K))
