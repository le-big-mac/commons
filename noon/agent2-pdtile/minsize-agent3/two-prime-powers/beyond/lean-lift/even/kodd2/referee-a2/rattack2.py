# Attack from outside on Theorem B / Corollary C: whole decorations of shape (S11) on moduli that are not
# squarefree; K_other(D) from the definition on Z_L (rlib.K_other), and the terms of Theorem B from D-circle on
# Z_(L') and D-star on Z_(L'') (rlib.analyse_S11).
# usage: rattack2.py L seconds seed [familyonly | compclimb]
# (rattack.py with two more modes: familyonly = lifts of the family only; compclimb = climbs that keep R nonempty)
import sys, time, random
from fractions import Fraction
from math import gcd
from rlib import *

L = int(sys.argv[1]); BUDGET = float(sys.argv[2]); seed = int(sys.argv[3])
rnd = random.Random(seed)
a3 = vp(L, 3); Lp = L // 3 ** a3; P = primes_of(Lp); bexp = {p: vp(Lp, p) for p in P}
mods = [3 ** a3] + [p ** bexp[p] for p in P]


def crt(res):
    x = 0
    for m, r in zip(mods, res):
        M = L // m
        x += r * M * pow(M, -1, m)
    return x % L


def rows(D):
    n = 1
    for c in Counter(D).values():
        n *= c + 1
    return n


def three(cls):
    """a residue modulo 3^a3 in the class cls modulo 3"""
    return cls + 3 * rnd.randrange(3 ** (a3 - 1))


def zeroish(p, j, mode):
    b = bexp[p]
    if mode == 0 or j + 1 >= b:
        return 0
    return (p ** (j + 1) * rnd.randrange(p ** (b - j - 1))) % p ** b


def gen_family(extra=True):
    """one element in each class t*p^j (mod p^(j+1)) for every prime, lifted at random; b1, b2; a few extras"""
    js = {p: rnd.choice([0] * 2 + list(range(bexp[p]))) for p in P}
    zm = rnd.randrange(2)
    D = []
    z1 = [zeroish(p, js[p], zm) for p in P]
    D.append(crt([three(1)] + z1))
    z2 = z1 if rnd.random() < 0.6 else [zeroish(p, js[p], zm) for p in P]
    D.append(crt([three(2)] + z2))
    for i, p in enumerate(P):
        if rnd.random() < 0.08:
            continue
        b = bexp[p]; j = js[p]
        um = rnd.randrange(2)
        for t in range(1, p):
            u = rnd.randrange(p ** (b - j - 1)) if um else 0
            r = [three(0)] + [zeroish(q, js[q], zm) for q in P]
            r[1 + i] = (p ** j * (t + p * u)) % p ** b
            D.append(crt(r))
    if extra:
        for _ in range(rnd.choice([0, 0, 0, 1, 1, 2, 3])):
            D.append(rand_el(D, js, zm))
    return D


def rand_el(D, js=None, zm=1):
    k = rnd.randrange(4)
    zeros3 = [x for x in D if x % 3 == 0]
    if k == 0 and zeros3:
        return rnd.choice(zeros3)
    if k == 1 and js is not None:
        return crt([three(0)] + [zeroish(p, js[p], zm) for p in P])
    if k == 2:
        return crt([three(0)] + [rnd.randrange(p ** bexp[p]) for p in P])
    r = [three(0)] + [rnd.choice([0, rnd.randrange(p ** bexp[p]), p * rnd.randrange(p ** (bexp[p] - 1))]) for p in P]
    return crt(r)


