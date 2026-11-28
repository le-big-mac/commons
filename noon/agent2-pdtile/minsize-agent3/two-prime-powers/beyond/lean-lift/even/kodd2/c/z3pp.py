"""The method of z75.py for any prime p >= 5: exact (K_same, K_other) of a decoration of shape (S11) on Z_(3 p^2) without
listing signings.  The decoration: b_1 = 1 (mod 3), b_2 = 2 (mod 3), the others multiples of 3; modulo p^2 it is given
by c1 = b_1, c2 = b_2 (mod p^2) and m[c] = the number of the other elements that are = c (mod p^2).
Lemma T of the text, and on Z_(p^2), with g the signed class sums and G_j the sum of g over the class j mod p:
   v_1 = -sum g;   v_p exists iff G_1 = ... = G_(p-1), and then v_p = v_1 + p G_1;
   v_(p^2) exists iff g is constant on each class j != 0 mod p and g(p) = g(2p) = ... = g((p-1)p) = w,
   and then v_(p^2) = v_1 + (G_1 + ... + G_(p-1)) + p w.
Checked against bf.py (all signings) by 'selfcheck'.   usage: z3pp.py selfcheck p seed n | z3pp.py climb p seed seconds maxtot"""
import sys, time, random, itertools
from math import comb, gcd
from fractions import Fraction as Fr

def Kpp(p, c1, c2, m):
    P2 = p * p; Lpp = gcd(P2, c1 - c2); tot = 0; tots = 0
    for e2 in (1, -1):
        star = (e2 == 1)
        def gdeg(c, s): return s + (c == c1) + e2 * (c == c2)
        def gst(c, s): return s - (c == c1)
        states = {("S", True, 0, "S", True, 0): 1}
        for j in range(1, p):
            cl = [j + p * t for t in range(p)]
            opts = [[(m[c] - 2 * k, comb(m[c], k)) for k in range(m[c] + 1)] for c in cl]
            summ = {}
            for combo in itertools.product(*opts):
                w = 1
                for _, x in combo: w *= x
                a = [gdeg(c, s) for c, (s, _) in zip(cl, combo)]; b = [gst(c, s) for c, (s, _) in zip(cl, combo)]
                key = (sum(a), len(set(a)) == 1, sum(b), len(set(b)) == 1)
                summ[key] = summ.get(key, 0) + w
            new = {}
            for (u, cst, T, us, csts, Ts), w0 in states.items():
                for (G, k, Gs, ks), w1 in summ.items():
                    nu = G if u == "S" else (u if u == G else "X")
                    nc = cst and k; nT = T + G if nc else None
                    if star:
                        nus = Gs if us == "S" else (us if us == Gs else "X")
                        ncs = csts and ks; nTs = Ts + Gs if ncs else None
                    else: nus, ncs, nTs = "X", False, None
                    key = (nu, nc, nT, nus, ncs, nTs)
                    new[key] = new.get(key, 0) + w0 * w1
            states = new
        cl = [p * t for t in range(p)]
        opts = [[(m[c] - 2 * k, comb(m[c], k)) for k in range(m[c] + 1)] for c in cl]
        summ = {}
        for combo in itertools.product(*opts):
            w = 1
            for _, x in combo: w *= x
            a = [gdeg(c, s) for c, (s, _) in zip(cl, combo)][1:]; b = [gst(c, s) for c, (s, _) in zip(cl, combo)][1:]
            key = (a[0] if len(set(a)) == 1 else None, b[0] if len(set(b)) == 1 else None)
            summ[key] = summ.get(key, 0) + w
        for (u, cst, T, us, csts, Ts), w0 in states.items():
            for (wd, ws), w1 in summ.items():
                O = {0}
                if u != "X": O.add(p * u)
                if cst and wd is not None: O.add(T + p * wd)
                if star:
                    O.add(3)
                    if Lpp >= p and us != "X": O.add(3 + p * us)
                    if Lpp == P2 and csts and ws is not None: O.add(3 + Ts + p * ws)
                no = sum(1 for x in O if x % 2)
                tot += w0 * w1 * no; tots += w0 * w1 * (len(O) - no)
    return Fr(tots, 2 * 2**sum(m)), Fr(tot, 2 * 2**sum(m))

def as_list(p, c1, c2, m):
    L = 3 * p * p
    def lift(c, a): return next(x for x in range(L) if x % (p * p) == c and x % 3 == a)
    return [lift(c1, 1), lift(c2, 2)] + [lift(c, 0) for c in range(p * p) for _ in range(m[c])]

