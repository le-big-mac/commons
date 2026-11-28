# Referee: Lemma C2 and Theorem B on shaped and random decorations on squarefree moduli (and on any modulus for
# the pairs of primes of exponent one), from the definitions (kcore.py).
# usage: c2_shaped.py seed count L1,L2,...
import sys, random, itertools
from fractions import Fraction as Fr
import numpy as np
from kcore import Mod, primes_of, vp

seed, count = int(sys.argv[1]), int(sys.argv[2])
Ls = [int(x) for x in sys.argv[3].split(",")]
rng = random.Random(seed)
RMAX = 15


def crt_elem(L, cond):
    # an element of Z_L with given residues modulo the prime powers in cond {p^a: residue}; other prime powers random
    b = 0
    for p in primes_of(L):
        pa = p ** vp(L, p)
        res = cond.get(p, None)
        if res is None:
            res = rng.randrange(pa)
        elif pa > p:
            res = res + p * rng.randrange(pa // p)
        m = L // pa
        b += res * m * pow(m, -1, pa)
    return b % L


def gen(L):
    P = primes_of(L)
    kind = rng.choice(["cross", "cross", "cross", "blocks", "cross+", "cross-", "random", "pairs", "overlay"])
    D = []
    if kind in ("cross", "cross+", "cross-", "blocks") and len(P) >= 2:
        q, r = rng.sample(P, 2)
        others = [p for p in P if p not in (q, r)]
        # lifts for the other primes: one residue for the row part, one for the column part (or zero)
        mode = rng.choice(["zero", "const", "two", "rand"])
        la = {p: (0 if mode == "zero" else rng.randrange(p)) for p in others}
        lb = dict(la) if mode in ("zero", "const") else {p: rng.randrange(p) for p in others}
        if kind == "blocks":
            x = rng.randint(1, min(2, q - 1)); y = rng.randint(1, min(2, r - 1))
            R1 = rng.sample(range(q), x); C1 = rng.sample(range(r), y)
            ma = rng.choice([1, 1, 2]); mb = rng.choice([1, 1, 2])
            for s in range(q):
                for t in range(r):
                    if (s, t) == (0, 0):
                        continue
                    if (s in R1) and (t not in C1):
                        for _ in range(ma):
                            c = {q: s, r: t}; c.update(la if mode != "rand" else {}); D.append(crt_elem(L, c))
                    if (s not in R1) and (t in C1):
                        for _ in range(mb):
                            c = {q: s, r: t}; c.update(lb if mode != "rand" else {}); D.append(crt_elem(L, c))
        else:
            s0 = rng.choice([0, 0, rng.randrange(q)]); t0 = rng.choice([0, 0, rng.randrange(r)])
            ma = rng.choice([1, 1, 1, 2, 3]); mb = rng.choice([1, 1, 1, 2, 3])
            mc = rng.choice([0, ma + mb, abs(ma - mb), rng.randint(0, 3)])
            for t in range(r):
                if t != t0:
                    for _ in range(ma):
                        c = {q: s0, r: t}; c.update(la if mode != "rand" else {}); D.append(crt_elem(L, c))
            for s in range(q):
                if s != s0:
                    for _ in range(mb):
                        c = {q: s, r: t0}; c.update(lb if mode != "rand" else {}); D.append(crt_elem(L, c))
            if (s0, t0) != (0, 0):
                for _ in range(mc):
                    c = {q: s0, r: t0}; c.update(la if mode != "rand" else {}); D.append(crt_elem(L, c))
            if kind == "cross+":
                for _ in range(rng.randint(1, 2)):
                    D.append(rng.randrange(1, L))
            if kind == "cross-" and D:
                D.pop(rng.randrange(len(D)))
    elif kind == "pairs":
        for _ in range(rng.randint(2, 7)):
            b = rng.randrange(1, L); D += [b, b]
    elif kind == "overlay":
        # the same elements serve several primes: units of Z_L, each class of each prime hit equally often if possible
        k = rng.randint(4, 12)
        base = [b for b in range(1, L) if all(b % p for p in P)]
        D = [rng.choice(base) for _ in range(k)]
        if rng.random() < 0.5:
            D = D[: k // 2] * 2
    else:
        D = [rng.randrange(1, L) for _ in range(rng.randint(3, 12))]
    if len(D) > RMAX:
        D = D[:RMAX]
    return kind, sorted(D)


mods = {L: Mod(L) for L in Ls}
c2b = lambda q, r: Fr(1, 2 ** (q + r - 4))
stat = {}
fails = []
ndec = 0; ncases = 0; nposs = 0; neq = 0
kinds = {}
maxratioB = (Fr(0), None); maxratioO = (Fr(0), None)
for it in range(count):
    L = rng.choice(Ls)
    mod = mods[L]
    kind, D = gen(L)
    if not D:
        continue
    ndec += 1
    kinds[kind] = kinds.get(kind, 0) + 1
    r_ = len(D); n = 1 << r_
    ex, val = mod.values(D)
    for d in mod.divs:
        ps = [p for p in primes_of(d) if vp(d, p) == 1]
        if len(primes_of(d)) < 2:
            continue
        for q, rr in itertools.combinations(ps, 2):
            ncases += 1
            ev = ex[d] & ~(ex[d // q] & (val[d // q] == val[d])) & ~(ex[d // rr] & (val[d // rr] == val[d]))
            c = int(np.count_nonzero(ev))
            if c:
                nposs += 1
                s = Fr(c, n)
                key = (L, d, q, rr)
                st = stat.setdefault(key, [0, Fr(0), 0])
                st[0] += 1
                if s > st[1]:
                    st[1] = s
                if s == c2b(q, rr):
                    st[2] += 1; neq += 1
                if s > c2b(q, rr):
                    fails.append(("C2", L, D, key, s))
    # Theorem B on squarefree L
    if all(vp(L, p) == 1 for p in primes_of(L)):
        P = primes_of(L)
        e = {p: (Fr(17, 128) if p == 3 else Fr(1, 4 ** (p - 2))) for p in P}
        f = {p: Fr(1, 2 ** (p - 2)) for p in P}
        comp = [d for d in mod.divs if len(primes_of(d)) >= 2]
        Bs = 1 + sum(e.values()) + sum(c2b(*primes_of(d)[-2:]) for d in comp)
        Bo = sum(f.values()) + sum(c2b(*primes_of(d)[-2:]) for d in comp)
        ks, ko, per = mod.K(D, ex, val)
        if ks > Bs or ko > Bo:
            fails.append(("Theorem B", L, D, ks, ko))
        if ks / Bs > maxratioB[0]:
            maxratioB = (ks / Bs, (L, D, ks))
        if ko / Bo > maxratioO[0]:
            maxratioO = (ko / Bo, (L, D, ko))
print("seed", seed, "moduli", Ls)
print("decorations", ndec, "by kind", kinds)
print("cases (decoration, d, q, r)", ncases, "; event possible in", nposs, "; equality with the bound", neq, "times")
print("failures", len(fails))
for x in fails[:10]:
    print("  FAIL", x)
for key in sorted(stat):
    st = stat[key]
    print("  (L,d,q,r) =", key, ": possible", st[0], " largest share", st[1], " bound", c2b(key[2], key[3]), " equality", st[2])
print("Theorem B: largest K_same/bound", float(maxratioB[0]), maxratioB[1])
print("Theorem B: largest K_other/bound", float(maxratioO[0]), maxratioO[1])
