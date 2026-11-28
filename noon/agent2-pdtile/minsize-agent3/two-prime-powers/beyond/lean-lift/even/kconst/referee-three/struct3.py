"""Referee: Theorem 1 near its equality cases, on Z_(3^a), a = 3..6, with kk.K (exact).
(S) shaped decorations: two top classes T_t = t + 3*B_t with B_t from a list of shapes (all on one residue; pairs
    spread over the three children at depth dl; two triples; mixtures), sizes 2, 4, 6, 8 (and some odd), over an inner
    decoration 3*D' with D' a chain of pairs (fours at its deepest layer or not), or again a shaped decoration.
(H) hill-climbing for the largest K_same from the chain of pairs (moves: add, remove or move one or two copies).
usage: struct3.py S seed count   |   struct3.py H a seed seconds maxelements"""
import sys, random, time
from fractions import Fraction as F
from kk import K

def chain(a, depth, fours_last=False):
    D = []
    for j in range(1, depth + 1):
        k = 4 if (fours_last and j == depth) else 2
        D += [3 ** (j - 1)] * k + [2 * 3 ** (j - 1)] * k
    return D

def shape(rng, n, b):
    """a multiset of n elements of Z_(3^b), of a kind that can be flat"""
    q = 3 ** b
    kind = rng.choice(['one', 'spread', 'spread', 'triples', 'mix', 'rand'])
    if b == 0 or kind == 'one' or n < 2: return [0] * n
    dl = rng.randrange(0, b)                               # the children at depth dl + 1 inside the class 0 mod 3^dl
    st = 3 ** dl
    if kind == 'spread':                                   # n = 6: two in each child; n = 8: two more somewhere; n = 2, 4: pairs
        B = []
        if n >= 6:
            B = [0, 0, st, st, 2 * st, 2 * st]
            while len(B) < n: B += [rng.choice([0, st, 2 * st])] * 2
        else:
            while len(B) < n: B += [rng.choice([0, st, 2 * st])] * 2
        if dl + 1 < b and rng.random() < 0.4:              # split one pair one level deeper
            i = rng.randrange(0, len(B) // 2) * 2
            B[i] = (B[i] + 3 ** (dl + 1) * rng.randrange(1, 3)) % q
        return B[:n]
    if kind == 'triples':
        B = []
        while len(B) + 3 <= n:
            x = rng.randrange(0, 3 ** dl) if dl else 0
            x2 = rng.choice([0, 3 ** rng.randrange(0, b)]) if rng.random() < 0.5 else 0
            B += [(x + x2) % q, (x + x2 + st) % q, (x + x2 + 2 * st) % q]
        while len(B) < n: B.append(rng.choice(B) if B else 0)
        return B
    if kind == 'mix':
        B = [rng.choice([0, st, 2 * st, 3 * st % q]) for _ in range(n // 2)]
        return sorted(B + B)[:n] + ([0] if n % 2 else [])
    return [rng.randrange(q) for _ in range(n)]

def shaped(rng):
    a = rng.choice([3, 3, 4, 4, 4, 5, 5, 6]); q = 3 ** a
    n1, n2 = rng.choice([(2, 2), (2, 4), (4, 4), (2, 6), (4, 6), (6, 6), (6, 6), (6, 6), (6, 8), (8, 8), (2, 8), (3, 3), (3, 5), (1, 3), (2, 3), (0, 6), (0, 4), (5, 6)])
    B1 = shape(rng, n1, a - 1); B2 = shape(rng, n2, a - 1)
    if rng.random() < 0.5 and n1 == n2: B2 = list(B1)
    D = [(1 + 3 * x) % q for x in B1] + [(2 + 3 * x) % q for x in B2]
    # inner decoration, kept small enough to compute
    room = 22 - len(D)
    kind = rng.choice(['chain', 'chain', 'chain4', 'shaped', 'none'])
    inner = []
    if kind in ('chain', 'chain4'):
        depth = rng.randrange(1, a)
        while 4 * depth + (4 if kind == 'chain4' else 0) > room and depth > 0: depth -= 1
        inner = chain(a - 1, depth, kind == 'chain4') if depth else []
    elif kind == 'shaped' and a >= 3:
        m1, m2 = rng.choice([(2, 2), (6, 6), (4, 6), (2, 6), (4, 4)])
        if m1 + m2 <= room:
            C1 = shape(rng, m1, a - 2); C2 = shape(rng, m2, a - 2)
            inner = [(1 + 3 * x) % (q // 3) for x in C1] + [(2 + 3 * x) % (q // 3) for x in C2]
            if len(D) + len(inner) + 4 <= 22: inner += [3 * y for y in chain(a - 2, 1)] if a - 2 >= 1 else []
    D += [3 * y for y in inner]
    if rng.random() < 0.15: D += [0] * rng.randrange(1, 3)
    return q, D

def nstates(D):
    from collections import Counter
    s = 1
    for k in Counter(D).values(): s *= k + 1
    return s

if sys.argv[1] == 'S':
    rng = random.Random(int(sys.argv[2])); count = int(sys.argv[3])
    best = (F(0), None); besto = (F(0), None); done = 0; fails = 0; t0 = time.time(); near = []
    while done < count and time.time() - t0 < 540:
        q, D = shaped(rng)
        if nstates(D) > 3_000_000: continue
        s, o, per = K(q, D); done += 1
        if not (s < F(7, 6) and o <= F(1, 2)):
            fails += 1; print("FAILURE", q, sorted(D), s, o, flush=True)
        if s > best[0]: best = (s, (q, sorted(D)))
        if o > besto[0]: besto = (o, (q, sorted(D)))
        if s > F(1165, 1000): near.append((s, q, sorted(D)))
    near.sort(reverse=True)
    print(f"shaped decorations on Z_27 .. Z_729: {done} computed, failures {fails}; largest K_same = {best[0]} = {float(best[0]):.6f} "
          f"(7/6 - it = {float(F(7,6)-best[0]):.6f}) at Z_{best[1][0]} {best[1][1]}; largest K_other = {besto[0]} at Z_{besto[1][0]} {besto[1][1]}; "
          f"with K_same > 1.165: {len(near)}; {time.time()-t0:.0f}s")
    for s, q, D in near[:6]: print(f"   {s} = {float(s):.6f}  Z_{q} {D}")
else:
    a = int(sys.argv[2]); rng = random.Random(int(sys.argv[3])); secs = float(sys.argv[4]); maxel = int(sys.argv[5]); q = 3 ** a
    t0 = time.time(); D = chain(a, a); cur = K(q, D)[0]; best = (cur, sorted(D)); evals = 1; fails = 0; stall = 0; restarts = 0
    while time.time() - t0 < secs:
        E = list(D); mv = rng.randrange(5); k = rng.choice([1, 2, 2])
        if mv == 0 and len(E) + k <= maxel: E += [rng.randrange(q)] * k
        elif mv == 1 and len(E) > k:
            x = rng.choice(E)
            for _ in range(min(k, E.count(x))): E.remove(x)
        elif mv == 2 and E:
            x = rng.choice(E); y = rng.randrange(q); cnt = E.count(x) if k == 2 else 1
            for _ in range(cnt): E.remove(x)
            E += [y] * cnt
        elif mv == 3 and E:                                   # move a residue to a neighbour in the tree
            x = rng.choice(E); y = (x + rng.choice([1, 2]) * 3 ** rng.randrange(a)) % q; cnt = E.count(x)
            E = [z for z in E if z != x] + [y] * cnt
        else:
            if len(E) + 2 * k <= maxel:
                j = rng.randrange(a); E += [3 ** j] * k + [2 * 3 ** j] * k
        if sorted(E) == sorted(D) or nstates(E) > 2_000_000: continue
        s, o, _ = K(q, E); evals += 1
        if not (s < F(7, 6) and o <= F(1, 2)):
            fails += 1; print("FAILURE", q, sorted(E), s, o, flush=True)
        if s > cur or (s == cur and rng.random() < 0.3): D = E; cur = s; stall = 0
        else: stall += 1
        if s > best[0]: best = (s, sorted(E))
        if stall > 400:                                       # restart from a random decoration of pairs
            restarts += 1; stall = 0
            D = [x for _ in range(rng.randrange(3, maxel // 2 + 1)) for x in [rng.randrange(q)] * 2]; cur = K(q, D)[0]; evals += 1
    print(f"hill-climb on Z_{q}, at most {maxel} elements, {secs:.0f}s: {evals} evaluations, {restarts} restarts, failures {fails}; "
          f"chain of depth {a}: {K(q, chain(a, a))[0]}; best K_same = {best[0]} = {float(best[0]):.6f} (7/6 - it = {float(F(7,6)-best[0]):.6f}) at {best[1]}")