def selfcheck(p, seed, n):
    from bf import K
    rng = random.Random(seed); bad = 0; P2 = p * p; mult = [p * t for t in range(p)]
    for it in range(n):
        m = [0] * P2; r0 = rng.randint(0, 9); mode = rng.randrange(5)
        pool = (list(range(P2)) if mode == 0 else mult if mode == 1 else rng.sample(range(P2), 4) if mode == 2
                else list(range(1, P2)) if mode == 3 else [rng.randrange(1, p) + p * t for t in range(p)] + mult)
        for _ in range(r0): m[rng.choice(pool)] += 1
        c1 = rng.randrange(P2); c2 = c1 if rng.random() < 0.5 else ((c1 + p * rng.randrange(p)) % P2 if rng.random() < 0.5 else rng.randrange(P2))
        if Kpp(p, c1, c2, m) != K(3 * P2, as_list(p, c1, c2, m)): bad += 1; print("  MISMATCH", c1, c2, m)
    print(f"selfcheck p = {p}, seed {seed}: {n} random decorations of shape (S11) on Z_{3*P2} with at most 11 elements: class sums against all signings, (K_same, K_other): {bad} mismatches")
    m = [0] * P2
    for c in mult[1:]: m[c] = 1
    for j in range(1, 3): m[j] = 2
    a = Kpp(p, 0, 0, m); b = K(3 * P2, as_list(p, 0, 0, m))
    print(f"  the multiples p, 2p, ... and two pairs ({sum(m) + 2} elements): {a} against {b}: {'equal' if a == b else 'MISMATCH'}")

def climb(p, seed, secs, maxtot):
    rng = random.Random(seed); t0 = time.time(); cache = {}; P2 = p * p; fam = Fr(1, 2) + Fr(1, 2**(p - 2)); starts = 0
    def ev(c1, c2, m):
        key = (c1, c2, tuple(m))
        if key not in cache: cache[key] = Kpp(p, c1, c2, m)[1]
        return cache[key]
    def full_classes(m): return sum(1 for j in range(1, p) if all(m[j + p * t] for t in range(p)))
    while time.time() - t0 < secs:
        w = rng.randrange(5); m = [0] * P2; c1 = c2 = 0
        if w == 0:
            for t in range(1, p): m[p * t] = 1
        elif w == 1:
            for j in range(1, p): m[j + p * rng.randrange(p)] = 1
        elif w == 2:
            for j in range(1, p):
                if rng.random() < 0.6:
                    for t in range(p): m[j + p * t] = 1
                else: m[j + p * rng.randrange(p)] = 1
            c1 = rng.randrange(P2); c2 = c1
            if rng.random() < 0.5:
                for t in range(1, p): m[p * t] = 1
        elif w == 3:
            for _ in range(rng.randint(p - 1, min(maxtot, 3 * p))): m[rng.randrange(P2)] += 1
            c1 = rng.randrange(P2); c2 = (c1 + p * rng.randrange(p)) % P2
        else:
            for j in range(1, p): m[j] = 1
            c1 = rng.randrange(P2); c2 = rng.randrange(P2)
        if sum(m) > maxtot: continue
        cur = ev(c1, c2, m); stall = 0; starts += 1
        while stall < 120 and time.time() - t0 < secs:
            m2 = list(m); d1, d2 = c1, c2; w = rng.randrange(6)
            if w == 0: m2[rng.randrange(P2)] += 1
            elif w == 1:
                c = rng.randrange(P2)
                if m2[c] == 0: continue
                m2[c] -= 1
            elif w == 2:
                c = rng.randrange(P2)
                if m2[c] == 0: continue
                m2[c] -= 1; m2[rng.randrange(P2)] += 1
            elif w == 3: d1 = rng.randrange(P2)
            elif w == 4: d2 = rng.randrange(P2)
            else: d1 = d2 = rng.randrange(P2)
            if sum(m2) > maxtot or max(m2) > 4: continue
            new = ev(d1, d2, m2)
            if new > cur: m, c1, c2, cur, stall = m2, d1, d2, new, 0
            elif new == cur: m, c1, c2 = m2, d1, d2; stall += 1
            else: stall += 1
    best = max(cache.values()); top = {}
    for (c1, c2, m), v in cache.items():
        fc = full_classes(m)
        if fc not in top or v > top[fc][0]: top[fc] = (v, c1, c2, [c for c in range(P2) for _ in range(m[c])])
    print(f"climb on Z_{3*P2}, shape (S11), at most {maxtot} + 2 elements, seed {seed}: {len(cache)} decorations evaluated exactly, {starts} starts, {time.time()-t0:.0f} s")
    print(f"  largest K_other: {best} = {float(best):.9f}; the family's value 1/2 + f_p = {fam}; number equal to it: {sum(1 for v in cache.values() if v == fam)}; number ABOVE it: {sum(1 for v in cache.values() if v > fam)}")
    print(f"  largest by the number of classes j != 0 mod p with all p subclasses mod p^2 occupied by the multiples of 3:")
    for fc in sorted(top): print(f"    {fc} full classes: {top[fc][0]} = {float(top[fc][0]):.9f} at c1 = {top[fc][1]}, c2 = {top[fc][2]}, multiples of 3 at {top[fc][3]} ({len(top[fc][3]) + 2} elements)")
if __name__ == "__main__":
    if sys.argv[1] == "selfcheck": selfcheck(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    else: climb(int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]))
