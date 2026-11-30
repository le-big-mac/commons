# Built and random multisets of sixteen elements with 3-split (6,6,4), exact counts by rfcore (all signings, every
# divisor of the modulus), held against Lemma E664 (1), (2), (3), the trade, the 1872, the 336, the row's 2348,
# Lemma T, and Lemma N16 (e) as the trade uses it.
# usage: fam.py KIND SEED SECONDS
#   q7, q11, q13 : Z_(15q): classes modulo 5 with sizes (4,4,4,2,2) or (6,4,2,2,2) (most of the time) or others,
#                  spread at random over K, K', D; residues modulo q by a pattern of sizes (lists below, or random)
#   q77, q91, q143: Z_(15*77), Z_(15*91), Z_(15*143): two of the primes 7, 11, 13 together
#   deep5        : Z_75, Z_375 and Z_525: lifts modulo 25 (125) from pools
#   deep3        : Z_315, Z_945, Z_135, Z_405: lifts modulo 9, 27 (81) from pools; the whole row with III
#   aim35        : Z_105: the structure (6,4,2,2,2) with K u D (or K' u D) made (6,1,1,1,1) at 5 and (4,1^6) at 7,
#                  so that N'(K u D) is not empty through the prime 7; the other class with random residues modulo 7
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc

kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
t0 = time.time()

def crt(parts):
    # parts: list of (residue, modulus), pairwise coprime
    x, m = 0, 1
    for r, mod in parts:
        # find t with x + m t = r (mod)
        t = ((r - x) * pow(m, -1, mod)) % mod
        x += m * t; m *= mod
    return x % m

PAT = {
 7: [(4,2,2,2,2,2,2), (10,1,1,1,1,1,1), (3,3,2,2,2,2,2), (6,5,1,1,1,1,1), (8,3,1,1,1,1,1), (7,4,1,1,1,1,1),
     (6,3,3,1,1,1,1), (4,4,4,1,1,1,1), (5,4,3,1,1,1,1), (4,3,3,3,1,1,1), (6,2,2,2,2,2), (4,4,2,2,2,2), (8,2,2,2,2),
     (4,4,4,2,2), (6,4,2,2,2), (16,), (8,8), (6,6,4), (10,6)],
 11: [(6,1,1,1,1,1,1,1,1,1,1), (4,3,1,1,1,1,1,1,1,1,1), (5,2,1,1,1,1,1,1,1,1,1), (3,3,2,1,1,1,1,1,1,1,1),
      (2,2,2,2,2,1,1,1,1,1,1), (16,), (8,8), (6,6,4)],
 13: [(4,1,1,1,1,1,1,1,1,1,1,1,1), (3,2,1,1,1,1,1,1,1,1,1,1,1), (2,2,2,1,1,1,1,1,1,1,1,1,1), (16,), (8,8)],
}
def rand_pattern(q):
    r = rng.random()
    if r < 0.55:
        return list(rng.choice(PAT[q]))
    parts = rng.randint(1, min(q, 16))
    cuts = sorted(rng.sample(range(1, 16), parts - 1))
    return [b - a for a, b in zip([0] + cuts, cuts + [16])]

def base_elements():
    """list of (row, col): row 0, 1 = K, K' (six each), 2 = D (four); col = class modulo 5"""
    r = rng.random()
    if r < 0.45: cols = [4, 4, 4, 2, 2]
    elif r < 0.8: cols = [6, 4, 2, 2, 2]
    elif r < 0.9: cols = [8, 2, 2, 2, 2]
    else:
        cuts = sorted(rng.sample(range(1, 16), 4)); cols = [b - a for a, b in zip([0] + cuts, cuts + [16])]
    rng.shuffle(cols)
    lab = [c for c in range(5) for _ in range(cols[c])]
    mode = rng.random()
    if mode < 0.5 and all(x % 2 == 0 for x in cols):
        # in pairs: eight pairs, three to K, three to K', two to D
        prs = [lab[i] for i in range(0, 16, 2)]
        rng.shuffle(prs)
        els = [(0, c) for c in prs[:3] for _ in (0, 1)] + [(1, c) for c in prs[3:6] for _ in (0, 1)] + [(2, c) for c in prs[6:] for _ in (0, 1)]
    else:
        rng.shuffle(lab)
        els = [(0, c) for c in lab[:6]] + [(1, c) for c in lab[6:12]] + [(2, c) for c in lab[12:]]
    return sorted(els)