def gen_deep():
    """deeper levels of a prime p with p^2 | L': classes of three or five equal elements, fans, pairs, singles;
    an inner part; singles of the other primes; b1, b2 in the inner part or inside a class"""
    cand = [p for p in P if bexp[p] >= 2]
    p = rnd.choice(cand); i = P.index(p); b = bexp[p]
    kinds = ['none', 'single', 'pair', 'pairdeep', 'triple', 'five', 'fan', 'fan1', 'tripledeep']
    wts = [1, 4, 4, 3, 5, 2, 2, 1, 3]
    uniform = rnd.random() < 0.6
    k0 = rnd.choices(kinds, wts)[0]
    D0 = []  # p-parts with the residues of the other primes
    def other(zero=True):
        return [0 if (zero or rnd.random() < 0.7) else rnd.randrange(q ** bexp[q]) for q in P]
    for t in range(1, p):
        k = k0 if uniform else rnd.choices(kinds, wts)[0]
        u0 = rnd.randrange(p ** (b - 1))
        base = (t + p * u0) % p ** b
        if k == 'single': els = [base]
        elif k == 'pair': els = [base] * 2
        elif k == 'pairdeep': els = [base, (base + p * rnd.randrange(1, p)) % p ** b]
        elif k == 'triple': els = [base] * 3
        elif k == 'tripledeep': els = [(t + p * u) % p ** b for u in rnd.sample(range(p), 3)]
        elif k == 'five': els = [base] * 5
        elif k == 'fan': els = [(t + p * u) % p ** b for u in range(p)]
        elif k == 'fan1': els = [(t + p * u) % p ** b for u in range(p)] + [base] * 2
        else: els = []
        for e in els:
            r = other(zero=rnd.random() < 0.8); r[i] = e
            D0.append(r)
    inner = rnd.choice(['none', 'psingles', 'psingles', 'zeros', 'randp', 'ppairs', 'pfan'])
    if inner == 'psingles':
        for t in range(1, p):
            r = other(); r[i] = (p * t) % p ** b; D0.append(r)
    elif inner == 'zeros':
        for _ in range(rnd.randrange(1, 4)):
            D0.append(other())
    elif inner == 'randp':
        for _ in range(rnd.randrange(1, 5)):
            r = other(); r[i] = (p * rnd.randrange(p ** (b - 1))) % p ** b; D0.append(r)
    elif inner == 'ppairs':
        for t in range(1, p):
            r = other(); r[i] = (p * t) % p ** b; D0.append(r); D0.append(list(r))
    elif inner == 'pfan' and b >= 3:
        for t in range(1, p):
            r = other(); r[i] = (p * t) % p ** b; D0.append(r)
            if rnd.random() < 0.5:
                r = other(); r[i] = (p * p * t) % p ** b; D0.append(r)
    for q in P:
        if q != p and rnd.random() < 0.6:
            iq = P.index(q)
            jq = rnd.randrange(bexp[q])
            for t in range(1, q):
                r = other(); r[iq] = (q ** jq * t) % q ** bexp[q]
                if rnd.random() < 0.3:
                    r[i] = (p * p * rnd.randrange(p ** (b - 2))) % p ** b if b > 2 else 0
                D0.append(r)
    D = [crt([three(0)] + r) for r in D0]
    # the two marked elements
    where = rnd.choice(['inner0', 'inner0', 'innerp', 'class', 'classcopy', 'random'])
    if where == 'inner0': r1 = other()
    elif where == 'innerp':
        r1 = other(); r1[i] = (p * rnd.randrange(p ** (b - 1))) % p ** b
    elif where == 'class':
        r1 = other(); r1[i] = rnd.randrange(p ** b)
    elif where == 'classcopy' and D0:
        r1 = list(rnd.choice(D0))
    else:
        r1 = [rnd.randrange(q ** bexp[q]) for q in P]
    same = rnd.random() < 0.75
    if same: r2 = list(r1)
    else:
        r2 = list(r1); r2[i] = (r1[i] + p ** rnd.randrange(1, b + 1) * rnd.randrange(1, p)) % p ** b
        if rnd.random() < 0.3: r2 = [rnd.randrange(q ** bexp[q]) for q in P]
    return [crt([three(1)] + r1), crt([three(2)] + r2)] + D


def gen_comp():
    """values at composite e with p at rank 2: every class prime to p holds a pair (level 1 live), the inner part
    holds p*singles (level 2 live), and the singles of another prime q sit above p^2"""
    cand = [p for p in P if bexp[p] >= 2]
    p = rnd.choice(cand); i = P.index(p); b = bexp[p]
    others = [q for q in P if q != p]
    D0 = []
    zero = lambda: [0 for q in P]
    kind0 = rnd.choices(['pair', 'pairdeep', 'quad', 'mixed'], [6, 2, 1, 2])[0]
    for t in range(1, p):
        k = kind0 if kind0 != 'mixed' else rnd.choice(['pair', 'pairdeep', 'single', 'pair'])
        base = (t + p * rnd.randrange(p ** (b - 1))) % p ** b
        els = {'pair': [base] * 2, 'quad': [base] * 4, 'single': [base],
               'pairdeep': [base, (base + p * rnd.randrange(1, p)) % p ** b]}[k]
        for e in els:
            r = zero(); r[i] = e; D0.append(r)
    lev = rnd.randrange(1, b)
    for t in range(1, p):
        if rnd.random() < 0.97:
            r = zero(); r[i] = (p ** lev * t) % p ** b; D0.append(r)
    for q in others:
        if rnd.random() < 0.9:
            iq = P.index(q); jq = rnd.randrange(bexp[q])
            for t in range(1, q):
                r = zero(); r[iq] = (q ** jq * t) % q ** bexp[q]; D0.append(r)
    D = [crt([three(0)] + r) for r in D0]
    r1 = zero()
    if rnd.random() < 0.3: r1[i] = (p ** rnd.randrange(1, b + 1) * rnd.randrange(p)) % p ** b
    r2 = list(r1)
    if rnd.random() < 0.2: r2[i] = (r1[i] + p ** rnd.randrange(1, b + 1) * rnd.randrange(1, p)) % p ** b
    D = [crt([three(1)] + r1), crt([three(2)] + r2)] + D
    if rnd.random() < 0.3:
        D = mutate(D)
    return D


