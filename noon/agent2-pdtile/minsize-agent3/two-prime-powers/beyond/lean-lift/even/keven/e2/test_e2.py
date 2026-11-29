"""Tests of the E2 text against exact counts over all signings (tools: kev.py).  usage: test_e2.py KIND SEED SECONDS"""
import sys, time, random, itertools
import numpy as np
from fractions import Fraction as Fr
from kev import *
kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rnd = random.Random(seed); t0 = time.time()
MODS = [9, 27, 45, 63, 81, 135, 189, 225, 315, 405, 675, 945]
def rand_dec(L, rmax):
    r = rnd.randint(2, rmax); k = rnd.randint(1, min(r, 7)); mode = rnd.random()
    if mode < 0.35: pal = [rnd.randrange(L) for _ in range(k)]
    elif mode < 0.7:                                   # residues built from the subgroups of prime order and of order 9
        gens = [L // p for p in (3, 5, 7) if L % p == 0] + ([L // 9] if L % 9 == 0 else [])
        base = rnd.randrange(L) if rnd.random() < 0.5 else rnd.choice([0, 1, 3, 9])
        pal = [(base + rnd.randrange(9) * rnd.choice(gens) + (rnd.randrange(9) * rnd.choice(gens) if rnd.random() < 0.3 else 0)) % L for _ in range(k)]
    else:                                              # layered: multiples of powers of 3 plus shifts
        pal = [(3 ** rnd.randint(0, 3) * rnd.randrange(L) + rnd.choice([0, 0, 1, 2, L // 3, 2 * L // 3])) % L for _ in range(k)]
    D = [rnd.choice(pal) for _ in range(r)]
    if rnd.random() < 0.3: D = sorted(D + D)[: max(2, rmax)]   # pairs
    return D
def parts(D):
    D = np.asarray(D); return [np.nonzero(D % 3 == t)[0] for t in range(3)]
fails = 0; n = 0; stats = {}
def bump(k, v=1): stats[k] = stats.get(k, 0) + v
if kind == "T1":      # layer lemma (9 | d), the slicing at 3m, and "3 || d is not new" when one class is empty
    while time.time() - t0 < secs:
        L = rnd.choice(MODS); D = rand_dec(L, 10 if L < 400 else 9); r = len(D); S = signs(r); i0, i1, i2 = parts(D); n += 1
        for d in divisors(L):
            if d % 3: continue
            ex, v = value(ev(S, D, d))
            if d % 9 == 0:
                e0, v0 = value(ev(S, D, d, i0)); z1 = vanishes(ev(S, D, d, i1)); z2 = vanishes(ev(S, D, d, i2))
                ok = np.array_equal(ex, e0 & z1 & z2) and np.array_equal(v[ex], v0[ex]); bump("pairs (D, d), 9 | d"); bump("  of these with a value for some signing", int(ex.any()))
            else:
                m = d // 3; M0, M1, M2 = (ev(S, D, m, i) for i in (i0, i1, i2))
                Fp = vanishes(M1 - M2); ep, vp = value(M0 - M1)
                ok = np.array_equal(ex, Fp & ep) and np.array_equal(v[ex], vp[ex]); bump("pairs (D, d), 3 || d"); bump("  of these with a value for some signing", int(ex.any()))
                if len(i2) == 0 or len(i1) == 0:
                    em, vm = value(ev(S, D, m)); ok = ok and not np.any(ex & ~em) and np.array_equal(v[ex], vm[ex]); bump("pairs (D, d), 3 || d, one class empty")
            if not ok: fails += 1; print("FAIL T1", L, D, d)
elif kind == "T2":    # Lemma S: values of the other parity at one 3-level
    best = Fr(0)
    while time.time() - t0 < secs:
        L = rnd.choice(MODS); C = rand_dec(L, 11 if L < 400 else 10)
        if rnd.random() < 0.5:                         # aimed: {x1, x2} single or odd classes 1, 2, the rest multiples of 3 spread over 5, 7
            M = L
            while M % 3 == 0: M //= 3
            C = [(1 + 3 * rnd.randrange(L // 3)) % L for _ in range(rnd.choice([1, 1, 1, 3]))] + [(2 + 3 * rnd.randrange(L // 3)) % L for _ in range(rnd.choice([1, 1, 1, 3]))]
            if rnd.random() < 0.7: C = [(c - c % M) % L if False else c for c in C]
            C += [(3 * rnd.randrange(L // 3)) % L for _ in range(rnd.randint(0, 7))]
        r = len(C); S = signs(r); av = all_values(C, L, S); n += 1
        i = 1
        while L % 3**i == 0:
            ds = [d for d in av if d % 3**i == 0 and d % 3**(i + 1) != 0]
            c = count_distinct([av[d][1] for d in ds], [av[d][0] for d in ds], parity=(r + 1) % 2)
            EN = Fr(int(c.sum()), 1 << r); bump("pairs (C, level)")
            if EN > 0: bump("  with E N > 0")
            if EN > best: best = EN; print("T2 best", EN, float(EN), L, i, sorted(C), flush=True)
            if EN > Fr(514671, 10**6): fails += 1; print("FAIL T2", L, C, i, EN)
            i += 1
    print("largest E N met:", best, float(best))
elif kind == "T3":    # three and five elements: which signings vanish, at which 3-levels
    def check(T, L):
        global fails
        r = len(T); S = signs(r); const = np.all(S == S[:, :1], axis=1)
        lev = {}; nz = np.zeros(1 << r, dtype=bool); levs_per = [set() for _ in range(1 << r)]
        for d in divisors(L):
            if d == 1: continue
            z = vanishes(ev(S, T, d))
            if not z.any(): continue
            i = 0
            while d % 3**(i + 1) == 0: i += 1
            for s in np.nonzero(z)[0]: levs_per[s].add(i)
            nz |= z
        bump(f"multisets of {r}"); bump(f"  of {r} with a vanishing signing", int(nz.any()))
        if r == 3:
            ok = not np.any(nz & ~const) and len(set().union(*[levs_per[s] for s in np.nonzero(nz)[0]]) if nz.any() else set()) <= 1
            ok = ok and all(0 not in levs_per[s] for s in np.nonzero(nz)[0])
        else:
            nc = nz & ~const; L2 = set().union(*[levs_per[s] for s in np.nonzero(nc)[0]]) if nc.any() else set()
            ok = nc.sum() <= 6 and len(L2) <= 1 and 0 not in L2
            if nc.any(): bump("  of 5 with a non-constant vanishing signing"); bump(f"    number of them = {int(nc.sum())}")
            if (nz & const).any(): bump("  of 5 with a constant vanishing signing")
            if (nz & const).any() and nc.any(): bump("  of 5 with both")
        if not ok: fails += 1; print("FAIL T3", L, T)
    for L in (9, 15, 27, 45):                          # exhaustive, one element at 0 (a shift changes nothing)
        for T in itertools.combinations_with_replacement(range(L), 2): check([0] + list(T), L); n += 1
    for L in (9, 15, 27, 45):
        for T in itertools.combinations_with_replacement(range(L), 4):
            if time.time() - t0 > secs * 0.6: break
            check([0] + list(T), L); n += 1
        print("exhaustive five, L =", L, "done" if time.time() - t0 <= secs * 0.6 else "CUT SHORT", flush=True)
    while time.time() - t0 < secs:                     # planted on larger moduli
        L = rnd.choice([135, 225, 315, 405, 675, 945, 1215]); x = rnd.randrange(L); d = rnd.choice([e for e in divisors(L) if e % 3 == 0]); mode = rnd.random()
        if mode < 0.3: T = [x, x + d // 3 + d * rnd.randrange(L // d), x + 2 * d // 3 + d * rnd.randrange(L // d)] + [x + d * rnd.randrange(L // d) for _ in range(2)]
        elif mode < 0.6:
            u = rnd.randrange(L); T = [x, x + d // 3 + d * rnd.randrange(L // d), x + 2 * d // 3 + d * rnd.randrange(L // d), u, u + d * rnd.randrange(L // d)]
        elif mode < 0.8 and L % 5 == 0:
            d5 = rnd.choice([e for e in divisors(L) if e % 5 == 0]); T = [x + j * d5 // 5 + d5 * rnd.randrange(L // d5) for j in range(5)]
        else: T = [rnd.randrange(L) for _ in range(5)]
        check([t % L for t in T], L); n += 1
        if rnd.random() < 0.3: check([t % L for t in T[:3]], L); n += 1
elif kind == "T4":    # Lemma 7: K_other <= 0.687022
    best = Fr(0)
    def family():
        L = rnd.choice([3, 15, 105, 105, 315, 21, 45, 63, 35, 9]); M = L
        while M % 3 == 0: M //= 3
        D = []
        if L % 3 == 0:
            for t in (1, 2):
                for _ in range(rnd.choice([1, 1, 1, 1, 3, 2, 0])):
                    x = [y for y in range(L) if y % 3 == t and (y % M == 0 or rnd.random() < 0.02)]; D.append(rnd.choice(x))
        for p in (5, 7):
            if M % p == 0 and rnd.random() < 0.85:
                for j in range(1, p):
                    if rnd.random() < 0.95:
                        x = [y for y in range(L) if y % 3 == 0 and y % p == j and y % (M // p) == 0] if L % 3 == 0 else [y for y in range(L) if y % p == j and y % (M // p) == 0]
                        D += [rnd.choice(x)] * rnd.choice([1, 1, 1, 1, 1, 3, 2])
        return D[:14], L
    while time.time() - t0 < secs:
        if rnd.random() < 0.5: L = rnd.choice(MODS + [3, 15, 21, 105]); C = rand_dec(L, 11 if L < 400 else 10)
        else: C, L = family()
        if not C: continue
        Ko = K_other(C, L); n += 1; bump("with K_other > 0", int(Ko > 0)); bump("with K_other > 1/2", int(Ko > Fr(1, 2)))
        if Ko > best: best = Ko; print("T4 best", Ko, float(Ko), L, sorted(C), flush=True)
        if Ko > Fr(687022, 10**6): fails += 1; print("FAIL T4", L, C, Ko)
    print("largest K_other met:", best, float(best))
print(kind, "seed", seed, ":", n, "cases,", fails, "failures,", round(time.time() - t0), "s")
for k in stats: print("  ", k, ":", stats[k])