def assign_classes(els, pattern, q):
    """a class modulo q for every element, sizes as in pattern; order of elements: sorted (keeps equal elements together), by column, or random"""
    order = list(range(16))
    r = rng.random()
    if r < 0.4: pass
    elif r < 0.6: order.sort(key=lambda i: (els[i][1], els[i][0]))
    else: rng.shuffle(order)
    classes = rng.sample(range(q), len(pattern))
    pat = list(pattern)
    if rng.random() < 0.5: rng.shuffle(pat)
    out = [0] * 16; pos = 0
    for cl, size in zip(classes, pat):
        for _ in range(size):
            out[order[pos]] = cl; pos += 1
    return out

def lifts(els_keys, p):
    """a digit modulo p for every element: by groups of equal key (pairs stay pairs) or one by one, from a pool"""
    pool = rng.sample(range(p), rng.randint(1, p))
    if rng.random() < 0.6:
        d = {}
        return [d.setdefault(k, rng.choice(pool)) for k in els_keys]
    return [rng.choice(pool) for _ in els_keys]

ROWRES = (1, 2, 0)
def make():
    els = base_elements()
    if kind in ('q7', 'q11', 'q13'):
        q = int(kind[1:])
        cl = assign_classes(els, rand_pattern(q), q)
        n = 15 * q
        B = [crt([(ROWRES[r], 3), (c, 5), (cl[i], q)]) for i, (r, c) in enumerate(els)]
    elif kind in ('q77', 'q91', 'q143'):
        q1, q2 = {'q77': (7, 11), 'q91': (7, 13), 'q143': (11, 13)}[kind]
        c1 = assign_classes(els, rand_pattern(q1), q1); c2 = assign_classes(els, rand_pattern(q2), q2)
        n = 15 * q1 * q2
        B = [crt([(ROWRES[r], 3), (c, 5), (c1[i], q1), (c2[i], q2)]) for i, (r, c) in enumerate(els)]
    elif kind == 'deep5':
        which = rng.choice(['75', '75', '375', '525'])
        l1 = lifts(els, 5)
        if which == '75':
            n = 75; B = [crt([(ROWRES[r], 3), (c + 5 * l1[i], 25)]) for i, (r, c) in enumerate(els)]
        elif which == '375':
            l2 = lifts(list(zip(els, l1)), 5)
            n = 375; B = [crt([(ROWRES[r], 3), (c + 5 * l1[i] + 25 * l2[i], 125)]) for i, (r, c) in enumerate(els)]
        else:
            cl = assign_classes(els, rand_pattern(7), 7)
            n = 525; B = [crt([(ROWRES[r], 3), (c + 5 * l1[i], 25), (cl[i], 7)]) for i, (r, c) in enumerate(els)]
    elif kind == 'deep3':
        which = rng.choice(['315', '945', '945', '135', '405'])
        l1 = lifts(els, 3); l2 = lifts(list(zip(els, l1)), 3); l3 = lifts(list(zip(els, l1, l2)), 3)
        cl = assign_classes(els, rand_pattern(7), 7)
        if which == '315':
            n = 315; B = [crt([(ROWRES[r] + 3 * l1[i], 9), (c, 5), (cl[i], 7)]) for i, (r, c) in enumerate(els)]
        elif which == '945':
            n = 945; B = [crt([(ROWRES[r] + 3 * l1[i] + 9 * l2[i], 27), (c, 5), (cl[i], 7)]) for i, (r, c) in enumerate(els)]
        elif which == '135':
            n = 135; B = [crt([(ROWRES[r] + 3 * l1[i] + 9 * l2[i], 27), (c, 5)]) for i, (r, c) in enumerate(els)]
        else:
            n = 405; B = [crt([(ROWRES[r] + 3 * l1[i] + 9 * l2[i] + 27 * l3[i], 81), (c, 5)]) for i, (r, c) in enumerate(els)]
    elif kind == 'aim35':
        # columns: c1 the class of six; A = (row a) u D with sizes (6,1,1,1,1); the third class has (0,3,1,1,1) in some order
        colperm = list(range(5)); rng.shuffle(colperm)
        c1, c2, c3, c4, c5 = colperm
        a = rng.choice([0, 1]); o = 1 - a
        # D: d1 elements in c1 and one element in each of 4 - d1 of the other columns
        d1 = rng.randint(0, 4)
        dcols = rng.sample([c2, c3, c4, c5], 4 - d1)
        els = [(2, c1)] * d1 + [(2, c) for c in dcols]
        els += [(a, c1)] * (6 - d1) + [(a, c) for c in (c2, c3, c4, c5) if c not in dcols]
        three = rng.choice([c2, c3, c4, c5])
        els += [(o, three)] * 3 + [(o, c) for c in (c2, c3, c4, c5) if c != three]
        assert len(els) == 16
        # residues modulo 7: the six elements of A in c1 in six different classes, the four others of A in the seventh
        r7 = list(range(7)); rng.shuffle(r7)
        cl = []
        six = iter(r7[:6])
        for (r, c) in els:
            if r == o: cl.append(rng.randrange(7))
            elif c == c1: cl.append(next(six))
            else: cl.append(r7[6])
        if rng.random() < 0.3:
            # the other class from a small pool of residues
            pool = rng.sample(range(7), rng.randint(1, 3))
            cl = [rng.choice(pool) if r == o else x for (r, c), x in zip(els, cl)]
        n = 105
        B = [crt([(ROWRES[r], 3), (c, 5), (cl[i], 7)]) for i, (r, c) in enumerate(els)]
    return n, B

