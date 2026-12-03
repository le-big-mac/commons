# fam.py -- referee's exact counts on multisets of 10 to 20 elements: |N'| against NP*(m), n_d against the term of its pattern.
import sys, time, random, json
from fractions import Fraction as Fr
from math import comb
from mycount import *

T = Terms('mynum-10-200.json')
rnd = random.Random(20261202)
stats = {}      # kind -> [cases with n_d > 0, largest ratio, where]
viol = []       # anything above a term
npmax = {}      # m -> (largest N'/NP*, multiset)
seen = set()
nms = 0; nwith = 0
other = {"not_live_but_nd>0": 0, "NSB fails but bad at p^a": 0, "(d) exceeded": 0, "k<G": 0, "m<2(k-1)+P": 0, "pattern not in list": 0}

def evaluate(n, ms, tag):
    """ms: dict residue -> multiplicity.  Returns the largest ratio n_d/term over the divisors with composite pattern or rank >= 2."""
    global nms, nwith
    res = sorted(ms); mu = [ms[b] for b in res]; m = sum(mu)
    key = (n, tuple(res), tuple(mu))
    if key in seen: return None
    seen.add(key)
    st = 1
    for x in mu: st *= (x + 1)
    if st > 2 ** 21 or m % 2 or m < 10 or m > 20: return None
    Np, out = counts(n, res, mu)
    nms += 1
    if Np: nwith += 1
    q = Fr(Np, T.np_star(m))
    if q > npmax.get(m, (Fr(0), None))[0]: npmax[m] = (q, (n, res, mu, Np))
    if q > 1: viol.append(("N' above NP*", n, res, mu, Np))
    L = n
    while L % 3 == 0: L //= 3
    best = Fr(0)
    for d in divisors(L):
        if d == 1: continue
        bad, nd = out[d]
        info = structure(n, res, mu, d)
        if not info["fully_live"]:
            if nd: other["not_live_but_nd>0"] += 1; viol.append(("n_d > 0 at a d not fully live", n, res, mu, d, nd))
            continue
        for p, a in factor(d).items():
            if not info["NSB"][p] and out[p ** a][0] != 0:
                other["NSB fails but bad at p^a"] += 1; viol.append(("NSB fails, bad at p^a", n, res, mu, p ** a))
        if nd == 0: continue
        if info["k"] < info["G"]: other["k<G"] += 1
        if m < 2 * (info["k"] - 1) + info["P"]: other["m<2(k-1)+P"] += 1
        if Fr(nd) > Fr(2 ** (m - 1), 2 ** (info["N"] - 2)): other["(d) exceeded"] += 1; viol.append(("(d) exceeded", n, res, mu, d, nd))
        t = T.term(m, info)
        if t is None:
            other["pattern not in list"] += 1; viol.append(("pattern not in the list", n, res, mu, d, nd, info["ranks"])); continue
        name, num, den = t
        r = Fr(nd * den, num) if num else Fr(10 ** 9)
        kind = name + (" k=%d" % info["k"] if len(info["ranks"]) > 1 else "")
        s = stats.setdefault(kind, [0, Fr(0), None])
        s[0] += 1
        if r > s[1]: s[1] = r; s[2] = (m, n, res, mu, d, nd, tag)
        if r > 1: viol.append(("n_d above its term", kind, n, res, mu, d, nd, float(r)))
        if len(info["ranks"]) > 1 or max(info["ranks"].values()) > 1:
            if r > best: best = r
    return best

def partitions(m, k, mx=None):
    if mx is None: mx = m
    if k == 0:
        if m == 0: yield ()
        return
    for a in range(min(m, mx), -1, -1):
        if a * k < m: break
        for rest in partitions(m - a, k - 1, a): yield (a,) + rest

t0 = time.time()
def left(budget, tstart): return time.time() - tstart < budget

# 1. modulus 5 and modulus 7: every list of class sizes (up to the order of the classes), m = 10..20
for p in (5, 7):
    c = 0
    for m in range(10, 22, 2):
        for part in partitions(m, p):
            ms = {i: a for i, a in enumerate(part) if a > 0}
            if evaluate(p, ms, "all lists mod %d" % p) is not None: c += 1
    print("modulus %d: every list of class sizes, m = 10..20: %d multisets, t = %.0f s" % (p, c, time.time() - t0), flush=True)

# relation generator for g = p*q: a_(i,x) = f_i + g_x, multiplicity |a|
def relation_places(p, q, maxsum):
    for _ in range(200):
        f = [0] * p; g = [0] * q
        for i in rnd.sample(range(p), rnd.choice([1, 1, 1, 2, 2, 3])): f[i] = rnd.choice([1, -1, 1, 2])
        for x in rnd.sample(range(q), rnd.choice([1, 1, 1, 2, 2, 3])): g[x] = -rnd.choice([1, 1, -1, 2]) * (1 if rnd.random() < 0.8 else -1)
        pl = {}
        for i in range(p):
            for x in range(q):
                a = f[i] + g[x]
                if a: pl[(i, x)] = abs(a)
        if 0 < sum(pl.values()) <= maxsum: return pl
    return None

