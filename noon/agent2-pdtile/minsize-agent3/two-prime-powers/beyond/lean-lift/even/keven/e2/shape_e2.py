"""The bounds of Theorem 3 case by case, against exact counts over all signings; and a search for large K_same in each case.
usage: shape_e2.py SEED SECONDS"""
import sys, time, random
import numpy as np
from fractions import Fraction as Fr
from kev import *
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
SEVEN = len(sys.argv) > 3 and sys.argv[3] == "seven"
F6 = lambda x: Fr(x, 10**6)
SIG0, R1, SBAR, K, KODD, B7 = F6(14671), F6(86204), F6(514671), F6(1248953), F6(660888), Fr(905, 4096)
def normalize(D, L):
    D = list(D)
    while L % 3 == 0 and all(b % 3 == 0 for b in D): D = [b // 3 for b in D]; L //= 3
    return D, L
def case_of(D, L):
    """label, bound for K_same - 1, bound for E N2 (values at 9 | d), bound for P(F nonempty) or None"""
    if L % 3: return "(0) 3 does not divide L", SIG0, Fr(0), None
    n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
    if n1 == 0 or n2 == 0:
        m = n1 + n2
        if m == 2: return "beta, n = 2", SIG0 + (K - 1) / 2, None, None
        if m == 4: return "beta, n = 4", SIG0 + 3 * (K - 1) / 8, None, None
        if m % 2 == 0: return "beta, n >= 6 even", F6(170827), None, None
        if m == 1: return "beta, n = 1", SIG0, Fr(0), Fr(0)
        if m == 3: return "beta, n = 3", SIG0 + SBAR / 4, SBAR / 4, Fr(1, 4)
        if m == 5: return "beta, n = 5", SIG0 + KODD / 16 + 3 * SBAR / 16, KODD / 16 + 3 * SBAR / 16, Fr(1, 4)
        return "beta, n >= 7 odd", SIG0 + B7 * KODD, B7 * KODD, B7
    if n1 % 2 == 0 and n2 % 2 == 0: return "(1b)", None, None, None
    if n1 % 2 and n2 % 2:
        a, b = sorted((n1, n2))
        if a == 1: return "OO, (1, any)", SIG0 + R1, Fr(0), Fr(0)
        if (a, b) == (3, 3): e, p = (K - Fr(1, 2)) / 16, Fr(1, 16)
        elif (a, b) == (3, 5): e, p = 3 * K / 64, Fr(3, 64)
        elif (a, b) == (5, 5): e, p = 13 * K / 256, Fr(13, 256)
        elif a <= 5: e, p = B7 * K / 4, B7 / 4
        else: e, p = B7 * B7 * K, B7 * B7
        return f"OO, ({a if a <= 5 else '>=7'}, {b if b <= 5 else '>=7'})", SIG0 + R1 + e, e, p
    m = n1 if n1 % 2 else n2
    if m == 1: return "mixed, odd class 1", SIG0 + R1, Fr(0), Fr(0)
    if m == 3: return "mixed, odd class 3", SIG0 + R1 + SBAR / 8, SBAR / 8, Fr(1, 8)
    if m == 5: return "mixed, odd class 5", SIG0 + R1 + (KODD / 16 + 3 * SBAR / 16) / 2, (KODD / 16 + 3 * SBAR / 16) / 2, Fr(1, 8)
    return "mixed, odd class >= 7", SIG0 + R1 + B7 * KODD / 2, B7 * KODD / 2, B7 / 2
MODS = [9, 27, 45, 63, 81, 135, 189, 225, 315, 405, 675, 945]
def rand_dec(L, rmax):
    r = rnd.randint(2, rmax); k = rnd.randint(1, min(r, 7)); mode = rnd.random()
    if mode < 0.4: pal = [rnd.randrange(L) for _ in range(k)]
    else:
        gens = [L // p for p in (3, 5, 7) if L % p == 0] + ([L // 9] if L % 9 == 0 else [])
        base = rnd.randrange(L)
        pal = [(base * rnd.choice([0, 1]) + rnd.randrange(9) * rnd.choice(gens) + rnd.choice([0, 0, 3, 9]) * rnd.randrange(L)) % L for _ in range(k)]
    return [rnd.choice(pal) for _ in range(r)]
def odd_class(L, t, size):                       # a class t mod 3 that vanishes somewhere with 9 | d
    ds = [d for d in divisors(L) if d % 9 == 0]; d = rnd.choice(ds); x = t + 3 * rnd.randrange(L // 3); lift = lambda y: (y + d * rnd.randrange(L // d)) % L
    tri = [lift(x), lift(x + d // 3), lift(x + 2 * d // 3)]
    if size == 1: return [x % L]
    if size == 2: return [x % L, lift(x)]
    if size == 3: return tri
    if size == 4: u = t + 3 * rnd.randrange(L // 3); return [lift(x), lift(x), u % L, (u + d * rnd.randrange(L // d)) % L]
    if size == 5:
        m = rnd.random()
        if m < 0.4: return tri + [lift(x), lift(x)]
        if m < 0.8 or d % 5: u = t + 3 * rnd.randrange(L // 3); return tri + [u % L, (u + d * rnd.randrange(L // d)) % L]
        return [lift(x + j * d // 5) for j in range(5)]
    m = rnd.random()                              # seven (or more): (size-2, 1, 1), (3, 3, 1), or a triple with two pairs
    if m < 0.4: return [lift(x) for _ in range(size - 2)] + [lift(x + d // 3), lift(x + 2 * d // 3)]
    if m < 0.7: return [lift(x) for _ in range(3)] + [lift(x + d // 3) for _ in range(size - 4)] + [lift(x + 2 * d // 3)]
    u = t + 3 * rnd.randrange(L // 3); w = t + 3 * rnd.randrange(L // 3)
    return tri + [u % L, (u + d * rnd.randrange(L // d)) % L] + [w % L, (w + d * rnd.randrange(L // d)) % L] + [lift(x)] * (size - 7)
def aimed(L):
    kind = rnd.choice(["beta", "beta", "OO", "mixed"]); t = rnd.choice([1, 2])
    if SEVEN:
        if kind == "beta": top = odd_class(L, t, 7)
        elif kind == "OO": top = odd_class(L, t, 7) + odd_class(L, 3 - t, rnd.choice([3, 3, 5]))
        else: top = odd_class(L, t, 7) + odd_class(L, 3 - t, 2)
        room = 14 - len(top); L3 = L // 3
        inner = [(1 + 3 * rnd.randrange(L3 // 3)) % L3, (2 + 3 * rnd.randrange(L3 // 3)) % L3][: room] if rnd.random() < 0.6 else rand_dec(L3, max(2, room))[: room]
        if len(inner) < room and rnd.random() < 0.5: inner += [(3 * rnd.randrange(L3 // 3)) % L3 for _ in range(rnd.randint(0, room - len(inner)))]
        return top + [3 * b for b in inner]
    if kind == "beta": top = odd_class(L, t, rnd.choice([1, 2, 3, 3, 3, 4, 5, 5, 7]))
    elif kind == "OO": top = odd_class(L, 1, rnd.choice([1, 3, 3, 5])) + odd_class(L, 2, rnd.choice([1, 3, 3, 5]))
    else: top = odd_class(L, t, rnd.choice([1, 3, 3, 5])) + odd_class(L, 3 - t, rnd.choice([2, 2, 4]))
    room = max(0, 13 - len(top)); inner = rand_dec(L // 3, max(2, min(room, 8))) if room >= 2 else []
    if rnd.random() < 0.5 and room >= 4:          # inner decoration with single elements in the classes 1, 2 and multiples of 3
        L3 = L // 3; inner = [(1 + 3 * rnd.randrange(L3 // 3)) % L3, (2 + 3 * rnd.randrange(L3 // 3)) % L3] + [(3 * rnd.randrange(L3 // 3)) % L3 for _ in range(rnd.randint(0, room - 2))]
    return top + [3 * b for b in inner[:room]]
best = {}; cnt = {}; fails = 0; n = 0
def run(D, L):
    global fails, n
    D, L = normalize([b % L for b in D], L); r = len(D)
    if r < 1 or r > 14: return
    label, bK, bN2, bP = case_of(D, L)
    if bK is None: return
    n += 1; cnt[label] = cnt.get(label, 0) + 1
    S = signs(r); av = all_values(D, L, S); par = r % 2; v1 = av[1][1]
    ds = list(av); allc = count_distinct([av[d][1] for d in ds], [av[d][0] for d in ds], parity=par)
    Ks = Fr(int(allc.sum()), 1 << r)
    if not Ks - 1 < bK: fails += 1; print("FAIL bound", label, L, D, Ks)
    if L % 3 == 0:
        M = L
        while M % 3 == 0: M //= 3
        dM = [d for d in ds if M % d == 0]; d9 = [d for d in ds if d % 9 == 0]; d3 = [d for d in ds if d % 3 == 0 and d % 9]
        A = Fr(int(count_distinct([av[d][1] for d in dM], [av[d][0] for d in dM], parity=par).sum()), 1 << r) - 1
        if not A < SIG0: fails += 1; print("FAIL sigma0", L, D, A)
        if d9 and bN2 is not None:
            N2 = Fr(int(count_distinct([av[d][1] for d in d9], [av[d][0] for d in d9], parity=par, exclude=v1).sum()), 1 << r)
            if not N2 <= bN2: fails += 1; print("FAIL N2", label, L, D, N2, bN2)
            i0, i1, i2 = [np.nonzero(np.asarray(D) % 3 == t)[0] for t in range(3)]
            Fne = np.zeros(1 << r, dtype=bool)
            for d in d9: Fne |= vanishes(ev(S, D, d, i1)) & vanishes(ev(S, D, d, i2))
            PF = Fr(int(Fne.sum()), 1 << r)
            if bP is not None and not PF <= bP: fails += 1; print("FAIL P(F)", label, L, D, PF, bP)
            cnt[label + " | with P(F) > 0"] = cnt.get(label + " | with P(F) > 0", 0) + (PF > 0)
            cnt[label + " | with E N2 > 0"] = cnt.get(label + " | with E N2 > 0", 0) + (N2 > 0)
        if label.startswith("OO") or label.startswith("mixed"):
            dd = dM + d9
            rest = Fr(int((allc - count_distinct([av[d][1] for d in dd], [av[d][0] for d in dd], parity=par)).sum()), 1 << r)
            if not rest <= R1: fails += 1; print("FAIL R1", label, L, D, rest)
            cnt[label + " | with a value only at 3 || d"] = cnt.get(label + " | with a value only at 3 || d", 0) + (rest > 0)
    if label not in best or Ks > best[label][0]: best[label] = (Ks, L, sorted(D))
def mutate(D, L):
    D = list(D); m = rnd.random()
    if m < 0.3 and len(D) < 13: D.append(rnd.choice(D) if rnd.random() < 0.6 else rnd.randrange(L))
    elif m < 0.5 and len(D) > 2: D.pop(rnd.randrange(len(D)))
    elif m < 0.8: D[rnd.randrange(len(D))] = rnd.randrange(L)
    else:
        g = rnd.choice([L // p for p in (3, 5, 7, 9) if L % p == 0]); i = rnd.randrange(len(D)); D[i] = (D[i] + g * rnd.randrange(1, 9)) % L
    return D
# decorations named in the text
for D, L in [([1, 3, 4, 6, 7], 9), ([3, 5, 6, 9, 10, 12], 15), ([1, 1, 3, 3, 6, 6, 9, 9, 18, 18], 27), ([10, 40, 25, 9, 18, 27, 36], 45), ([1, 4, 7, 2, 5, 8], 9)]: run(D, L)
def family():
    """variants of 'one element in each nonzero class modulo 3, 5 and 7' (type OO or mixed, many values at 3 || d)"""
    L = rnd.choice([15, 105, 105, 315, 315, 945, 21, 45, 63]); M = L
    while M % 3 == 0: M //= 3
    D = []
    for t in (1, 2):                                   # the classes 1, 2 mod 3: mostly on 0 modulo M
        for _ in range(rnd.choice([1, 1, 1, 1, 3, 2])):
            x = [y for y in range(L) if y % 3 == t and (y % M == 0 or rnd.random() < 0.02)]; D.append(rnd.choice(x))
    for p in (5, 7):
        if M % p == 0 and rnd.random() < 0.85:
            for j in range(1, p):
                if rnd.random() < 0.93:
                    x = [y for y in range(L) if y % 3 == 0 and y % p == j and y % (M // p) == 0]
                    D += [rnd.choice(x)] * rnd.choice([1, 1, 1, 1, 3, 2])
    return D[:14], L
FAMILY = len(sys.argv) > 3 and sys.argv[3] == "family"
while SEVEN and time.time() - t0 < secs:
    L = rnd.choice([27, 45, 63, 81, 135, 189, 225, 315]); run(aimed(L), L)
while FAMILY and time.time() - t0 < secs:
    D, L = family(); run(D, L)
while time.time() - t0 < secs:
    L = rnd.choice(MODS[1:]); m = rnd.random()
    if m < 0.35: run(rand_dec(L, 11 if L < 400 else 10), L)
    elif m < 0.75: run(aimed(L), L)
    elif best:
        lab = rnd.choice(list(best)); Ks, L2, D2 = best[lab]; run(mutate(D2, L2), L2)
print("seed", seed, ":", n, "decorations,", fails, "failures,", round(time.time() - t0), "s")
for k in sorted(cnt): print(f"   {k:55s} {cnt[k]}")
print("largest K_same met, by case:")
for k in sorted(best): print(f"   {k:28s} {str(best[k][0]):16s} = {float(best[k][0]):.6f}  on Z_{best[k][1]}: {best[k][2]}")
