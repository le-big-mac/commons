# Point 6: a search of a kind the section did not make: twenty-four elements that are NOT all pairs, with the tree of
# the powers of 3 held (the residues modulo 243 of the table's multiset stay as they are, element by element) and the
# class sizes modulo 5 and modulo 7 held; a move exchanges, between two elements, the residue modulo 5, or the residue
# modulo 7, or both.  Every count is exact (cyc_count.py), on Z_8505 (the table's multiset has 3205812 there).
#   nonpairs24.py d1                 every single exchange from the record (elements of different pairs)
#   nonpairs24.py walk SEED SECONDS MAXBROKEN T   a walk by such exchanges, at most MAXBROKEN pairs broken, temperature T
import sys, json, math, random, time
import cyc_count as cc
rec = json.load(open("/home/agent3/lean/lift-check/even/twenty-four/final24.json"))
N = 8505
P = [b % N for b in rec["24"]["pairs"]]
def crt(r243, r5, r7):
    for x in range(r243, N, 243):
        if x % 5 == r5 and x % 7 == r7:
            return x
base = [(b % 243, b % 5, b % 7) for b in P for _ in (0, 1)]       # 24 elements
def count(el):
    xs = [crt(*e) for e in el]
    residues, mu = cc.from_elements(xs, N)
    first, *_ = cc.count(N, residues, mu, verbose=False)
    return sum(first.values()), first, sorted(xs)
def broken(el):
    c = {}
    for e in el: c[e] = c.get(e, 0) + 1
    return sum(1 for v in c.values() if v % 2)
def exchange(el, i, j, kind):
    a, b = list(el[i]), list(el[j])
    if kind in (5, 35): a[1], b[1] = b[1], a[1]
    if kind in (7, 35): a[2], b[2] = b[2], a[2]
    new = list(el); new[i] = tuple(a); new[j] = tuple(b)
    return new
if sys.argv[1] == "d1":
    c0, f0, xs0 = count(base)
    print(f"START {c0} on Z_{N}: {xs0}", flush=True)
    res = []
    for pi in range(12):
        for pj in range(pi + 1, 12):
            for kind in (5, 7, 35):
                new = exchange(base, 2 * pi, 2 * pj, kind)
                if sorted(new) == sorted(base): continue
                c, f, xs = count(new)
                res.append((c, pi, pj, kind, xs))
    res.sort(reverse=True)
    print(f"D1 single exchanges counted: {len(res)}; larger than the start: {sum(1 for r in res if r[0] > c0)}; equal: {sum(1 for r in res if r[0] == c0)}")
    for c, pi, pj, kind, xs in res[:12]:
        print(f"   {c} ({c - c0:+d}): pairs {pi} and {pj} exchange the residue modulo {kind}: {xs}")
    print(f"   the smallest: {res[-1][0]} ({res[-1][0] - c0:+d})")
else:
    seed = int(sys.argv[2]); secs = float(sys.argv[3]); maxb = int(sys.argv[4]); T = float(sys.argv[5])
    rng = random.Random(seed); t0 = time.time()
    cur = list(base); ccur, _, xs = count(cur); best = ccur; nb_best = None; made = 0; seen_best = 0
    c0 = ccur
    print(f"START {ccur}", flush=True)
    while time.time() - t0 < secs:
        i, j = rng.sample(range(24), 2)
        kind = rng.choice((5, 7, 35))
        new = exchange(cur, i, j, kind)
        if sorted(new) == sorted(cur) or broken(new) > 2 * maxb: continue
        c, f, xs = count(new); made += 1
        if broken(new) > 0 and c >= c0:
            print(f"NOTPAIRS AT LEAST THE START: {c} ({c - c0:+d}) with {broken(new)} single values: {xs}", flush=True)
        if c > best:
            best = c; print(f"BEST {c} at {time.time() - t0:.0f} s, single values {broken(new)}: {xs}", flush=True)
        if c >= ccur or rng.random() < math.exp((c - ccur) / T):
            cur, ccur = new, c
    print(f"END seed {seed}: counts made {made}; largest count met {best} (start {c0}); last state {ccur} with {broken(cur)} single values", flush=True)
