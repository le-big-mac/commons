import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p3/f3')
from rf import *
import rf
mode = sys.argv[1]; seed = int(sys.argv[2]); budget = float(sys.argv[3])
rng = random.Random(seed); t0 = time.time()
def m0(L):
    while L % 3 == 0: L //= 3
    return L
def pick(L, conds, cls=None):
    c = [x for x in range(L) if all((x - rr) % m == 0 for m, rr in conds) and (cls is None or x % 3 == cls)]
    return rng.choice(c)
def rnd(L, t): return 3 * rng.randrange(L // 3) + t

def layer_class(L, t, k, kind):
    M0 = m0(L); out = []
    if k == 0: return out
    if kind == 'few':
        base = [rnd(L, t) for _ in range(rng.choice([1, 2]))]; return [rng.choice(base) for _ in range(k)]
    if kind == 'cong9':
        fs = [d for d in divisors(L) if d % 9 == 0]
        while len(out) < k:
            x = rnd(L, t)
            if fs and len(out) + 2 <= k:
                f = rng.choice(fs); out += [x, (x + f * rng.randrange(L // f)) % L]
            else: out.append(x)
        return out
    if kind == 'triple':
        while len(out) < k:
            x = rnd(L, t)
            if len(out) + 3 <= k and L % 9 == 0: out += [x, (x + L // 3) % L, (x + 2 * L // 3) % L]
            elif len(out) + 2 <= k and rng.random() < .5: out += [x, x]
            else: out.append(x)
        return out
    if kind == 'prime' and M0 > 1:
        q = rng.choice(primes(M0)); cl = [rng.randrange(q) for _ in range(2)]
        return [pick(L, [(q, rng.choice(cl))], t) for _ in range(k)]
    return [rnd(L, t) for _ in range(k)]

def pairs_for(Lp, q, mult3=False):
    # one residue in each nonzero class modulo q, as groups of two
    return [(pick(Lp, [(q, c)], 0 if (mult3 and Lp % 3 == 0) else None), 2) for c in range(1, q)]

def inner(Lp, k, kind):
    """atoms (res, mult) of a decoration of about k elements on Z_Lp"""
    M0 = m0(Lp)
    if k <= 0: return []
    if kind == 'few':
        base = [rng.randrange(Lp) for _ in range(rng.choice([1, 2, 3]))]; return [(rng.choice(base), 1) for _ in range(k)]
    if kind == 'pairsq' and M0 > 1:
        q = rng.choice(primes(M0)); at = pairs_for(Lp, q, rng.random() < .5)
        while sum(m for _, m in at) > k: at.pop()
        while sum(m for _, m in at) < k: at.append((pick(Lp, [(q, 0)]), 1))
        return at
    if kind == 'classes' and M0 > 1:
        q = rng.choice(primes(M0)); return [(pick(Lp, [(q, rng.randrange(q))]), 1) for _ in range(k)]
    if kind == 'chain' and Lp % 3 == 0 and k >= 4:
        a = rnd(Lp, 1); b = rnd(Lp, 2)
        fs = divisors(Lp); f1 = rng.choice(fs); f2 = rng.choice(fs)
        w = [(a, 1), ((a + f1 * rng.randrange(Lp // f1)) % Lp, 1), (b, 1), ((b + f2 * rng.randrange(Lp // f2)) % Lp, 1)]
        return w + [(3 * x, m) for x, m in inner(Lp // 3, k - 4, rng.choice(['chain', 'pairsq', 'few', 'rand']))]
    return [(rng.randrange(Lp), 1) for _ in range(k)]

def run_lemma():
    LS = [9, 15, 21, 27, 45, 63, 75, 81, 105, 135, 189, 225, 243, 315, 405]
    while time.time() - t0 < budget:
        L = rng.choice(LS)
        n1 = rng.choice([0, 1, 2, 2, 3, 4, 4, 5, 6, 8, 10]); n2 = rng.choice([0, 1, 2, 2, 3, 4, 4, 5, 6, 8, 10])
        if n1 + n2 > 10 and rng.random() < .8: continue
        if n1 + n2 > 12: continue
        lk = rng.choice(['rand', 'few', 'cong9', 'triple', 'prime']); ik = rng.choice(['rand', 'few', 'pairsq', 'classes', 'chain'])
        k = rng.randrange(0, max(1, 13 - n1 - n2)) if n1 + n2 < 12 else rng.randrange(0, 2)
        W = layer_class(L, 1, n1, lk) + layer_class(L, 2, n2, lk)
        at = [(x, 1) for x in W] + [(3 * x, m) for x, m in expand(inner(L // 3, k, ik))]
        if sum(m for _, m in at) == 0: continue
        analyze(L, at, 'lemma: layer ' + lk + ' / inner ' + ik)

def two_pairs(L, kind):
    """returns a, a2, b, b2 and the primes used"""
    M0 = m0(L); ps = primes(M0)
    if kind == 'onres' and ps:
        q = rng.choice(ps); c = rng.randrange(q)
        return [pick(L, [(q, c)], 1), pick(L, [(q, c)], 1), pick(L, [(q, c)], 2), pick(L, [(q, c)], 2)], [q]
    if kind == 'parallel' and ps:
        q = rng.choice(ps); c, c2 = rng.sample(range(q), 2)
        return [pick(L, [(q, c)], 1), pick(L, [(q, c2)], 1), pick(L, [(q, c)], 2), pick(L, [(q, c2)], 2)], [q]
    if kind == 'crossed' and len(ps) >= 2:
        p, q = rng.sample(ps, 2); c, c2 = rng.sample(range(p), 2); e, e2 = rng.sample(range(q), 2)
        return [pick(L, [(p, c), (q, e)], 1), pick(L, [(p, c2), (q, e2)], 1), pick(L, [(p, c), (q, e2)], 2), pick(L, [(p, c2), (q, e)], 2)], [p, q]
    if kind == 'onepar' and len(ps) >= 2:
        p, q = rng.sample(ps, 2); c = rng.randrange(p); e, e2 = rng.sample(range(q), 2)
        return [pick(L, [(p, c), (q, e)], 1), pick(L, [(p, c), (q, e2)], 1), pick(L, [(p, c), (q, e)], 2), pick(L, [(p, c), (q, e2)], 2)], [p, q]
    if kind == 'ppow':
        pp = [p for p in ps if M0 % (p * p) == 0]
        if pp:
            p = rng.choice(pp); c = rng.randrange(p * p); c2 = (c + p * rng.randrange(1, p)) % (p * p)   # a = a' mod p, not mod p^2
            others = [q for q in ps if q != p]
            if others and rng.random() < .6:
                q = rng.choice(others); e, e2 = rng.sample(range(q), 2)   # crossed with a prime power
                return [pick(L, [(p * p, c), (q, e)], 1), pick(L, [(p * p, c2), (q, e2)], 1), pick(L, [(p * p, c), (q, e2)], 2), pick(L, [(p * p, c2), (q, e)], 2)], [p, q]
            return [pick(L, [(p * p, c)], 1), pick(L, [(p * p, c2)], 1), pick(L, [(p * p, c)], 2), pick(L, [(p * p, c2)], 2)], [p]
    if kind == 'cong':
        fs = divisors(L); f1 = rng.choice(fs); f2 = rng.choice(fs); a = rnd(L, 1); b = rnd(L, 2)
        return [a, (a + f1 * rng.randrange(L // f1)) % L, b, (b + f2 * rng.randrange(L // f2)) % L], []
    return [rnd(L, 1), rnd(L, 1), rnd(L, 2), rnd(L, 2)], []

def planted_tail(L, W, ps):
    """D_0 as groups: for each prime, classes of a and a' get 0..4 elements, the other nonzero classes 1 or 2 each (one residue per class)"""
    a, a2 = W[0], W[1]
    lists = []
    for p in ps:
        ka = rng.choice([0, 1, 2, 3, 3, 4]); ka2 = rng.choice([0, 1, 1, 2, 3]); mo = rng.choice([2, 2, 2, 1])
        if rng.random() < .5: ka, ka2 = ka2, ka
        lst = []
        for c in range(1, p):
            if c == a % p: k = ka
            elif c == a2 % p: k = ka2
            else: k = mo
            if k: lst.append((c, k))
        rng.shuffle(lst); lists.append(lst)
    at = []
    if len(ps) == 1:
        for (c, k) in lists[0]: at.append((pick(L, [(ps[0], c)], 0), k))
    else:
        l1, l2 = lists
        # groups for the first prime sit at 0 modulo the second, and conversely, or are matched when the sizes agree
        used2 = [False] * len(l2)
        for (c, k) in l1:
            j = next((j for j, (e, kk) in enumerate(l2) if kk == k and not used2[j]), None)
            if j is not None and rng.random() < .8:
                used2[j] = True; at.append((pick(L, [(ps[0], c), (ps[1], l2[j][0])], 0), k))
            else: at.append((pick(L, [(ps[0], c), (ps[1], 0)], 0), k))
        for j, (e, kk) in enumerate(l2):
            if not used2[j]: at.append((pick(L, [(ps[0], 0), (ps[1], e)], 0), kk))
    return at

def run_pairs():
    LS = [15, 21, 45, 63, 75, 105, 105, 165, 195, 225, 315, 315, 147, 525, 735, 1155]
    while time.time() - t0 < budget:
        L = rng.choice(LS)
        kind = rng.choice(['onres', 'parallel', 'crossed', 'crossed', 'onepar', 'ppow', 'cong', 'rand'])
        W, ps = two_pairs(L, kind)
        tk = rng.choice(['planted', 'planted', 'planted', 'rand', 'pairsq', 'classes'])
        if tk == 'planted' and ps: tail = planted_tail(L, W, ps)
        else:
            tk = tk if tk != 'planted' else 'rand'
            tail = [(3 * x, m) for x, m in inner(L // 3, rng.randrange(2, 9), tk)]
        at = [(x, 1) for x in W] + tail
        N = 1
        for _, m in at: N *= (m + 1)
        r = sum(m for _, m in at)
        ph = max(len(rf.cyclo(L)) - 1, 1)
        if N * ph > 2.5e7 or r > 40: continue
        if r <= 13 and rng.random() < .4: at = expand(at); tk += '(each sign separate)'
        else: tk += '(equal elements grouped)'
        analyze(L, at, 'pairs: layer ' + kind + ' / inner ' + tk)

def run_deep():
    LS = [27, 81, 81, 135, 135, 189, 243, 405, 405, 567, 675]
    while time.time() - t0 < budget:
        L = rng.choice(LS); M0 = m0(L); ps = primes(M0)
        depth = rng.choice([1, 2, 2, 3, 3])
        at = []; Lk = L; sc = 1; ok = True
        for lev in range(depth):
            if Lk % 3: break
            f9 = [d for d in divisors(Lk) if d % 9 == 0]; fall = divisors(Lk)
            wk = rng.choice(['both9', 'both9', 'both9', 'equal', 'one9', 'any'])
            a = rnd(Lk, 1); b = rnd(Lk, 2)
            if lev > 0 and wk == 'equal' and rng.random() < .7:
                at += [(sc * a, 2), (sc * b, 2)]
            else:
                if wk == 'both9' and f9: f1 = rng.choice(f9); f2 = rng.choice(f9)
                elif wk == 'equal': f1 = f2 = Lk
                elif wk == 'one9' and f9: f1 = rng.choice(f9); f2 = rng.choice([d for d in fall if d % 9])
                else: f1 = rng.choice(fall); f2 = rng.choice(fall)
                at += [(sc * a, 1), (sc * ((a + f1 * rng.randrange(Lk // f1)) % Lk), 1), (sc * b, 1), (sc * ((b + f2 * rng.randrange(Lk // f2)) % Lk), 1)]
            Lk //= 3; sc *= 3
        tk = rng.choice(['pairsq', 'pairsq', 'few', 'rand', 'none', 'chainrand'])
        if tk == 'pairsq' and ps:
            q = rng.choice(ps); tail = pairs_for(Lk, q, rng.random() < .3)
        elif tk == 'none': tail = []
        elif tk == 'chainrand': tail = inner(Lk, rng.randrange(4, 7), 'chain')
        else: tail = inner(Lk, rng.randrange(1, 5), 'few' if tk == 'few' else 'rand')
        at += [(sc * x, m) for x, m in tail]
        if not (at[0][1] == 1 and at[1][1] == 1 and at[2][1] == 1 and at[3][1] == 1): continue
        N = 1
        for _, m in at: N *= (m + 1)
        ph = max(len(rf.cyclo(L)) - 1, 1)
        if N * ph > 2.5e7: continue
        r = sum(m for _, m in at)
        if r <= 13 and rng.random() < .4: at = expand(at); tk += '(each sign separate)'
        analyze(L, at, 'deep: depth %d / tail %s' % (depth, tk))

if mode == 'lemma': run_lemma()
elif mode == 'pairs': run_pairs()
elif mode == 'deep': run_deep()
print('mode', mode, 'seed', seed, 'seconds', round(time.time() - t0, 1))
print('FAILS', len(FAILS))
for f in FAILS[:20]: print('  ', f)
for k in sorted(C): print(k, C[k])