def gen_fans():
    """the new case of Lemma 3 at a prime power: every class prime to p holds a fan (p elements, one in each
    subclass modulo p^2), or the class of b1 = b2 holds them and one more copy; p = 5 only (20 elements)"""
    p = 5; i = P.index(p); b = bexp[p]
    zero = lambda: [0 for q in P]
    D0 = []
    t2 = rnd.choice([None, None, 1, 2, 3, 4])
    for t in range(1, p):
        if t == t2: continue
        u0 = rnd.randrange(p ** (b - 2)) if b > 2 else 0
        for u in range(p):
            r = zero(); r[i] = (t + p * u + p * p * (u0 if rnd.random() < 0.8 else rnd.randrange(p ** (b - 2)) if b > 2 else 0)) % p ** b
            D0.append(r)
    r1 = zero()
    if t2 is not None:
        r1[i] = (t2 + p * rnd.randrange(p ** (b - 1))) % p ** b
        for _ in range(rnd.choice([1, 1, 3])):
            D0.append(list(r1))
    elif rnd.random() < 0.4:
        r1[i] = (p * rnd.randrange(p ** (b - 1))) % p ** b
    r2 = list(r1)
    if rnd.random() < 0.5:
        for t in range(1, p):
            if rnd.random() < 0.9:
                r = zero(); r[i] = (p * t) % p ** b; D0.append(r)
    D = [crt([three(0)] + r) for r in D0]
    return [crt([three(1)] + r1), crt([three(2)] + r2)] + D


