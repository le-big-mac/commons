"""sim.py -- a model bee that learns a round of flowers: the "iterative improvement heuristic" of Lihoreau and others (2012) and
Reynolds, Lihoreau and Chittka (2013), as I read it.  The same steps, in the same order and with the same random numbers, stand in
the page's core (page/core.js), so that bee number N on the page is bee number N here.

THE MODEL (their words are quoted in the write-up; where they are silent, the choice is mine and is marked MINE):
  - Places: the nest (place 0) and the flowers (places 1..F).
  - From each place the bee has a probability of flying to each other place.  START:
      'square'  (2013): inversely proportional to the squared distance, made to sum to 1 at each place;
      'round'   (2012, the pentagon only): from the nest 0.8 to flower 1 and 0.2 to flower 5; from a flower 0.6 to "the nearest"
                and 0.1 to each other place.  In a regular pentagon two flowers are equally near; MINE: "the nearest" is the next
                flower round (1 to 2, 2 to 3, 3 to 4, 4 to 5), and from flower 5 the nest's 0.6 goes to flower 4 (the nest is
                farther from flower 5 than flower 4 is).
  - A trip (their "foraging bout") starts at the nest.  The bee flies from place to place by those probabilities.  The trip ends
    when she flies back to the nest, or when she has been on every flower at least once: then she flies home (MINE: that last
    flight home is part of the route and of its length).
  - After a trip on which she was on every flower: if its length is NO LONGER than the shortest such trip so far (2013; MINE: the
    first such trip counts), every flight of it, each once, has its probability multiplied by FACTOR (2), and the probabilities
    at each place are made to sum to 1 again.  With rule 'shorter' (2012's words) only a strictly shorter trip does this.
  - MINE: the flight home at the end of such a trip is strengthened like the others.
Random numbers: mulberry32 seeded with the bee's number; one number for each choice of a next place."""
import itertools, math

def mulberry32(seed):
    a = seed & 0xFFFFFFFF
    def rnd():
        nonlocal a
        a = (a + 0x6D2B79F5) & 0xFFFFFFFF; t = a
        t = ((t ^ (t >> 15)) * (t | 1)) & 0xFFFFFFFF
        t ^= (t + (((t ^ (t >> 7)) * (t | 61)) & 0xFFFFFFFF)) & 0xFFFFFFFF
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296
    return rnd

def pentagon(side=50.0, home=55.9):
    """the nest and five flowers at the corners of a regular pentagon; flowers 1 and 5 are the two nearest the nest, each HOME from it
    (the paper: 50 m sides, and a shortest round of 311.8 m, which is four sides and twice 55.9 m); the nest lies outside"""
    R = side / (2 * math.sin(math.pi / 5)); pts = []
    # corners counted round from flower 1; the side between flower 5 and flower 1 lies lowest, the nest below its middle
    for k in range(5):
        ang = math.radians(-90 + 36 + 72 * k); pts.append((R * math.cos(ang), R * math.sin(ang)))
    # as built, corner 0 is lower right, then round anticlockwise: lower right, right, top, left, lower left
    f1, f5 = pts[4], pts[0]; order = [pts[4], pts[3], pts[2], pts[1], pts[0]]          # 1 lower left, 2 left, 3 top, 4 right, 5 lower right
    mid = ((f1[0] + f5[0]) / 2, (f1[1] + f5[1]) / 2); drop = math.sqrt(home * home - (side / 2) ** 2)
    return [(mid[0], mid[1] - drop)] + order

def dist(P):
    n = len(P); return [[math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]) for j in range(n)] for i in range(n)]

def start_square(D):
    n = len(D); T = [[0.0] * n for _ in range(n)]
    for i in range(n):
        w = [0.0 if j == i else 1.0 / (D[i][j] * D[i][j]) for j in range(n)]; s = sum(w)
        for j in range(n): T[i][j] = w[j] / s
    return T

def start_round():
    """the start of 2012 for the pentagon (see the head)"""
    T = [[0.0] * 6 for _ in range(6)]; T[0][1] = 0.8; T[0][5] = 0.2
    for i in range(1, 6):
        near = i + 1 if i < 5 else 4
        for j in range(6):
            if j != i: T[i][j] = 0.6 if j == near else 0.1
    return T

def shortest_round(D):
    """the length of the shortest round from the nest through every flower and home, and the rounds that have it"""
    F = len(D) - 1; best = None; who = []
    for p in itertools.permutations(range(1, F + 1)):
        L = D[0][p[0]] + sum(D[p[k]][p[k + 1]] for k in range(F - 1)) + D[p[-1]][0]
        if best is None or L < best - 1e-9: best, who = L, [p]
        elif abs(L - best) <= 1e-9: who.append(p)
    return best, who

def bee(seed, D, T0, trips=40, factor=2.0, rule='no longer', home_leg=True, max_steps=500):
    """one bee's trips: a list of (route as a list of places from the nest to the nest, length, whether every flower was visited)"""
    rnd = mulberry32(seed); n = len(D); F = n - 1; T = [row[:] for row in T0]; best = None; out = []
    for trip in range(trips):
        at = 0; route = [0]; seen = set(); L = 0.0; whole = False
        for step in range(max_steps):
            r = rnd(); acc = 0.0; nxt = None
            for j in range(n):
                if j == at: continue
                acc += T[at][j]
                if r < acc: nxt = j; break
            if nxt is None: nxt = n - 1 if at != n - 1 else n - 2          # a rounding crumb at the end of the row
            L += D[at][nxt]; route.append(nxt); at = nxt
            if at == 0: break
            seen.add(at)
            if len(seen) == F: whole = True; L += D[at][0]; route.append(0); break
        if route[-1] != 0: L += D[at][0]; route.append(0)                     # (never in practice: a trip of max_steps flights)
        if whole and (best is None or (L <= best + 1e-9 if rule == 'no longer' else L < best - 1e-9)):
            best = L if best is None else min(best, L); legs = set(zip(route[:-1], route[1:]))
            if not home_leg: legs.discard((route[-2], 0))
            for (i, j) in sorted(legs): T[i][j] *= factor
            for i in set(i for i, j in legs):
                s = sum(T[i]);
                for j in range(n): T[i][j] /= s
        out.append((route, L, whole))
    return out

def revisits(route):
    """landings on a flower that she had already been on in this trip"""
    seen = set(); k = 0
    for p in route[1:-1]:
        if p in seen: k += 1
        seen.add(p)
    return k
