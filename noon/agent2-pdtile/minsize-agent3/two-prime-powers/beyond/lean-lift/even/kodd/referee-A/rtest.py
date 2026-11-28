# Referee A: tests of sections 1, 2 (Lemma Q as a statement), 3 (Corollary Y), 5 (Lemmas T, X, Proposition S), 6 (shapes).
# usage: rtest.py MODE SEED SECONDS
import sys, time, random, itertools, math
import numpy as np
from fractions import Fraction as Fr
from rlib import *
BOUND = {"N": Fr("0.163462"), "S11": Fr("0.661843"), "S1n": Fr("0.624608"), "OO": Fr("0.656564"), "M0": Fr("0.636638"),
         "M2": Fr("0.482953"), "E0": Fr("0.538508"), "EE": Fr("0.413508")}
stat = {}; best = {}; fails = []
def cnt(k, n=1): stat[k] = stat.get(k, 0) + n
def fail(msg, L, D):
    fails.append((msg, L, list(D))); print("FAILURE:", msg, "L =", L, "D =", list(D), flush=True)
def reduce3(L, D):
    while L % 3 == 0 and all(b % 3 == 0 for b in D):
        L //= 3; D = [(b // 3) % L for b in D]
    return L, D
def shape(L, D):
    if L % 3: return "N"
    n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
    a, b = min(n1, n2), max(n1, n2)
    if a == 1 and b == 1: return "S11"
    if a == 1 and b % 2 == 1: return "S1n"
    if a % 2 == 1 and b % 2 == 1: return "OO"
    if a == 0 and b % 2 == 1: return "M0"
    if a == 0: return "E0"
    if a % 2 == 0 and b % 2 == 0: return "EE"
    return "M2"
def omega_bound_two(k, p, q): return Fr(1, 2**(max(k, 2) - 1)) * f(p) * f(q)
def check(L, D, do_s11=True):
    L, D = reduce3(L, list(D)); r = len(D)
    if r > 22: return
    S = signmat(r); n = 1 << r
    vals = values(L, D, S); Ks, Ko = counts(vals, r)
    sh = shape(L, D); cnt("decorations"); cnt("shape " + sh)
    if Ko >= BOUND[sh]: fail(f"shape bound {sh}: K_other = {Ko}", L, D)
    if sh not in best or Ko > best[sh][0]: best[sh] = (Ko, L, list(D))
    other = {d: (vals[d] != NOV) & ((vals[d] - r) % 2 != 0) for d in vals}
    # (1.1): prime parts + composite new values
    rhs = Fr(0)
    for p in primes_of(L):
        pv = {d: vals[d] for d in vals if d == 1 or primes_of(d) == (p,)}
        op = counts(pv, r)[1]; rhs += op
        if p >= 5:
            cnt("[Q] prime parts p>=5")
            if op > f(p): fail(f"Lemma Q: p = {p}, K_other of the part = {op}", L, D)
            if op == f(p): cnt("[Q] equality")
    pats = {}
    for d in divisors(L):
        if d == 1: continue
        nw = new_at(vals, d); pn = Fr(int(nw.sum()), n); pno = Fr(int((nw & other[d]).sum()), n)
        k = cells(L, D, d); pr = primes_of(d)
        fl = fully_live(L, D, d)
        if fl:
            pat = pattern(L, D, d)
            if pat is None: fail(f"fully live d = {d} without a pattern", L, D)
            else:
                if pat in pats: fail(f"(T6): d = {d} and {pats[pat]} have the pattern {pat}", L, D)
                pats[pat] = d
                if k < G_of(pat): fail(f"(T5): d = {d}, k = {k} < G = {G_of(pat)}", L, D)
        cnt("[C] pairs (decoration, d > 1)")
        if pn > 0:
            cnt("[C] with a new value")
            if not fl: fail(f"new value at d = {d} that is not fully live", L, D)
            wC = Fr(1, 2**(k - 1)) * math.prod(f(p) for p in pr)
            if pn > wC: fail(f"Lemma C at d = {d}: {pn} > {wC}", L, D)
        if len(pr) >= 2:
            rhs += pno
            if len(pr) == 2:
                cnt("[Y] pairs (decoration, d with two primes)")
                if pno > 0: cnt("[Y] with a new value of the other parity")
                wy = omega_bound_two(k, pr[0], pr[1])
                if pno > wy: fail(f"Corollary Y at d = {d}: {pno} > {wy}", L, D)
                if pno == wy: cnt("[Y] equality")
    if Ko > rhs: fail(f"(1.1): K_other = {Ko} > {rhs}", L, D)
    n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
    if L % 9 == 0 and (n1 == 1 or n2 == 1):
        cnt("[9] decorations with 9 | L and a single element in a class 1 or 2 mod 3")
        for d in divisors(L):
            if d % 9 == 0 and (vals[d] != NOV).any(): fail(f"value at d = {d} with 9 | d", L, D)
    if sh == "S11" and do_s11: check_s11(L, D, S, vals, Ko)
