"""Lemma C2: q, r distinct primes, q || d, r || d.  Then
      P( v_d exists, and v_d is not the value at d/q, and not the value at d/r ) <= 2^-(q+r-4).
usage: test_c2.py graph            the counting inequality behind it, over occupancy patterns
       test_c2.py exh p q rmax     every decoration without zeros of at most rmax elements on Z_pq
       test_c2.py rand seed        random and shaped decorations on moduli with two, three and four primes
"""
import sys, itertools, random
from fractions import Fraction
import numpy as np
from kval import redmat, signs, values, divisors

def components(q, r, occ):
    """occ: set of (s,t) != (0,0) occupied.  Graph on rows 0..q-1 and columns q..q+r-1, edges = unoccupied (s,t) != (0,0)."""
    par = list(range(q + r))
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    for s in range(q):
        for t in range(r):
            if (s, t) != (0, 0) and (s, t) not in occ:
                a, b = find(s), find(q + t)
                if a != b: par[a] = b
    roots_r = {find(s) for s in range(q)}; roots_c = {find(q + t) for t in range(r)}
    return len(roots_r | roots_c), len(roots_r), len(roots_c)

def graph(q, r, sample=None, seed=0):
    cells = [(s, t) for s in range(q) for t in range(r) if (s, t) != (0, 0)]
    n = len(cells); rnd = random.Random(seed)
    it = range(2 ** n) if sample is None else (rnd.getrandbits(n) for _ in range(sample))
    tested = 0; relevant = 0; least = None; eq = 0
    for mask in it:
        occ = {cells[i] for i in range(n) if (mask >> i) & 1}
        m, a, b = components(q, r, occ); tested += 1
        if a >= 2 and b >= 2:
            relevant += 1; e = len(occ) - m + 1
            assert e >= q + r - 4, (q, r, sorted(occ))
            if e == q + r - 4: eq += 1
            least = e if least is None else min(least, e)
    print(f"grid {q} x {r}: {tested} occupancy patterns{'' if sample is None else ' (random)'}, {relevant} with rows in two components and columns in two; "
          f"least |O| - m + 1 = {least} (claimed >= {q + r - 4}), equality {eq} times", flush=True)

def exh(p, q, r, batch=4000):
    L = p * q; E = signs(r); n2 = E.shape[1]
    Rs = {d: redmat(L, d) for d in (1, p, q, L)}
    it = itertools.combinations_with_replacement(range(1, L), r)
    bound = n2 // 2 ** (p + q - 4) if n2 >= 2 ** (p + q - 4) else Fraction(n2, 2 ** (p + q - 4))
    tot = 0; mx = 0; arg = None; pos = 0; eq = 0
    while True:
        chunk = list(itertools.islice(it, batch))
        if not chunk: break
        XS = np.array(chunk, dtype=np.int64); nb = len(chunk); okv = {}
        for d in (p, q, L):
            W = Rs[d][:, XS] @ E
            okv[d] = (~np.any(W[1:] != 0, axis=0), -W[0])
        A = okv[L][0] & ~(okv[p][0] & (okv[p][1] == okv[L][1])) & ~(okv[q][0] & (okv[q][1] == okv[L][1]))
        c = A.sum(axis=1); tot += nb; pos += int((c > 0).sum()); eq += int((c == bound).sum())
        assert c.max() <= bound, ("Lemma C2 fails", chunk[int(c.argmax())])
        j = int(c.argmax())
        if c[j] > mx: mx = int(c[j]); arg = chunk[j]
    print(f"Z_{L}, r = {r}: {tot} decorations, event possible in {pos}, largest share {Fraction(mx, n2)} at {arg}; bound {Fraction(1, 2 ** (p + q - 4))}, attained {eq} times", flush=True)

def prime_exps(n):
    out = {}; x = n; p = 3
    while x > 1:
        while x % p == 0: out[p] = out.get(p, 0) + 1; x //= p
        p += 2
    return out

