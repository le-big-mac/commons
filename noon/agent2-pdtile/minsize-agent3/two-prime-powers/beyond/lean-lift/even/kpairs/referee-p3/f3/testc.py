# The count behind Theorem 2 (c), signing by signing:
#   #V_same(D) - #A  <=  #{values = r (mod 2) at the powers 3^i, i >= 1, other than v_1}  +  #{d = 3^i m, i >= 1, m > 1, 3 not| m : v_d new at d, v_d = r (mod 2)}
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p3/f3')
from rf import *
seed = int(sys.argv[1]); budget = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
CC = Counter(); bad = []
def m0(L):
    while L % 3 == 0: L //= 3
    return L
def cl(L, t, k, kind):
    out = []
    if kind == 'few':
        base = [3 * rng.randrange(L // 3) + t for _ in range(2)]; return [rng.choice(base) for _ in range(k)]
    while len(out) < k:
        x = 3 * rng.randrange(L // 3) + t
        if kind == 'cong9' and L % 9 == 0 and len(out) + 2 <= k:
            f = rng.choice([d for d in divisors(L) if d % 9 == 0]); out += [x, (x + f * rng.randrange(L // f)) % L]
        elif kind == 'triple' and L % 9 == 0 and len(out) + 3 <= k: out += [x, (x + L // 3) % L, (x + 2 * L // 3) % L]
        else: out.append(x)
    return out
def inn(Lp, k):
    if k <= 0: return []
    kind = rng.choice(['rand', 'few', 'chain', 'pairsq'])
    if kind == 'few':
        base = [rng.randrange(Lp) for _ in range(2)]; return [rng.choice(base) for _ in range(k)]
    if kind == 'chain' and Lp % 3 == 0 and k >= 4:
        a = 3 * rng.randrange(Lp // 3) + 1; b = 3 * rng.randrange(Lp // 3) + 2
        f1 = rng.choice([d for d in divisors(Lp) if d % 3 == 0]); f2 = rng.choice([d for d in divisors(Lp) if d % 3 == 0])
        return [a, (a + f1 * rng.randrange(Lp // f1)) % Lp, b, (b + f2 * rng.randrange(Lp // f2)) % Lp] + [3 * x for x in inn(Lp // 3, k - 4)]
    M0 = m0(Lp)
    if kind == 'pairsq' and M0 > 1:
        q = rng.choice(primes(M0)); out = []
        for c in range(1, q):
            x = rng.choice([x for x in range(Lp) if x % q == c]); out += [x, x]
        return out[:k]
    return [rng.randrange(Lp) for _ in range(k)]
while time.time() - t0 < budget:
    L = rng.choice([9, 15, 27, 45, 63, 81, 105, 135, 189, 225, 243, 315, 405])
    n1 = rng.choice([0, 2, 2, 3, 4, 4, 6, 8]); n2 = rng.choice([0, 2, 2, 3, 4, 4, 6, 8])
    if n1 + n2 > 10: continue
    kind = rng.choice(['rand', 'few', 'cong9', 'triple'])
    D = cl(L, 1, n1, kind) + cl(L, 2, n2, kind) + [3 * x for x in inn(L // 3, rng.randrange(0, 12 - n1 - n2))]
    r = len(D)
    if r == 0 or r > 12: continue
    S, w = signspace(tuple([1] * r)); N = len(S); M0 = m0(L)
    ev = evalat(S, D, [1] * r, L); divs = divisors(L)
    sp = {d: ev[d][0] & par(ev[d][1], r) for d in divs}; val = {d: ev[d][1] for d in divs}
    nV = ndistinct([(sp[d], val[d]) for d in divs], N)
    nA = ndistinct([(sp[d], val[d]) for d in divs if d % 3], N)
    pw = [d for d in divs if d > 1 and m0(d) == 1]
    Npow = ndistinct([(sp[d] & (val[d] != val[1]), val[d]) for d in pw], N)
    Nnew = np.zeros(N, dtype=np.int64); NB = np.zeros(N, dtype=np.int64)
    for d in divs:
        if d % 3 == 0 and m0(d) > 1:
            m = sp[d].copy()
            for p in primes(d): m &= ~(ev[d // p][0] & (val[d // p] == val[d]))
            Nnew += m
            if d % 9 == 0: NB += m
    ok = bool(np.all(nV - nA <= Npow + Nnew))
    CC['dec'] += 1; CC['signings'] += N; CC['L=%d' % L] += 1; CC['(n1,n2)=(%d,%d)' % (n1, n2)] += 1; CC['layer ' + kind] += 1
    CC['equality at every signing'] += bool(np.all(nV - nA == Npow + Nnew))
    CC['dec with a new value at a divisor 9|d, not a power of 3'] += bool(np.any(NB > 0))
    CC['dec with a value at a power of 3 beyond 3 (other than v_1, v_3)'] += bool(np.any(Npow > 1) or any(np.any(sp[d] & (val[d] != val[1]) & ~(sp[3] & (val[3] == val[d]))) for d in pw if d > 3))
    if not ok:
        CC['FAIL'] += 1; bad.append((L, D)); print('FAIL', L, D, flush=True)
print('count behind Theorem 2 (c): seed', seed, 'seconds', round(time.time() - t0, 1), 'failures', len(bad))
for k in sorted(CC, key=lambda k: (len(k), k)): print(k, CC[k])