def check_s11(L, D, S, vals, Ko):
    r = len(D); n = 1 << r
    i1 = [i for i, b in enumerate(D) if b % 3 == 1][0]; i2 = [i for i, b in enumerate(D) if b % 3 == 2][0]
    b1, b2 = D[i1], D[i2]; a = vp(L, 3); L1 = L // 3**a; L2 = math.gcd(L1, (b1 - b2) % L)
    Do = [b % L1 for b in D]
    idx = [i for i in range(r) if i != i2]; Ds = [D[i] % L2 for i in idx]
    Ss = S[:, idx].copy(); Ss[:, idx.index(i1)] *= -1
    vo = values(L1, Do, S); vs = values(L2, Ds, Ss); mask = S[:, i1] == S[:, i2]
    # Lemma T: equality of sets, signing by signing
    A = np.stack([vals[d] for d in sorted(vals)], axis=1)
    Bm = np.stack([vo[d] for d in sorted(vo)] + [np.where(mask, vs[e], NOV) for e in sorted(vs)], axis=1)
    def canon(M, width):
        M = np.sort(M, axis=1); dup = np.zeros_like(M, dtype=bool); dup[:, 1:] = M[:, 1:] == M[:, :-1]
        M = np.sort(np.where(dup, NOV, M), axis=1)
        if M.shape[1] < width: M = np.concatenate([M, np.full((M.shape[0], width - M.shape[1]), NOV)], axis=1)
        return M
    w = max(A.shape[1], Bm.shape[1])
    cnt("[T] decorations of shape (S11)")
    if not np.array_equal(canon(A, w), canon(Bm, w)): fail("Lemma T: the sets differ at some signing", L, D)
    Koo = counts(vo, r)[1]; Kss = counts(vs, r - 1, mask)[0]
    if Ko > Koo + Kss / 2: fail(f"Lemma T inequality: {Ko} > {Koo} + {Kss}/2", L, D)
    if Ko == Koo + Kss / 2: cnt("[T] equality in the inequality")
    elif stat.get("[T] strict printed", 0) < 6:
        cnt("[T] strict printed"); print(f"STRICT in Lemma T's inequality: L = {L}, D = {list(D)}: K_other(D) = {Ko} < K_other(D°) + K_same(D*)/2 = {Koo + Kss / 2}", flush=True)
    # A_e, B_e
    oth_o = {e: (vo[e] != NOV) & ((vo[e] - r) % 2 != 0) for e in vo}
    sam_s = {e: (vs[e] != NOV) & ((vs[e] - (r - 1)) % 2 == 0) for e in vs}
    Ae = {}; Be = {}
    for e in divisors(L1):
        if e == 1: continue
        Ae[e] = Fr(int((new_at(vo, e) & oth_o[e]).sum()), n)
        Be[e] = Fr(int((new_at(vs, e) & sam_s[e] & mask).sum()), int(mask.sum())) if L2 % e == 0 else Fr(0)
        if L2 % e == 0:
            exo = vo[e] != NOV; exs = (vs[e] != NOV)
            if exo.any() and exs.any():
                cnt("[X] pairs (decoration, e) where both have a value")
                if b1 % e != 0: fail(f"Lemma X: e = {e} does not divide b_1", L, D)
                po = set(((vo[e][exo] - r) % 2).tolist()); ps = set(((vs[e][exs] - (r - 1)) % 2).tolist())
                if len(po) != 1 or po != ps: fail(f"Lemma X: parities at e = {e}: {po}, {ps}", L, D)
            if Ae[e] * Be[e] != 0: fail(f"(alpha): A_e B_e > 0 at e = {e}", L, D)
            # (beta)
            if cells(L1, Do, e) != cells(L2, Ds, e) or fully_live(L1, Do, e) != fully_live(L2, Ds, e):
                fail(f"(beta): cells or liveness differ at e = {e}", L, D)
            elif fully_live(L1, Do, e) and pattern(L1, Do, e) != pattern(L2, Ds, e):
                fail(f"(beta): patterns differ at e = {e}", L, D)
    total = Fr(1, 2)
    for p in primes_of(L1):
        pv = {d: vo[d] for d in vo if d == 1 or primes_of(d) == (p,)}
        Op = counts(pv, r)[1]
        sb = sum(Be[p**i] for i in range(1, vp(L1, p) + 1)); sa = sum(Ae[p**i] for i in range(1, vp(L1, p) + 1))
        part = Op + sb / 2; total += part
        cnt("[S] prime parts in shape (S11)")
        if Op > sa: fail(f"(gamma): O_p > sum A at p = {p}", L, D)
        if part > f(p) + h(p): fail(f"Prop S, prime {p}: {part} > f_p + h_p", L, D)
        if part > f(p): cnt("[S] prime parts above f_p")
        if sb > 0: cnt("[S] prime parts with a B term")
        ll = live_levels(L1, Do, p)
        for i in range(1, vp(L1, p) + 1):
            e = p**i
            if Ae[e] > 0 or Be[e] > 0:
                if i not in ll: fail(f"positive term at a level that is not live, e = {e}", L, D); continue
                j = ll.index(i) + 1; k = cells(L1, Do, e)
                if Ae[e] > Fr(1, 2**((j - 1) * (p - 1))) * f(p): fail(f"A at e = {e}", L, D)
                if Be[e] > Fr(1, 2**(k - 1)) * Fr(1, 4**(p - 2)): fail(f"Lemma E deg for D* at e = {e}: {Be[e]}", L, D)
                if Be[e] > 0 and j >= 2: cnt("[S] B terms at a level of rank 2 or more")
    for e in divisors(L1):
        pr = primes_of(e)
        if len(pr) < 2: continue
        t = Ae[e] + Be[e] / 2; total += t
        cnt("[S] composite e in shape (S11)")
        if t > 0:
            cnt("[S] composite e with a positive term")
            k = cells(L1, Do, e); pat = pattern(L1, Do, e)
            w = Fr(1, 2**(k - 1)) * math.prod(f(p) for p in pr)
            if len(pr) == 2: w = omega_bound_two(k, pr[0], pr[1])
            if t > w: fail(f"Prop S, composite e = {e}: {t} > {w}", L, D)
            if t == w: cnt("[S] composite e with equality")
            if pat is None: fail(f"composite e = {e} with a term and no pattern", L, D)
    if Ko > total: fail(f"Prop S accounting with the true terms: {Ko} > {total}", L, D)