count = 0; fails = 0; permod = {}
byn = {}
big = {}
stats = {}
while time.time() - t0 < secs:
    n, B = make()
    R = rc.analyse(B, n)
    count += 1
    byn[n] = byn.get(n, 0) + 1
    if R['split'] != (6, 6, 4):
        print('GENERATOR: split', R['split'], B, n); continue
    fl = rc.first_live(B, n, 5)
    st = fl[1] if fl else None
    Sp, Np, eq3, bey, III = R['Sp'], R['Np'], R['eq3'], R['beyond'], R['III']
    bad = []
    if R['lowT'] != 0: bad.append('Lemma T')
    if eq3 > 1872: bad.append('eq3 > 1872')
    if Sp > 18: bad.append('Sp > 18')
    if Sp + Np > 140: bad.append('Sp + Np > 140')
    if III > 336: bad.append('III > 336')
    if bey > 2348: bad.append('beyond > 2348')
    if st == (((4, 4, 4, 2, 2),), 0) and Sp > 4: bad.append('(2): Sp > 4')
    if st == (((6, 4, 2, 2, 2),), 0) and Sp > 8: bad.append('(3): Sp > 8')
    if st == (((6, 4, 2, 2, 2),), 0) and R['case_a'] + R['case_d'] > 0: bad.append('(3): a signing of case (a) or (d)')
    if st == (((6, 4, 2, 2, 2),), 0) and R['case_b'] > 0 and R['case_c'] > 0: bad.append('(3): cases (b) and (c) together')
    if R['case_a'] + R['case_d'] > 2 or R['case_b'] > 8 or R['case_c'] > 8: bad.append('(1): 2, 8, 8')
    if Np > 136: bad.append('Np > 136')
    if Np > 128 and st != (((4, 4, 4, 2, 2),), 0): bad.append('Np > 128 elsewhere')
    if Np > 120 and st not in ((((4, 4, 4, 2, 2),), 0), (((6, 4, 2, 2, 2),), 0)): bad.append('Np > 120 elsewhere')
    if R['union4'] != bey: bad.append('cover')
    if n % 27 and (III > 240 or bey > 2252): bad.append('Remark D16-prime (1): 27 does not divide n')
    if n % 7 and (Sp + Np > 132 or bey > 2340): bad.append('Remark D16-prime (1): 7 does not divide n')
    if n % 5 and bey > 2344: bad.append('Remark D16-prime (1): 5 does not divide n')
    pm = permod.setdefault(n, [0, 0, 0]); pm[0] = max(pm[0], bey); pm[1] = max(pm[1], Sp + Np); pm[2] = max(pm[2], III)
    if bad:
        fails += 1
        print('FAILURE', bad, 'Z_%d' % n, B, R, st, flush=True)
    for nm, val in (('Sp', Sp), ('Sp+Np', Sp + Np), ('beyond', bey), ('III', III), ('Np', Np), ('SxN', R['SxN'])):
        if val > big.get(nm, (-1,))[0]:
            big[nm] = (val, n, list(B), st)
    key = str(st)
    s = stats.setdefault(key, dict(count=0, Sp=0, Np=0, SpNp=0, beyond=0, withSp=0))
    s['count'] += 1; s['Sp'] = max(s['Sp'], Sp); s['Np'] = max(s['Np'], Np); s['SpNp'] = max(s['SpNp'], Sp + Np); s['beyond'] = max(s['beyond'], bey)
    if Sp > 0: s['withSp'] += 1
print('kind', kind, 'seed', seed, ':', count, 'multisets in', round(time.time() - t0), 's; failures', fails)
print('by modulus:', dict(sorted(byn.items())))
print('by modulus: largest count outside F_0, largest S+N, largest III outside F_0 (second look, Remark D16-prime (1)):', dict(sorted(permod.items())))
for nm in big:
    print('largest', nm, ':', big[nm])
print('by the structure of the first live level of 5 (full groups; elements outside): multisets, largest S\', N\', S\'+N\', outside F_0, multisets with S\' not empty')
for key in sorted(stats, key=lambda k: -stats[k]['count'])[:14]:
    print('  ', key, stats[key])