def crt(i, x, p, q):
    for y in range(p * q):
        if y % p == i and y % q == x: return y

def add_extras(ms, n, m, style):
    cur = sum(ms.values())
    while cur < m:
        if style == "pairs" and m - cur >= 2:
            b = rnd.choice(sorted(ms)) if rnd.random() < 0.6 else rnd.randrange(n)
            ms[b] = ms.get(b, 0) + 2; cur += 2
        else:
            b = rnd.choice(sorted(ms)) if rnd.random() < 0.5 else rnd.randrange(n)
            ms[b] = ms.get(b, 0) + 1; cur += 1
    return ms

def perturb(ms, n):
    ms = dict(ms)
    b = rnd.choice(sorted(ms)); ms[b] -= 1
    if ms[b] == 0: del ms[b]
    b2 = rnd.choice(sorted(ms)) if (ms and rnd.random() < 0.5) else rnd.randrange(n)
    ms[b2] = ms.get(b2, 0) + 1
    return ms

pool = []   # (ratio, n, ms) for the climb
def run_family(name, gen, budget):
    ts = time.time(); c = 0
    while left(budget, ts):
        x = gen()
        if x is None: continue
        n, ms = x
        r = evaluate(n, ms, name)
        if r is None: continue
        c += 1
        if r > 0: pool.append((r, n, ms))
        if rnd.random() < 0.3:
            ms2 = perturb(ms, n); r2 = evaluate(n, ms2, name + " perturbed")
            if r2 is not None:
                c += 1
                if r2 > 0: pool.append((r2, n, ms2))
    print("family %s: %d multisets, t = %.0f s" % (name, c, time.time() - t0), flush=True)

def gen_two(p, q):
    def g():
        m = rnd.choice([10, 12, 14, 16, 18, 20])
        pl = relation_places(p, q, m)
        if pl is None: return None
        ms = {}
        for (i, x), a in pl.items(): ms[crt(i, x, p, q)] = a
        if rnd.random() < 0.3 and 2 * sum(ms.values()) <= m: ms = {b: 2 * a for b, a in ms.items()}
        sh = rnd.randrange(p * q)
        ms = {(b + sh) % (p * q): a for b, a in ms.items()}
        return p * q, add_extras(ms, p * q, m, rnd.choice(["pairs", "pairs", "any"]))
    return g

def gen_lift(p, q, P2):
    """modulus p^2*q (P2 = p) or p*q^2 (P2 = q): cells modulo P2, each a pair/quad at one residue or a relation pattern of pq."""
    def g():
        n = p * q * P2; m = rnd.choice([12, 14, 16, 18, 20])
        k = rnd.choice([1, 2, 2, 3, 5]) if P2 == 5 else rnd.choice([1, 2, 2, 3, 7])
        cells = rnd.sample(range(P2), min(k, P2)); ms = {}
        budget = m - 2 * (len(cells) - 1)
        pl = relation_places(p, q, budget)
        if pl is None: return None
        for (i, x), a in pl.items():
            y = crt(i, x, p, q); ms[(cells[0] + P2 * y) % n] = a
        for c in cells[1:]:
            y = rnd.randrange(p * q); ms[(c + P2 * y) % n] = 2
        return n, add_extras(ms, n, m, "pairs")
    return g

def gen25():
    m = rnd.choice([10, 12, 14, 16, 18, 20]); ms = {}
    k = rnd.choice([1, 2, 2, 3, 4, 5, 5, 5]); cells = rnd.sample(range(5), k)
    for c in cells:
        ty = rnd.choice(["odd5", "odd5", "even5", "pair", "pair", "quad", "two", "rand"])
        if ty == "odd5":
            for t in range(5): ms[c + 5 * t] = rnd.choice([1, 1, 1, 3])
        elif ty == "even5":
            for t in range(5): ms[c + 5 * t] = rnd.choice([2, 2, 2, 4])
        elif ty == "pair": ms[c + 5 * rnd.randrange(5)] = 2
        elif ty == "quad": ms[c + 5 * rnd.randrange(5)] = 4
        elif ty == "two":
            for t in rnd.sample(range(5), 2): ms[c + 5 * t] = 2
        else:
            for t in rnd.sample(range(5), rnd.randrange(1, 5)): ms[c + 5 * t] = rnd.choice([1, 2, 3])
    if sum(ms.values()) > m: return None
    return 25, add_extras(ms, 25, m, rnd.choice(["pairs", "any"]))