cnt = dict(dec=0, cases=0, pos=0, eq=0)
def one(L, D):
    ds, ok, val = values(L, D); n2 = ok[0].shape[0]; cnt['dec'] += 1
    for i, d in enumerate(ds):
        ex = prime_exps(d); ones = [p for p, e in ex.items() if e == 1]
        for q, r in itertools.combinations(ones, 2):
            iq = ds.index(d // q); ir = ds.index(d // r)
            A = ok[i] & ~(ok[iq] & (val[iq] == val[i])) & ~(ok[ir] & (val[ir] == val[i]))
            c = int(A.sum()); cnt['cases'] += 1; cnt['pos'] += c > 0
            assert Fraction(c, n2) <= Fraction(1, 2 ** (q + r - 4)), ("Lemma C2 fails", L, D, d, q, r)
            cnt['eq'] += Fraction(c, n2) == Fraction(1, 2 ** (q + r - 4))

if __name__ == '__main__':
    if sys.argv[1] == 'graph':
        graph(3, 5); graph(3, 7); graph(5, 7, sample=300000, seed=1); graph(5, 11, sample=100000, seed=2); graph(7, 11, sample=50000, seed=3)
    elif sys.argv[1] == 'exh':
        p, q, rmax = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        for r in range(1, rmax + 1): exh(p, q, r)
    elif sys.argv[1] == 'rand':
        rnd = random.Random(int(sys.argv[2]))
        shaped = [(105, [35, 70, 21, 42, 63, 84, 15, 30, 45, 60, 75, 90]), (105, [1, 1, 2, 2, 4, 4, 8, 8, 16, 16, 32, 32]),
                  (315, [35, 70, 105, 210, 63, 126, 189, 252, 45, 90, 135, 180, 225, 270]), (165, [55, 110, 33, 66, 99, 132, 15, 30, 45, 60, 75]),
                  (45, [1, 1, 2, 2, 3, 3, 6, 6, 9, 18, 27]), (75, [3, 6, 9, 12, 25, 50, 15, 30, 45, 60, 1]), (105, [2, 3, 6, 7, 9, 15, 30, 45, 60, 75, 90]),
                  (1155, [385, 770, 231, 462, 693, 924, 165, 330, 495, 660, 825, 990]), (315, [1, 2, 4, 5, 12, 13, 15, 30, 45, 60, 75, 90])]
        for L, D in shaped: one(L, D)
        for L in (15, 21, 35, 105, 165, 315, 45, 75, 1155, 525):
            for _ in range(60 if L < 400 else 12):
                r = rnd.randint(5, 11); s = rnd.random()
                if s < 0.35: D = [rnd.randrange(L) for _ in range(r)]
                elif s < 0.7:
                    pool = [rnd.randrange(L) for _ in range(rnd.randint(2, 5))]; D = [rnd.choice(pool) for _ in range(r)]
                else:           # near a product: each element is 0 modulo all primes of L but one, with one or two exceptions
                    ps = list(prime_exps(L).items()); D = []
                    for _ in range(r - 1):
                        p, e = rnd.choice(ps); D.append((L // p ** e) * rnd.randrange(1, p ** e) % L)
                    D.append(rnd.randrange(L)); c = rnd.choice(D)
                    if rnd.random() < 0.5: D = [(b - c) % L for b in D]     # move the origin to an element
                one(L, D)
        print("random and shaped:", cnt, "NO FAILURE")

# ---- mode "near": decorations built so that the event of Lemma C2 is possible (class sums of the form a_s + b_t)
def near(seed, per=150):
    rnd = random.Random(seed); c = dict(dec=0, pos=0, eq=0, largest={})
    for q, r, third in ((3, 5, 1), (3, 7, 1), (5, 7, 1), (3, 11, 1), (3, 5, 7), (5, 7, 3), (3, 7, 5), (3, 5, 9)):
        L = q * r * third; d = L
        cells = {}
        for b in range(L): cells.setdefault((b % q, b % r), []).append(b)
        done = 0; tries = 0
        while done < per and tries < 20000:
            tries += 1
            a = [rnd.choice((0, 0, 0, 1, -1)) for _ in range(q)]; bb = [rnd.choice((0, 0, 0, 1, -1)) for _ in range(r)]
            D = []
            for s in range(q):
                for t in range(r):
                    if (s, t) == (0, 0): continue
                    n = abs(a[s] + bb[t])
                    if rnd.random() < 0.06: n += 2
                    if third > 1 and n: D += [cells[(s, t)][0]] * n if rnd.random() < 0.7 else [rnd.choice(cells[(s, t)]) for _ in range(n)]
                    else: D += [cells[(s, t)][0]] * n
            if not 4 <= len(D) <= 14: continue
            ds, ok, val = values(L, D); n2 = ok[0].shape[0]
            i = ds.index(d); iq = ds.index(d // q); ir = ds.index(d // r)
            A = ok[i] & ~(ok[iq] & (val[iq] == val[i])) & ~(ok[ir] & (val[ir] == val[i]))
            sh = Fraction(int(A.sum()), n2); bd = Fraction(1, 2 ** (q + r - 4))
            assert sh <= bd, ("Lemma C2 fails", L, D, q, r)
            c['dec'] += 1; c['pos'] += sh > 0; c['eq'] += sh == bd; done += 1
            c['largest'][(q, r, third)] = max(c['largest'].get((q, r, third), Fraction(0)), sh)
    print("near:", {k: v for k, v in c.items() if k != 'largest'})
    for k, v in c['largest'].items(): print(f"   q, r = {k[0]}, {k[1]} on Z_{k[0]*k[1]*k[2]}: largest share {v}, bound {Fraction(1, 2 ** (k[0] + k[1] - 4))}")
    print("NO FAILURE")
if __name__ == '__main__' and sys.argv[1] == 'near':
    near(int(sys.argv[2]))

# ---- mode "near3": a two-prime decoration with class sums of the form a_s + b_t, times a third factor (singles, pairs or
# a chain on Z_w or Z_9), all divisors and all pairs of primes of exponent one tested through one()
def near3(seed, per=40):
    rnd = random.Random(seed)
    for q, r, w, D2 in ((3, 5, 7, [1, 2, 3, 4, 5, 6]), (3, 7, 5, [1, 2, 3, 4]), (5, 7, 3, [1, 2]), (5, 7, 3, [1, 1, 2, 2]), (3, 5, 9, [1, 1, 2, 2, 3, 6]),
                        (3, 5, 9, [3, 6]), (3, 5, 7, [1, 1, 2, 3, 4, 5, 6]), (3, 7, 25, [5, 10, 15, 20])):
        L1 = q * r; L = L1 * w; done = 0; tries = 0
        while done < per and tries < 20000:
            tries += 1
            a = [rnd.choice((0, 0, 0, 1, -1)) for _ in range(q)]; bb = [rnd.choice((0, 0, 0, 1, -1)) for _ in range(r)]
            D1 = []
            for b in range(1, L1):
                D1 += [b] * abs(a[b % q] + bb[b % r])
            if not 4 <= len(D1) <= 14 - len(D2): continue
            D = [(w * b) % L for b in D1] + [(L1 * b) % L for b in D2]
            one(L, D); done += 1
    print("near3:", cnt, "NO FAILURE")
if __name__ == '__main__' and sys.argv[1] == 'near3':
    near3(int(sys.argv[2]))