def gen_random():
    n = rnd.randrange(2, 13)
    D = [crt([three(1)] + [rnd.randrange(q ** bexp[q]) for q in P])]
    D.append(crt([three(2)] + [rnd.randrange(q ** bexp[q]) for q in P]) if rnd.random() < 0.5
             else (D[0] + L // 3 ** a3 * pow(L // 3 ** a3, -1, 3)) % L)
    assert D[1] % 3 == 2
    pool = [crt([three(0)] + [rnd.randrange(q ** bexp[q]) for q in P]) for _ in range(rnd.randrange(1, 6))]
    for _ in range(n - 2):
        D.append(rnd.choice(pool) if rnd.random() < 0.6 else rand_el(D))
    return D


def mutate(D):
    D = list(D)
    for _ in range(rnd.choice([1, 1, 1, 2, 2, 3])):
        k = rnd.randrange(5)
        zi = [i for i, x in enumerate(D) if x % 3 == 0]
        if k == 0 or not zi:
            D.append(rand_el(D))
        elif k == 1 and len(zi) > 1:
            D.pop(rnd.choice(zi))
        elif k == 2:
            D.append(D[rnd.choice(zi)])
        else:
            i = rnd.randrange(len(D))
            p = rnd.choice(P)
            step = (L // p ** bexp[p]) * rnd.randrange(1, p ** bexp[p])   # changes the p-part only
            if k == 3:
                step = (L // p) * rnd.randrange(1, p)                    # changes the top digit of the p-part only
            D[i] = (D[i] + step * pow(3, 2 * a3 * 1, L) % L) % L if False else (D[i] + step) % L
            # step is a multiple of L/p^b, hence of 3^a3: the class modulo 3 is kept
    return D


stats = {}
fails = []
best = {}


def record(kind, D, full_limit=2 ** 17, k_limit=2 ** 22):
    n = rows(D)
    if n > k_limit:
        return None
    full = n <= full_limit
    r = analyse_S11(D, L, full=full)
    K = r['K']
    s = stats.setdefault(kind, dict(n=0, full=0, maxK=Fraction(0), Rn=0, hyp=0, maxK_R=Fraction(-1), maxK_hyp=Fraction(-1),
                                    minslackB=None, minslack_R=None, maxK_prim=Fraction(-1), eqSQ=0, maxK_nonsingle=Fraction(-1),
                                    maxpart_hyp=Fraction(-1), maxel=0, eqB=0))
    s['n'] += 1; s['maxel'] = max(s['maxel'], len(D))
    if K > s['maxK']:
        s['maxK'] = K
    if K == r['SQ']: s['eqSQ'] += 1
    prim = all(any(x % p for x in D) for p in P if bexp[p] >= 2)
    if prim and K > s['maxK_prim']: s['maxK_prim'] = K
    if not all(r['single'].values()) and K > s['maxK_nonsingle']: s['maxK_nonsingle'] = K
    bad = []
    if K > r['SQ']: bad.append('T')
    if K > r['boundE']: bad.append('E')
    if full:
        s['full'] += 1
        if K > r['boundB']: bad.append('B')
        if K > r['acc']: bad.append('ACC')
        if K == r['boundB']: s['eqB'] += 1
        sl = r['boundB'] - K
        if s['minslackB'] is None or sl < s['minslackB']: s['minslackB'] = sl
        for p in P:
            if r['part'][p] > f_(p): bad.append('TA%d' % p)
            if (r['part'][p] == f_(p)) != r['single'][p]: bad.append('EQ%d' % p)
            if not r['single'][p] and r['part'][p] > Fraction(3, 4) * f_(p): bad.append('TA34_%d' % p)
            if r['hyp3'][p]:
                if r['part'][p] > Fraction(137, 240) * f_(p): bad.append('L3_%d' % p)
                s['maxpart_hyp'] = max(s['maxpart_hyp'], r['part'][p] / f_(p))
        if r['R']:
            s['Rn'] += 1
            if K > s['maxK_R']: s['maxK_R'] = K
            if s['minslack_R'] is None or sl < s['minslack_R']: s['minslack_R'] = sl
        if any(r['hyp3'].values()):
            s['hyp'] += 1
            if K > s['maxK_hyp']: s['maxK_hyp'] = K
            b = r['SQ'] - Fraction(40768, 100000) * min(f_(p) for p in P if r['hyp3'][p])
            # (Lemma 3 + the accounting: K <= SQ(P) - 0.40768 f_p for every p with the hypothesis of Lemma 3)
            if K > r['SQ'] - Fraction(40768, 100000) * max(f_(p) for p in P if r['hyp3'][p]): bad.append('HYP')
    if bad:
        fails.append((bad, kind, D))
        print('FAILURE', bad, kind, L, D, K, flush=True)
    for key, val in (('all', K), ('prim', K if prim else None), ('hyp', K if full and any(r['hyp3'].values()) else None),
                     ('R', K if full and r['R'] else None), ('nonsingle', K if not all(r['single'].values()) else None)):
        if val is not None and (key not in best or val > best[key][0]):
            best[key] = (val, list(D))
    global last
    last = r
    return K


last = None
MODE = sys.argv[4] if len(sys.argv) > 4 else ''
seeds_R = []
t0 = time.time()
phase = [('family', gen_family, 0.15), ('deep', gen_deep, 0.2), ('random', gen_random, 0.05)]
if len(P) >= 2 and any(bexp[p] >= 2 for p in P): phase.append(('comp', gen_comp, 0.22))
if 5 in P and bexp[5] >= 2: phase.append(('fans', gen_fans, 0.12))
if MODE == 'familyonly': phase = [('family-no-extras', lambda: gen_family(extra=False), 1.0)]
if MODE == 'compclimb': phase = [('comp', gen_comp, 0.25)]
for name, g, share in phase:
    t1 = time.time()
    while time.time() - t1 < BUDGET * share:
        try:
            D = g()
        except Exception as ex:
            print('generator error', name, repr(ex)); raise
        if len(D) < 2: continue
        record(name, D, full_limit=2 ** 22 if name in ('comp', 'fans') else 2 ** 17)
        if MODE == 'compclimb' and last is not None and last.get('R'): seeds_R.append(list(D))
# climbing
t1 = time.time()
while time.time() - t0 < BUDGET and MODE != 'familyonly':
    if MODE == 'compclimb':
        if not seeds_R: break
        D = list(rnd.choice(seeds_R))
        K = record('compclimb', D, full_limit=2 ** 22)
        for step in range(40):
            if time.time() - t0 > BUDGET: break
            E = mutate(D)
            if len(E) > 30 or rows(E) > 2 ** 21: continue
            KE = record('compclimb', E, full_limit=2 ** 22)
            if KE is not None and last.get('R') and KE >= K:
                D, K = E, KE
        continue
    start = rnd.choice([gen_family, gen_deep] + ([gen_comp] if len(P) >= 2 and any(bexp[p] >= 2 for p in P) else []))
    D = start()
    K = record('climb', D)
    if K is None: continue
    for step in range(60):
        if time.time() - t0 > BUDGET: break
        E = mutate(D)
        if len(E) > 24 or rows(E) > 2 ** 16: continue
        KE = record('climb', E)
        if KE is not None and (KE >= K or rnd.random() < 0.05):
            D, K = E, KE

print('modulus', L, 'primes of L\'', P, 'SQ(P) =', SQ_of(P), float(SQ_of(P)), 'seed', seed, 'seconds', round(time.time() - t0))
for kind, s in stats.items():
    print(kind, {k: (str(v) if isinstance(v, Fraction) else v) for k, v in s.items()})
for key, (val, D) in best.items():
    print('best', key, val, float(val), 'elements', len(D), sorted(D))
print('failures:', len(fails))
