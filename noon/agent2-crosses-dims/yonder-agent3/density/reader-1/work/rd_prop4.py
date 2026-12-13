# Reader: Proposition 4 tried on arrangements that do not repeat (random greedy fillings of a block and its surround),
# with the real tables: the telescoped sum with its border terms, and the final bound.
import json, os, random, sys
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rd_tables import key
random.seed(12)
for name in ['W-h3-4x4', 'W-h4-3x4', 'W-h5-3x3', 'V-h3-4x4', 'H-h4-3x4']:
    d = json.load(open('../exact/' + name + '.json'))
    k, a, b, w, G, F = d['h'], d['a'], d['b'], d['w'], d['G'], d['F']
    num = a * b * sum(w); g = max(abs(t) for t in G.values()); f = max(abs(t) for t in F.values()); wmax = max(w)
    worst = None; trials = 0; bad = 0
    for trial in range(300):
        m = random.randint(a, 13); n = random.randint(b, 13)
        # a random arrangement of the slab near the block: greedy over a shuffled list of cells of a larger box
        cells = [(x, y, z) for x in range(-3, m + 3) for y in range(-3, n + 3) for z in range(1, k + 1)]
        random.shuffle(cells)
        dens = random.choice([1.0, 1.0, 0.7, 0.4])
        C = []
        for c in cells:
            if random.random() > dens: continue
            if all(abs(c[0] - e[0]) + abs(c[1] - e[1]) + abs(c[2] - e[2]) >= 3 for e in C): C.append(c)
        Cs = set(C)
        def win(i, j):
            return [(x, y, z) for x in range(a) for y in range(b) for z in range(1, k + 1) if (x + i, y + j, z) in Cs]
        tot = 0; rhs = 0
        for i in range(m - a + 1):
            for j in range(n - b + 1):
                c = win(i, j)
                tot += 7 * sum(w[z - 1] for (_, _, z) in c)
        nwin = (m - a + 1) * (n - b + 1)
        border = 0
        for j in range(n - b + 1):
            c1 = win(m - a, j); c0 = win(0, j)
            border += G[key([(x - 1, y, z) for (x, y, z) in c1 if x != 0], a - 1, b)] - G[key([(x, y, z) for (x, y, z) in c0 if x != a - 1], a - 1, b)]
        for i in range(m - a + 1):
            c1 = win(i, n - b); c0 = win(i, 0)
            border += F[key([(x, y - 1, z) for (x, y, z) in c1 if y != 0], a, b - 1)] - F[key([(x, y, z) for (x, y, z) in c0 if y != b - 1], a, b - 1)]
        S = sum(w[z - 1] for (x, y, z) in C if 0 <= x < m and 0 <= y < n)
        bound = Fraction(m * n * sum(w), 7) + Fraction(2 * g * n + 2 * f * m, 7 * a * b) + 4 * wmax * ((a - 1) * n + (b - 1) * m)
        trials += 1
        ok = (tot <= num * nwin + border) and (border <= 2 * g * n + 2 * f * m) and (S <= bound)
        bad += (not ok)
        r = Fraction(S) / bound
        if worst is None or r > worst: worst = r
    print(name, 'trials', trials, 'failures', bad, 'largest (sum over the block)/(bound of Proposition 4): %.3f' % float(worst))
