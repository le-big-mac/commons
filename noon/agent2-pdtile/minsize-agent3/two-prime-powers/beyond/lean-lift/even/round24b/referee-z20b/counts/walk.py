# walk.py -- the counts copy of referee z20b.  Walks over multisets, every count exact (zc20.analyze), objective |Z| or |Z_III|.
# usage: walk.py KIND MODULUS SECONDS SEED
# KIND: p106 (sixteen elements, 3-split (10,6): |Z(U)| against 828), c12 (twelve: |Z| against 146), c16 (sixteen: 2226),
#       c14 (fourteen: 580), t866 (twenty, first split (8,6,6): |Z_III| against 4544, |III minus F_0| against 4544)
# A state is the list of the elements' residues modulo the prime powers of the modulus.  Moves: one element (or all copies of
# it) takes a new residue modulo one prime power other than 3^a (random, or that of another element), or changes its residue
# modulo 3^a (a digit at a level that keeps the classes modulo 3^keep, or the residue of another element of its class).
import sys, time, random, math
from zc20 import analyze, factor

KIND = sys.argv[1]; n = int(sys.argv[2]); SECS = float(sys.argv[3]); SEED = int(sys.argv[4])
rng = random.Random(SEED)
fac = factor(n); mods = [p**k for p, k in fac]; assert fac[0][0] == 3; a3 = fac[0][1]

def crt(res):
    x = 0; M = 1
    for r, q in zip(res, mods):
        x = x + M * (((r - x) * pow(M, -1, q)) % q); M *= q
    return x % M
def to_state(C, n0):
    # C on Z_n0, n0 | n or a modulus sharing prime powers: residues taken modulo each prime power of n (lifted by value)
    return [[b % q for q in mods] for b in C]
def values(st): return sorted(crt(r) for r in st)

rec16 = [36, 60, 357, 993, 1836, 1965, 2232, 2598]
STARTS = {
 'p106': [('tree824 of Z_1215', [0,0,297,297,504,504,738,738,756,756] + [325,325,730,730,1135,1135]),
          ('E3 pair of Z_31185', [0, 0, 29106, 29106, 27027, 27027, 7623, 7623, 9009, 9009] + [1540, 12475, 6160, 17095, 30625, 1870])],
 'c16': [('class of sixteen of the record of twenty', [x for x in rec16 for _ in (0, 1)]),
         ('class of sixteen of Fact 8 (c)', [b for b in [261, 978, 978, 1677, 1677, 2115, 2430, 3027, 3027, 4375, 5931, 6076, 8346, 8750, 9078, 9078, 10451, 10620, 10935, 14016] if b % 3 == 0])],
 'c14': [('record class less the pair %d' % x, [y for y in rec16 if y != x for _ in (0, 1)]) for x in rec16],
 'c12': [('random', None)],
 't866': [('Fact 8 (a)', [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]),
          ('Fact 8 (d)', [10, 25, 27, 27, 27, 27, 55, 101, 101, 101, 101, 101, 101, 145, 153, 153, 153, 153, 175, 190])],
}
BOUND = {'p106': 828, 'c16': 2226, 'c14': 580, 'c12': 146, 't866': 4544}[KIND]
KEEP = {'p106': 1, 'c16': 0, 'c14': 0, 'c12': 0, 't866': 1}[KIND]
M = {'p106': 16, 'c16': 16, 'c14': 14, 'c12': 12, 't866': 20}[KIND]
OBJ = 'ZIII' if KIND == 't866' else 'Z'
T = {'p106': 6.0, 'c16': 12.0, 'c14': 5.0, 'c12': 2.5, 't866': 10.0}[KIND]

def random_start():
    # a random 3-tree in pairs: residues modulo 3^a by a random recursion; other residues from a small palette
    st = []
    npairs = M // 2
    pal = [[rng.randrange(q) for _ in range(rng.choice([1, 2, 3, 5]))] for q in mods]
    r3s = []
    for _ in range(npairs):
        if r3s and rng.random() < 0.3: r3 = rng.choice(r3s)
        else:
            r3 = 0
            for t in range(a3): r3 += rng.choice([0, 0, 1, 2]) * 3**t
        r3s.append(r3)
        r = [r3] + [rng.choice(pal[c]) for c in range(1, len(mods))]
        if rng.random() < 0.7: st += [list(r), list(r)]
        else:
            r2 = [r3 + 0] + [rng.choice(pal[c]) for c in range(1, len(mods))]
            st += [list(r), r2]
    return st

def retouch(st, style):
    st = [list(r) for r in st]
    if style == 'own': return st
    seen = {}
    for r in st:
        key = tuple(r)
        if style == 'zero': new = [0] * (len(mods) - 1)
        elif style == 'randpairs':
            if key not in seen: seen[key] = [rng.randrange(q) for q in mods[1:]]
            new = seen[key]
        else: new = [rng.randrange(q) for q in mods[1:]]
        r[1:] = new
    return st

