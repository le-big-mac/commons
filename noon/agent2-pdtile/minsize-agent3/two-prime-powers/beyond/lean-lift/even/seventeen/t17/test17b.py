"""More tests (role T17): kinds y (3-split (15,1,1) built from a sixteen-element multiset D with a structure of
Lemma C16, u_2 congruent to an element u_1 of D modulo the part prime to 3) and n7 (seventeen elements on moduli
prime to 3 with a structure of 7 and matching structures of 5 on each subclass with a single element).
usage: test17b.py KIND SEED SECONDS"""
import sys, time, random
from test17 import *
def gen_y(rng):
    D, n = gen16(rng); m = 17
    i1 = rng.randrange(16)
    C = D + [D[i1]]
    r3 = [0] * m; r3[i1] = 1; r3[16] = 2
    if rng.random() < 0.15:      # u_2 not congruent to u_1: then Y is empty
        C[16] = rng.randrange(n)
    return [crt([r3[i], C[i]], [3, n]) for i in range(m)], 3 * n
EVEN = {4: [(4,), (2, 2)], 6: [(6,), (2, 2, 2), (4, 2)], 8: [(8,), (4, 4), (2, 2, 2, 2), (6, 2)], 10: [(2, 2, 2, 2, 2), (10,), (1, 1, 1, 1, 1, 5), (4, 2, 2, 2)], 12: [(4, 2, 2, 2, 2), (12,), (4, 2, 2, 2, 2), (3, 1, 1, 1, 1, 5), (6, 6)]}
ODD = {3: [(3,)], 5: [(1, 1, 1, 1, 1)], 7: [(3, 1, 1, 1, 1)], 9: [(5, 1, 1, 1, 1), (3, 3, 1, 1, 1)], 11: [(7, 1, 1, 1, 1), (5, 3, 1, 1, 1)]}
S7_17 = [(11, 1, 1, 1, 1, 1, 1), (11, 1, 1, 1, 1, 1, 1), (9, 3, 1, 1, 1, 1, 1), (9, 3, 1, 1, 1, 1, 1), (7, 5, 1, 1, 1, 1, 1), (7, 3, 3, 1, 1, 1, 1), (5, 5, 3, 1, 1, 1, 1),
         (9, 1, 1, 1, 1, 1, 1), (1,) * 7, (7, 1, 1, 1, 1, 1, 1), (5, 2, 2, 2, 2, 2, 2), (4, 3, 2, 2, 2, 2, 2), (3, 2, 2, 2, 2, 2, 2), (3, 3, 3, 2, 2, 2, 2), (10, 1, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (6, 5, 1, 1, 1, 1, 1)]
def lay5(rng, k, shape):
    """residues modulo 25 for k elements: the shape (a list of five sizes = a full group at level 1, or fewer sizes =
    classes; a sixth size = a second full group (1,1,1,1,1) in another class modulo 5 at level 2) -- kept simple:
    shapes with at most five parts are classes modulo 5; shapes with six parts are two full groups at level 2"""
    if len(shape) <= 5: return shape_res(rng, 5, k, shape, range(k))
    a, b = rng.sample(range(5), 2); out = []
    first = shape[:5]; rs = rng.sample(range(5), 5)
    for s, r in zip(first, rs): out += [a + 5 * r] * s
    rs = rng.sample(range(5), 5); out += [b + 5 * r for r in rs]
    rng.shuffle(out); return out
def gen_n7(rng):
    m = 17; sizes = rng.choice(S7_17); k = sum(sizes); order = list(range(m)); rng.shuffle(order)
    two = k < m
    c7 = two_level(rng, 7, m, sizes, order) if two else shape_res(rng, 7, m, sizes, order)
    p7 = 49 if two else 7
    c5 = [None] * m; pos = 0; subs = []
    for s in sizes: subs.append(order[pos:pos + s]); pos += s
    left = order[k:]
    sing = [t[0] for t in subs if len(t) == 1]
    b0c = rng.randrange(25)
    for i in sing: c5[i] = b0c
    for t in subs:
        if len(t) == 1: continue
        r_ = len(t) + 1
        if sing and rng.random() < 0.85:
            shape = rng.choice((EVEN if r_ % 2 == 0 else ODD).get(r_, [(r_,)]))
            vals = lay5(rng, r_, shape)
            # shift so that the last element (b0) gets the residue b0c
            sh = (b0c - vals[-1]) % 25; vals = [(v + sh) % 25 for v in vals]
            if len(shape) <= 5: vals = [(v + sh * 0) % 25 for v in vals]
            for i, v in zip(t, vals[:-1]): c5[i] = v
        else:
            for i in t: c5[i] = rng.choice([b0c, rng.randrange(25)])
    for t, i in enumerate(left): c5[i] = rng.randrange(25) if rng.random() < 0.3 else (b0c + 7 * (t // 2)) % 25
    if not any(len(sh) == 6 for sh in [()]) and rng.random() < 0.5:
        n5 = 25
    else: n5 = 25
    return [crt([c5[i], c7[i]], [n5, p7]) for i in range(m)], n5 * p7
if __name__ == '__main__':
    kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    if kind == 'y': run17(gen_y, seed, secs, 'y')
    elif kind == 'n7': run17(gen_n7, seed, secs, 'n7')
# ---- added before the long runs: sixteen elements with the structure ((4,1^12); 0) of 13 (what Y_13 needs)
def gen_d13(rng):
    m = 16; order = list(range(m)); rng.shuffle(order)
    c13 = shape_res(rng, 13, m, rng.choice([(4,) + (1,) * 12, (4,) + (1,) * 12, (3,) + (1,) * 12 + (1,), (2, 2) + (1,) * 11 + (1,)][:2] + [(4,) + (1,) * 12]), order)
    Tt = order[:4]; S = order[4:]
    mode = rng.random()
    if mode < 0.7:
        rs = rng.sample(range(5), 5); c5 = [rs[4]] * m
        for i, r in zip(Tt, rs[:4]): c5[i] = r
    elif mode < 0.85:
        c5 = [rng.randrange(5) for _ in range(m)]
    else:
        rs = rng.sample(range(5), 5); c5 = [rs[4]] * m
        for i, r in zip(Tt, rs[:4]): c5[i] = r
        c5[S[1]] = rng.randrange(5)
    if rng.random() < 0.5: return [crt([c5[i], c13[i]], [5, 13]) for i in range(m)], 65
    c7 = [rng.randrange(7) for _ in range(m)] if rng.random() < 0.5 else [0] * m
    return [crt([c5[i], c7[i], c13[i]], [5, 7, 13]) for i in range(m)], 455
def gen_y2(rng):
    if rng.random() < 0.8: return gen_y(rng)
    D, n = gen_d13(rng); a = An(D, n); val = check_Nq(a, 'c16-13'); note((16, 'N_13 in the family d13'), val[13])
    m = 17; i1 = rng.randrange(16) if rng.random() < 0.6 else [i for i in range(16) if [D[j] % 13 for j in range(16)].count(D[i] % 13) == 1][0]
    C = D + [D[i1]]; r3 = [0] * m; r3[i1] = 1; r3[16] = 2
    return [crt([r3[i], C[i]], [3, n]) for i in range(m)], 3 * n
if __name__ == '__main__':
    if kind == 'y2': run17(gen_y2, seed, secs, 'y2')
# ---- added while the second batch ran (not used by it): the family of Theorem 2 with one prime's structure at level 2
def gen_deep(rng):
    B, n = gen_family(rng); p = rng.choice([3, 5, 7, 11]); rest = n // p
    c0 = rng.randrange(p)
    if rng.random() < 0.25:
        # a second prime at level 2 as well
        p2 = rng.choice([q for q in (3, 5, 7) if q != p]); rest2 = rest // p2; c1 = rng.randrange(p2)
        return [crt([c0 + p * (b % p), c1 + p2 * (b % p2), b % rest2], [p * p, p2 * p2, rest2]) for b in B], p * p * p2 * p2 * rest2
    return [crt([c0 + p * (b % p), b % rest], [p * p, rest]) for b in B], p * p * rest
if __name__ == '__main__':
    if kind == 'deep': run17(gen_deep, seed, secs, 'deep')
# ---- gen_deep with two primes at level 2, or with 7 or 11 at level 2, needs more than the 2 GB of the wrapper
# (first start of the run `deep` stopped with a memory error: run-deep-34.failed-start.err); the run uses this one:
def gen_deep2(rng):
    B, n = gen_family(rng); p = rng.choice([3, 3, 5]); rest = n // p
    c0 = rng.randrange(p)
    return [crt([c0 + p * (b % p), b % rest], [p * p, rest]) for b in B], p * p * rest
if __name__ == '__main__':
    if kind == 'deep2': run17(gen_deep2, seed, secs, 'deep2')
# ---- added for Corollary 5 (who has 17392): (i) to (iv), (vii), (viii) hold; at 13 the structure (5,1^12) or (3,3,1^11)
# with u_1, u_2 placed in the ways that matter; at 17 a live level or none
def gen_c5(rng):
    m = 17; idx = list(range(m)); rng.shuffle(idx)
    u = idx[:2]; S5 = idx[2:6]; others = idx[6:]; S7 = rng.sample(others, 6); S11 = others[:10]
    nonu = [i for i in range(m) if i not in u]
    if rng.random() < 0.5:
        r = rng.random()
        if r < 0.4: T13 = list(u) + rng.sample(nonu, 3)
        elif r < 0.7: T13 = [u[0]] + rng.sample(nonu, 4)
        else: T13 = rng.sample(range(m), 5)
        c13 = shape_res(rng, 13, m, (5,) + (1,) * 12, T13 + [i for i in range(m) if i not in T13])
        expected = 17394 - 2 * (u[0] in T13 and u[1] in T13)
    else:
        r = rng.random(); pick = rng.sample(nonu, 6)
        if r < 0.35: A = [u[0]] + pick[:2]; Bc = [u[1]] + pick[2:4]
        elif r < 0.6: A = [u[0], u[1]] + pick[:1]; Bc = pick[1:4]
        elif r < 0.8: A = [u[0]] + pick[:2]; Bc = pick[2:5]
        else: A = pick[:3]; Bc = pick[3:6]
        c13 = shape_res(rng, 13, m, (3, 3) + (1,) * 11, A + Bc + [i for i in range(m) if i not in A + Bc])
        each = (u[0] in A and u[1] in Bc) or (u[0] in Bc and u[1] in A)
        expected = 17392 - 2 * each
    if rng.random() < 0.6: c17 = rng.sample(range(17), 17)
    else:
        c17 = rng.sample(range(17), 17); i, j = rng.sample(range(m), 2); c17[i] = c17[j]; expected -= 2
    cols = [residues(rng, 3, m, u), residues(rng, 5, m, S5), residues(rng, 7, m, S7), residues(rng, 11, m, S11), c13, c17]
    return [crt([c[i] for c in cols], [3, 5, 7, 11, 13, 17]) for i in range(m)], 255255, expected
if __name__ == '__main__':
    if kind == 'c5':
        rng = random.Random(seed); t0 = time.time(); k = 0; hist = {}
        while time.time() - t0 < secs:
            B, n, expected = gen_c5(rng); r = check17(B, n, 'c5'); k += 1
            assert r['total'] == expected, ('Corollary 5', r['total'], expected, B, n)
            hist[expected] = hist.get(expected, 0) + 1
        print('c5 seed', seed, ':', k, 'multisets of seventeen elements with (i) to (iv), (vii), (viii): the count was the predicted one every time; predicted counts and how often:', sorted(hist.items(), reverse=True))
