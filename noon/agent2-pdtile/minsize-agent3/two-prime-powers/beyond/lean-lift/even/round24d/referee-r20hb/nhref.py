"""Referee's multisets of the row that are NOT heavy (Theorem 2: at most 493054; N'(B) at most 17440; |S| at most 8206),
on Z_93555 and Z_467775 with the record's residues modulo 243, 7 and 11: a heavy build with one or two elements of C
moved to another class modulo 5, or the residues modulo 5 of C at random, or four classes only.
Also: my Q(s, a) against R18b's numbers for twenty-two elements (its Lemma S22 (I)).
usage: nhref.py SEED SECONDS"""
import sys, time, random
from math import comb, prod
import cntref
CP = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]; PP, PP2 = 45826, 65846
seed = int(sys.argv[1]); limit = float(sys.argv[2]); rng = random.Random(seed)

def C(r, w):
    if r < 0 or (r + w) % 2 or abs(w) > r: return 0
    return comb(r, (r + w) // 2)
def Q(s, a): return sum(prod(C(s[t], w) for t in range(5) if t != a) * C(s[a] - 4, w + tau) for w in range(-24, 25) if w != 0 for tau in (2, -2))
R18B = {((6,4,4,4,4), 4): 1920, ((6,4,4,4,4), 6): 1026, ((8,4,4,4,2), 4): 1792, ((8,4,4,4,2), 8): 896, ((6,6,4,4,2), 4): 1800, ((6,6,4,4,2), 6): 960,
        ((6,6,6,2,2), 6): 900, ((8,6,4,2,2), 4): 1680, ((8,6,4,2,2), 6): 896, ((8,6,4,2,2), 8): 840, ((8,8,2,2,2), 8): 784}
for (s, size), v in R18B.items(): assert Q(s, s.index(size)) == v, (s, size, Q(s, s.index(size)), v)
print('my Q(s, a) gives R18b\'s %d numbers of its Lemma S22 (I) for twenty-two elements (asserted)' % len(R18B))

def crt(res, mods):
    x, m = 0, 1
    for r, q in zip(res, mods):
        t = ((r - x) * pow(m, -1, q)) % q; x += m * t; m *= q
    return x % m
LISTS = [(6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2), (6,6,6,4,2), (8,6,4,4,2), (12,4,4,2,2), (10,6,4,2,2), (14,4,2,2,2), (16,2,2,2,2), (8,6,6,2,2), (8,8,4,2,2), (12,6,2,2,2), (10,8,2,2,2)]
done = 0; nf = 0; t0 = time.time(); bigN = (0,); bigS = (0,); bigT = (0,)
while time.time() - t0 < limit:
    n = rng.choice([93555, 467775]); q = 25 if n % 25 == 0 else 5
    kind = rng.choice(['move1', 'move2', 'random', 'four'])
    s = rng.choice(LISTS)
    if kind == 'random': r5 = [rng.randrange(5) for _ in range(24)]
    elif kind == 'four':
        r5 = [rng.randrange(4) for _ in range(10)]; r5 = [x for x in r5 for _ in (0, 1)] + [rng.randrange(4)] * 2 + [rng.randrange(4)] * 2
    else:
        cl = [c for c in range(5) for _ in range(s[c])]; rng.shuffle(cl)
        # the pairs of C equal modulo 5 where the list allows it: sort then deal in pairs, P and P2 inside classes
        cl.sort(); pairs = [cl[2 * k:2 * k + 2] for k in range(12)]; rng.shuffle(pairs)
        r5 = [x for p in pairs[:10] for x in p] + pairs[10] + pairs[11]
        for _ in range(1 if kind == 'move1' else 2):
            k = rng.randrange(20); r5[k] = (r5[k] + rng.randrange(1, 5)) % 5
    if q == 25: r = [x + 5 * rng.choice([0, 0, rng.randrange(5)]) for x in r5]
    else: r = r5
    base = [CP[k // 2] for k in range(20)] + [PP, PP] + [PP2, PP2]
    B = [crt([b % 243, x, b % 7, b % 11], [243, q, 7, 11]) for b, x in zip(base, r)]
    i5, l5 = cntref.classes5(B, n)
    if len(l5) == 5 and all(v % 2 == 0 for v in l5): continue          # heavy: not for this run
    res, fails = cntref.count('not heavy (%s)' % kind, n, B[:20], B[20:22], B[22:], {'S<=': 8206, 'N<=': 17440, 'out<=': 493054})
    done += 1; nf += len(fails) > 0
    bigN = max(bigN, (res['Np'], l5, n)); bigS = max(bigS, (res['S'], l5, n)); bigT = max(bigT, (res['out'], l5, n))
print('SUMMARY not heavy: %d multisets counted (each over all 16777216 signings); with a failed clause: %d; largest N\'(B) %s; largest |S| %s; largest count outside sum 0 %s (bound 493054); %d s' % (done, nf, bigN, bigS, bigT, time.time() - t0))