def move(st):
    st = [list(r) for r in st]
    i = rng.randrange(len(st))
    J = [i]
    if rng.random() < 0.5: J = [k for k in range(len(st)) if st[k] == st[i]]
    c = 0 if (len(mods) == 1 or rng.random() < 0.25) else rng.randrange(1, len(mods))
    if c == 0:
        old = st[i][0]
        if rng.random() < 0.4:
            cand = [st[k][0] for k in range(len(st)) if st[k][0] % 3**KEEP == old % 3**KEEP]
            new = rng.choice(cand)
        else:
            if KEEP >= a3: return st
            t = rng.randrange(KEEP, a3)
            new = (old + rng.choice([1, 2]) * 3**t) % 3**a3
        for k in J: st[k][0] = new
    else:
        new = rng.randrange(mods[c]) if rng.random() < 0.5 else st[rng.randrange(len(st))][c]
        for k in J: st[k][c] = new
    return st

t0 = time.time()
stats = dict(evals=0, meetN=0, above=0, best=-1, bestC=None, bestN=-1, bestNC=None, maxIIIo=-1, maxIIIoC=None, maxZinN=0, maxZ20=-1, maxZ20C=None)
splits = {}
def ev(st):
    C = values(st); r = analyze(n, C)
    stats['evals'] += 1
    v = r[OBJ]
    key = r['split']
    if KIND in ('c12', 'c14', 'c16'):
        if v > splits.get(key, (-1, None))[0]: splits[key] = (v, C)
    zin = r['ZIII_in_Np'] if OBJ == 'ZIII' else r['Z_in_Np']
    if zin > 0:
        stats['meetN'] += 1
        if v > stats['bestN']: stats['bestN'] = v; stats['bestNC'] = (C, zin)
    stats['maxZinN'] = max(stats['maxZinN'], zin)
    if v > stats['best']: stats['best'] = v; stats['bestC'] = C
    if r['III_out_F0'] > stats['maxIIIo']: stats['maxIIIo'] = r['III_out_F0']; stats['maxIIIoC'] = C
    if KIND == 't866' and r['Z'] > stats['maxZ20']: stats['maxZ20'] = r['Z']; stats['maxZ20C'] = C
    if v > BOUND:
        stats['above'] += 1
        print('ABOVE the number %d: %s = %d on Z_%d: %s (split %s; in N\': %d)' % (BOUND, OBJ, v, n, C, r['split'], zin), flush=True)
    if KIND == 't866' and r['III_out_F0'] > BOUND:
        print('III minus F_0 ABOVE %d: %d on Z_%d: %s' % (BOUND, r['III_out_F0'], n, C), flush=True)
    return v, r

starts = STARTS[KIND]; styles = ['own', 'randpairs', 'own', 'rand', 'zero'] if KIND != 'c12' else ['own']
rounds = 0
while time.time() - t0 < SECS:
    name, C0 = starts[rounds % len(starts)]; style = styles[(rounds // len(starts)) % len(styles)]; rounds += 1
    st = random_start() if C0 is None else retouch(to_state(C0, None), style)
    if C0 is not None and KIND in ('c12', 'c14', 'c16') and rounds > 2 * len(starts) * len(styles): st = random_start()
    cur, r = ev(st)
    if rounds <= len(starts) * 2:
        print('start %s (%s) on Z_%d: split %s, %s = %d, |Z| = %d, Z in N\' = %d, III minus F_0 = %d' % (name, style, n, r['split'], OBJ, cur, r['Z'], r['Z_in_Np'], r['III_out_F0']), flush=True)
    stall = 0; LIM = 150 if M <= 16 else 60
    while stall < LIM and time.time() - t0 < SECS:
        st2 = move(st)
        if st2 == st: continue
        if KIND in ('p106', 't866'):
            pass
        v, r = ev(st2)
        if KIND == 'p106' and r['split'] != (10, 6): continue
        if KIND == 't866' and r['split'] != (8, 6, 6): continue
        if v >= cur or rng.random() < math.exp((v - cur) / T):
            if v > cur: stall = 0
            else: stall += 1
            st, cur = st2, v
        else: stall += 1
print('%s on Z_%d, seed %d, %.0f s: %d multisets counted in %d walks; %s against the number %d: largest met %d (%s the number) on %s' % (KIND, n, SEED, time.time() - t0, stats['evals'], rounds, OBJ, BOUND, stats['best'], 'ABOVE' if stats['best'] > BOUND else 'not above', stats['bestC']))
print('   multisets in which %s meets N\': %d; the largest %s among them: %d, on %s; the largest number of signings in N\': %d; counts above the number: %d' % (OBJ, stats['meetN'], OBJ, stats['bestN'], stats['bestNC'], stats['maxZinN'], stats['above']))
print('   largest |III minus F_0| met: %d on %s' % (stats['maxIIIo'], stats['maxIIIoC']))
if KIND == 't866': print('   largest |Z(C)| met: %d on %s' % (stats['maxZ20'], stats['maxZ20C']))
if splits:
    print('   largest by 3-split:', sorted(((v, k) for k, (v, C) in splits.items()), reverse=True)[:12])
