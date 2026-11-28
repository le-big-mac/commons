"""Exact K_other of a decoration of shape (S11) on Z_75 WITHOUT listing signings, for any number of elements.
The decoration: b_1 = 1 (mod 3), b_2 = 2 (mod 3), the others multiples of 3; modulo 25 it is given by c1 = b_1 mod 25,
c2 = b_2 mod 25 and m[c] = the number of the other elements that are = c (mod 25).
Method: Lemma T of the text (V(D) = V(D deg) u [eps_1 = eps_2] V(D star), D deg = D mod 25, D star = D_0 u {b_1} modulo
gcd(25, b_1 - b_2) with the sign of b_1 reversed), and on Z_25 the description of the values by class sums ((F1) of the
third text): with g the signed class sums and G_j the sum of g over the class j mod 5,
   v_1 = -sum g;   v_5 exists iff G_1 = G_2 = G_3 = G_4, and then v_5 = v_1 + 5 G_1;
   v_25 exists iff g is constant on each class j != 0 mod 5 and g(5) = g(10) = g(15) = g(20) = w,
   and then v_25 = v_1 + (G_1 + G_2 + G_3 + G_4) + 5 w.
The class sums of the other elements are independent with binomial weights; the five classes modulo 5 are combined by
a small dynamic programme.  The whole method is CHECKED against bf.py (all signings) on random small decorations
(selfcheck) -- so Lemma T is not assumed, it is confirmed on those."""
import sys, time, random, itertools
from math import comb, gcd
from fractions import Fraction as Fr

def K75(c1, c2, m):
    """(K_same, K_other) of the decoration on Z_75"""
    Lpp = gcd(25, c1 - c2)
    tot = 0; tots = 0
    for e2 in (1, -1):
        star = (e2 == 1)
        def gdeg(c, s): return s + (c == c1) + e2 * (c == c2)
        def gst(c, s): return s - (c == c1)
        states = {("S", True, 0, "S", True, 0): 1}
        for j in (1, 2, 3, 4):
            cl = [j + 5 * t for t in range(5)]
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
        cl = [0, 5, 10, 15, 20]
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
                if u != "X": O.add(5 * u)
                if cst and wd is not None: O.add(T + 5 * wd)
                if star:
                    O.add(3)
                    if Lpp >= 5 and us != "X": O.add(3 + 5 * us)
                    if Lpp == 25 and csts and ws is not None: O.add(3 + Ts + 5 * ws)
                no = sum(1 for x in O if x % 2)
                tot += w0 * w1 * no; tots += w0 * w1 * (len(O) - no)
    return Fr(tots, 2 * 2**sum(m)), Fr(tot, 2 * 2**sum(m))
def Kother75(c1, c2, m): return K75(c1, c2, m)[1]

def lift(c, a):       # the residue modulo 75 that is c modulo 25 and a modulo 3
    return next(x for x in range(75) if x % 25 == c and x % 3 == a)
def as_list(c1, c2, m): return [lift(c1, 1), lift(c2, 2)] + [lift(c, 0) for c in range(25) for _ in range(m[c])]

def selfcheck(seed, n):
    from bf import K
    rng = random.Random(seed); bad = 0; pos25 = 0
    for it in range(n):
        m = [0] * 25; r0 = rng.randint(0, 10)
        mode = rng.randrange(4)
        pool = list(range(25)) if mode == 0 else ([5, 10, 15, 20, 0] if mode == 1 else (rng.sample(range(25), 4) if mode == 2 else list(range(1, 25))))
        for _ in range(r0): m[rng.choice(pool)] += 1
        c1 = rng.randrange(25); c2 = c1 if rng.random() < 0.5 else (c1 + 5 * rng.randrange(5)) % 25 if rng.random() < 0.5 else rng.randrange(25)
        a = K75(c1, c2, m); b = K(75, as_list(c1, c2, m))
        if a != b: bad += 1; print("  MISMATCH", c1, c2, m, a, b)
    print(f"selfcheck seed {seed}: {n} random decorations of shape (S11) on Z_75 with at most 12 elements: class-sum method against all signings, (K_same, K_other): {bad} mismatches")
    # larger fixed cases, all signings (2^19 or less)
    for name, c1, c2, m in [("family (scaled): 5,10,15,20 and b_1 = b_2 = 0", 0, 0, [1 if c % 5 == 0 and c else 0 for c in range(25)]),
                            ("the 16 residues of the classes 1,2,3 mod 5 and 5,10,15,20... (18 elements)", 0, 0, [1 if (c % 5 in (1, 2, 3)) else 0 for c in range(25)]),
                            ("three full classes and one single (18 elements)", 0, 0, [1 if (c % 5 in (1, 2, 3) or c == 4) else 0 for c in range(25)])]:
        a = K75(c1, c2, m); b = K(75, as_list(c1, c2, m))
        print(f"  {name}: {a} against {b}: {'equal' if a == b else 'MISMATCH'}")