def crt(x3, m3, y, m):   # residue mod m3*m that is x3 mod m3 and y mod m
    for t in range(m3):
        z = y + m * t
        if z % m3 == x3 % m3: return z
def multisets(vals_, k): return itertools.combinations_with_replacement(vals_, k)
def summary(tag):
    print("== summary", tag)
    for k in sorted(stat): print(f"   {k}: {stat[k]}")
    for s in sorted(best): print(f"   largest K_other in shape {s}: {best[s][0]} = {float(best[s][0]):.6f}  L = {best[s][1]} D = {best[s][2]}")
    print("   failures:", len(fails), flush=True)
if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
    def left(): return time.time() - t0 < secs
    if mode == "exh":
        plan = [(3, 9), (5, 8), (7, 6), (9, 6), (15, 5), (25, 4), (21, 4), (27, 4), (35, 3), (45, 3), (75, 3), (49, 3), (105, 2), (175, 2), (225, 2)]
        for L, kmax in plan:
            c0 = stat.get("decorations", 0)
            for k in range(1, kmax + 1):
                for D in multisets(range(L), k):
                    check(L, D)
                    if not left(): break
            print(f"Z_{L}: multisets of 1..{kmax} elements (0 allowed): {stat.get('decorations',0)-c0} decorations; time {time.time()-t0:.0f}s; complete={left()}", flush=True)
            if not left(): break
        summary("exh")
    if mode == "s11exh":
        # every decoration of shape (S11) on Z_15 with up to 8 further elements, on Z_21 with up to 5, Z_45 up to 4, Z_75 up to 3 (b_1, b_2 all pairs)
        plan = [(15, 8), (21, 5), (45, 4), (75, 3), (105, 2)]
        for L, kmax in plan:
            c0 = stat.get("decorations", 0)
            B1 = [x for x in range(L) if x % 3 == 1]; B2 = [x for x in range(L) if x % 3 == 2]; Z = [x for x in range(L) if x % 3 == 0]
            for k in range(0, kmax + 1):
                for D0 in multisets(Z, k):
                    for b1 in B1:
                        for b2 in B2:
                            check(L, [b1, b2] + list(D0))
                    if not left(): break
                if not left(): break
            print(f"Z_{L}: every (S11) decoration with 0..{kmax} multiples of 3: {stat.get('decorations',0)-c0}; time {time.time()-t0:.0f}s; complete={left()}", flush=True)
            if not left(): break
        summary("s11exh")
    if mode == "s11rand":
        mods = [(3, 5), (3, 7), (3, 25), (3, 35), (9, 5), (9, 25), (3, 125), (3, 175), (3, 49), (3, 55), (3, 245), (9, 35), (3, 385), (3, 65)]
        while left():
            m3, L1 = rng.choice(mods); L = m3 * L1
            kind = rng.randrange(6)
            kmax = 12 if L1 <= 49 else (10 if L1 <= 175 else 8)
            k = rng.randrange(0, kmax + 1)
            # b_1, b_2: residues mod L1 chosen by kind; classes 1, 2 mod 3 (and anything mod 9)
            if kind == 0: y1 = rng.randrange(L1); y2 = rng.randrange(L1)
            elif kind == 1: y1 = y2 = rng.randrange(L1)                       # L'' = L'
            elif kind == 2: y1 = y2 = 0                                       # e | b_1 for every e
            elif kind == 3:
                g = rng.choice([d for d in divisors(L1)]); y1 = rng.randrange(L1); y2 = (y1 + g * rng.randrange(L1 // g)) % L1
            elif kind == 4:
                g = rng.choice([d for d in divisors(L1)]); y1 = g * rng.randrange(L1 // g) % L1; y2 = y1
            else:
                g = rng.choice([d for d in divisors(L1)]); y1 = g * rng.randrange(L1 // g) % L1; y2 = (y1 + g * rng.randrange(L1 // g)) % L1
            x1 = rng.choice([x for x in range(m3) if x % 3 == 1]); x2 = rng.choice([x for x in range(m3) if x % 3 == 2])
            b1 = crt(x1, m3, y1, L1); b2 = crt(x2, m3, y2, L1)
            # D_0: multiples of 3
            zs = [x for x in range(m3) if x % 3 == 0]
            how = rng.randrange(5); D0 = []
            if how == 0: D0 = [crt(rng.choice(zs), m3, rng.randrange(L1), L1) for _ in range(k)]
            elif how == 1:
                pool = [rng.randrange(L1) for _ in range(rng.randrange(1, 4))]
                D0 = [crt(rng.choice(zs), m3, rng.choice(pool), L1) for _ in range(k)]
            elif how == 2:   # singles of primes of L1 (one element in each nonzero class), with extras
                for p in primes_of(L1):
                    if rng.random() < 0.8:
                        base = L1 // p; lift = rng.choice([1, 1, p]) if (L1 // p) % p == 0 else 1
                        D0 += [crt(0, m3, (base // (lift if base % lift == 0 else 1)) * t % L1, L1) for t in range(1, p)]
                D0 += [crt(0, m3, rng.randrange(L1), L1) for _ in range(rng.randrange(0, 3))]
            elif how == 3:   # elements == y1 modulo divisors (classes shared with b_1), pairs
                for _ in range(k):
                    g = rng.choice([d for d in divisors(L1)]); D0.append(crt(rng.choice(zs), m3, (y1 + g * rng.randrange(L1 // g)) % L1, L1))
            else:            # products of random decorations on the prime powers of L1
                for p in primes_of(L1):
                    q = p**vp(L1, p)
                    for _ in range(rng.randrange(0, 6)): D0.append(crt(0, m3, (L1 // q) * rng.randrange(q) % L1, L1))
            D = [b1, b2] + D0
            if len(D) > (16 if L1 <= 49 else 13): D = D[:(16 if L1 <= 49 else 13)]
            check(L, D)
        summary("s11rand seed %d" % seed)
    if mode == "rand":
        mods = [5, 7, 25, 35, 49, 125, 175, 15, 21, 45, 63, 75, 105, 135, 225, 315, 55, 165, 385]
        while left():
            L = rng.choice(mods); kmax = 12 if L <= 75 else (10 if L <= 225 else 8)
            k = rng.randrange(1, kmax + 1); how = rng.randrange(4)
            if how == 0: D = [rng.randrange(L) for _ in range(k)]
            elif how == 1: D = [rng.randrange(1, L) for _ in range(k)]
            elif how == 2:
                pool = [rng.randrange(L) for _ in range(rng.randrange(1, 5))]; D = [rng.choice(pool) for _ in range(k)]
            else:   # shape (S1n) forced when 3 | L: one element in one class, an odd number >= 3 in the other
                if L % 3: D = [rng.randrange(L) for _ in range(k)]
                else:
                    c = rng.choice([1, 2]); nodd = rng.choice([3, 3, 5])
                    D = [3 * rng.randrange(L // 3) + c] + [3 * rng.randrange(L // 3) + (3 - c) for _ in range(nodd)]
                    D += [3 * rng.randrange(L // 3) for _ in range(rng.randrange(0, max(1, kmax - nodd - 1)))]
            check(L, D)
        summary("rand seed %d" % seed)
    if mode == "s11comp":
        # shape (S11) on Z_(3 p q) and Z_(3 p^2 q): decorations aimed at the composite e (grids, singles of both primes, a row and a column)
        def c2(s, p, t, q):
            for x in range(p * q):
                if x % p == s and x % q == t: return x
        while left():
            p, q = rng.choice([(5, 7), (5, 7), (5, 11), (7, 11), (5, 13)]); L1 = p * q
            if (p, q) == (5, 7) and rng.random() < 0.25: L1 = 175
            L = 3 * L1; how = rng.randrange(5); Y = []
            pq = p * q
            if how == 0:      # random occupancy of the grid by single elements
                dens = rng.choice([0.2, 0.3, 0.4])
                Y = [x for x in range(pq) if rng.random() < dens]
            elif how == 1:    # singles of both primes, with extras or with one of them shifted by a class
                Y = [q * t % pq for t in range(1, p)] + [p * t % pq for t in range(1, q)]
                if rng.random() < 0.5: Y = [(y + rng.choice([0, p, q])) % pq for y in Y]
                Y += [rng.randrange(pq) for _ in range(rng.randrange(0, 3))]
            elif how == 2:    # a row and a column
                s0 = rng.randrange(p); t0_ = rng.randrange(q)
                Y = [c2(s0, p, t, q) for t in range(q) if t != t0_ and rng.random() < 0.95] + [c2(s, p, t0_, q) for s in range(p) if s != s0 and rng.random() < 0.95]
                if rng.random() < 0.6: Y.append(c2(s0, p, t0_, q))
            elif how == 3:    # two blocks
                R1 = set(rng.sample(range(p), rng.randrange(1, p))); C1 = set(rng.sample(range(q), rng.randrange(1, q)))
                Y = [c2(s, p, t, q) for s in range(p) for t in range(q) if (s in R1) != (t in C1)]
            else:             # singles of one prime, pairs of the other
                Y = [q * t % pq for t in range(1, p)] + [p * t % pq for t in range(1, q)] * 2
            Y = [y for y in Y]
            rng.shuffle(Y); Y = Y[:13]
            if L1 == 175: Y = [(y * 5 if rng.random() < 0.5 else y + 35 * rng.randrange(5)) % 175 for y in Y]
            kind = rng.randrange(5)
            if kind == 0: y1 = y2 = 0
            elif kind == 1: y1 = y2 = rng.randrange(L1)
            elif kind == 2: y1 = rng.randrange(L1); y2 = (y1 + p * rng.randrange(L1 // p)) % L1
            elif kind == 3 and Y: y1 = y2 = rng.choice(Y) % L1          # b_1, b_2 take the place of an element: D* has it once more
            else: y1 = rng.randrange(L1); y2 = rng.randrange(L1)
            drop = rng.random() < 0.5 and kind == 3
            D0 = [crt(0, 3, y % L1, L1) for y in Y]
            if drop and D0: D0 = D0[1:]
            check(L, [crt(1, 3, y1, L1), crt(2, 3, y2, L1)] + D0)
        summary("s11comp seed %d" % seed)