def gen49():
    m = rnd.choice([14, 16, 18, 20]); ms = {}
    k = rnd.choice([1, 2, 2, 3]); cells = rnd.sample(range(7), k)
    for c in cells:
        ty = rnd.choice(["odd7", "odd7", "pair", "pair", "quad"])
        if ty == "odd7":
            for t in range(7): ms[c + 7 * t] = 1
        elif ty == "pair": ms[c + 7 * rnd.randrange(7)] = 2
        else: ms[c + 7 * rnd.randrange(7)] = 4
    if sum(ms.values()) > m: return None
    return 49, add_extras(ms, 49, m, rnd.choice(["pairs", "any"]))

def gen_random(n):
    def g():
        m = rnd.choice([10, 12, 14, 16]); ms = {}
        R = rnd.randrange(4, 12)
        base = [rnd.randrange(n) for _ in range(R)]
        for _ in range(m):
            b = rnd.choice(base); ms[b] = ms.get(b, 0) + 1
        return n, ms
    return g

def gen_ns(p, q):
    """relation patterns on Z_pq whose classes modulo p all hold even numbers (NSB(p,1) holds), filled with pairs."""
    def g():
        m = rnd.choice([12, 14, 16, 18, 20, 20, 20])
        for _ in range(3000):
            f = [0] * p; gg = [0] * q
            for i in rnd.sample(range(p), rnd.choice([1, 1, 2, 2, 3, 4])): f[i] = rnd.choice([1, -1, 2, -2, 2])
            for x in rnd.sample(range(q), rnd.choice([1, 2, 2, 3])): gg[x] = rnd.choice([1, -1, 2, -2])
            pl = {}
            for i in range(p):
                for x in range(q):
                    a = f[i] + gg[x]
                    if a: pl[(i, x)] = abs(a)
            tot = sum(pl.values())
            if not (0 < tot <= m): continue
            if any(sum(a for (i, x), a in pl.items() if i == i0) % 2 for i0 in range(p)): continue
            ms = {crt(i, x, p, q): a for (i, x), a in pl.items()}
            cur = tot
            while cur < m:
                b = rnd.choice(sorted(ms)) if rnd.random() < 0.7 else rnd.randrange(p * q)
                ms[b] = ms.get(b, 0) + 2; cur += 2
            return p * q, ms
        return None
    return g

B = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0     # scale of the time budgets
run_family("Z_25 cells", gen25, 50 * B)
run_family("Z_49 cells", gen49, 15 * B)
run_family("Z_35 relations", gen_two(5, 7), 80 * B)
run_family("Z_35, classes modulo 5 even", gen_ns(5, 7), 40 * B)
run_family("Z_55, classes modulo 5 even", gen_ns(5, 11), 15 * B)
run_family("Z_55 relations", gen_two(5, 11), 30 * B)
run_family("Z_65 relations", gen_two(5, 13), 25 * B)
run_family("Z_77 relations", gen_two(7, 11), 25 * B)
run_family("Z_175 cells with relations", gen_lift(5, 7, 5), 45 * B)
run_family("Z_245 cells with relations", gen_lift(5, 7, 7), 30 * B)
run_family("Z_275 cells with relations", gen_lift(5, 11, 5), 20 * B)
for n in (25, 35, 175):
    run_family("random on Z_%d" % n, gen_random(n), 10 * B)

# the climb: single moves from the cases with the largest ratio at a composite pattern or a rank >= 2
pool.sort(key=lambda z: -z[0])
starts = []; seenst = set()
for r, n, ms in pool:
    key = (n, tuple(sorted(ms.items())))
    if key in seenst: continue
    seenst.add(key); starts.append((r, n, ms))
    if len(starts) >= 40: break
ts = time.time(); steps = 0; ups = 0
while left(150 * B, ts) and starts:
    r, n, ms = rnd.choice(starts)
    cur = r; curms = ms
    for _ in range(30):
        ms2 = perturb(curms, n)
        if rnd.random() < 0.3: ms2 = perturb(ms2, n)
        r2 = evaluate(n, ms2, "climb")
        steps += 1
        if r2 is not None and r2 >= cur:
            if r2 > cur: ups += 1
            cur = r2; curms = ms2
        if not left(150 * B, ts): break
    if cur > r: starts.append((cur, n, curms))
print("climb: %d steps, %d improvements, t = %.0f s" % (steps, ups, time.time() - t0), flush=True)

print()
print("multisets counted:", nms, " with N' not empty:", nwith)
print("other checks (number of failures):", other)
print("anything above a term or above NP*:", len(viol))
for v in viol[:20]: print("   ", v)
print("kind of term | divisors with n_d > 0 | largest n_d/term | where (m, n, residues, multiplicities, d, n_d, family)")
for kind in sorted(stats):
    c, r, w = stats[kind]
    print("%s | %d | %.4f | %s" % (kind, c, float(r), w))
print("largest |N'|/NP*(m):")
for m in sorted(npmax):
    q, w = npmax[m]
    print("  m=%d: %.4f  N'=%d NP*=%d  at n=%d residues %s multiplicities %s" % (m, float(q), w[3], T.np_star(m), w[0], w[1], w[2]))
print("total time %.0f s" % (time.time() - t0))