def sE_oE():
    """(K_same, K_other) without coincidences of the singles of the primes 7..61 (product formula)"""
    X = Fr(1); Y = Fr(1)
    for p in range(7, 62):
        if all(p % q for q in range(2, p)): X *= 1 + Fr(1, 2**(p - 2)); Y *= 1 - Fr(1, 2**(p - 2))
    return (X + Y) / 2, (X - Y) / 2
def climb(seed, secs, maxtot, obj="other"):
    sE, oE = sE_oE()
    def val(c1, c2, m):
        s, o = K75(c1, c2, m)
        return o if obj == "other" else o * sE + s * oE
    target = Fr(5, 8) if obj == "other" else Fr(5, 8) * sE + Fr(17, 16) * oE
    rng = random.Random(seed); t0 = time.time(); cache = {}; best = (Fr(0), None); above = []; top = {}
    deep_best = (Fr(0), None)      # best among decorations in which a value at 25 occurs with positive probability for D deg or D star
    def ev(c1, c2, m):
        key = (c1, c2, tuple(m))
        if key not in cache: cache[key] = val(c1, c2, m)
        return cache[key]
    def full_classes(m): return sum(1 for j in range(1, 5) if all(m[j + 5 * t] for t in range(5)))
    starts = 0
    while time.time() - t0 < secs:
        w = rng.randrange(5); m = [0] * 25; c1 = c2 = 0
        if w == 0:
            for c in (5, 10, 15, 20): m[c] = 1
        elif w == 1:
            for c in range(25):
                if c % 5: m[c] = 1
        elif w == 2:                                   # some classes full (rank 2 possible), the others single
            for j in range(1, 5):
                if rng.random() < 0.6:
                    for t in range(5): m[j + 5 * t] = 1
                else: m[j + 5 * rng.randrange(5)] = 1
            c1 = rng.randrange(25); c2 = c1
        elif w == 3:
            for _ in range(rng.randint(4, maxtot)): m[rng.randrange(25)] += 1
            c1 = rng.randrange(25); c2 = (c1 + 5 * rng.randrange(5)) % 25
        else:
            for c in (1, 2, 3, 4): m[c] = 1
            c1 = rng.randrange(25); c2 = rng.randrange(25)
        cur = ev(c1, c2, m); stall = 0; starts += 1
        while stall < 150 and time.time() - t0 < secs:
            m2 = list(m); d1, d2 = c1, c2; w = rng.randrange(6)
            if w == 0: m2[rng.randrange(25)] += 1
            elif w == 1:
                c = rng.randrange(25)
                if m2[c] == 0: continue
                m2[c] -= 1
            elif w == 2:
                c = rng.randrange(25)
                if m2[c] == 0: continue
                m2[c] -= 1; m2[rng.randrange(25)] += 1
            elif w == 3: d1 = rng.randrange(25)
            elif w == 4: d2 = rng.randrange(25)
            else: d1 = d2 = rng.randrange(25)
            if sum(m2) > maxtot or max(m2) > 5: continue
            new = ev(d1, d2, m2)
            if new > cur: m, c1, c2, cur, stall = m2, d1, d2, new, 0
            elif new == cur: m, c1, c2 = m2, d1, d2; stall += 1
            else: stall += 1
    for (c1, c2, m), v in cache.items():
        if v > best[0]: best = (v, (c1, c2, m))
        if v > target: above.append((v, c1, c2, m))
        fc = full_classes(m)
        if fc not in top or v > top[fc][0]: top[fc] = (v, (c1, c2, m))
    print(f"climb on Z_75, shape (S11), at most {maxtot} + 2 elements, seed {seed}: {len(cache)} decorations evaluated exactly, {starts} starts, {time.time()-t0:.0f} s")
    print(f"  largest value of the objective: {best[0] if best[0].denominator < 10**9 else ''} = {float(best[0]):.12f} at (c1, c2, m) = {best[1]}")
    print(f"  objective: {'K_other' if obj == 'other' else 'o*s_E + s*o_E, the bound (P1) for the product with the singles of the primes 7..61'}; the family's value of it: {float(target):.12f}")
    print(f"  number at the family's value exactly: {sum(1 for v in cache.values() if v == target)};  number ABOVE it: {len(above)}")
    for a in above[:5]: print("    ", a)
    print("  largest by the number of classes j = 1..4 mod 5 with all five subclasses mod 25 occupied by the multiples of 3 (4 is needed for a value at 25 of D star when c1 = 0 mod 5):")
    for fc in sorted(top): print(f"    {fc} full classes: {float(top[fc][0]):.12f} at {top[fc][1]}, {sum(top[fc][1][2]) + 2} elements")
if __name__ == "__main__":
    if sys.argv[1] == "selfcheck": selfcheck(int(sys.argv[2]), int(sys.argv[3]))
    else: climb(int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5] if len(sys.argv) > 5 else "other")
