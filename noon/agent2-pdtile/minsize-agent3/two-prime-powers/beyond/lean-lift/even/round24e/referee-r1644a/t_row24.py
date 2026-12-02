# Built multisets of twenty-four elements with first split (16,4,4): heavy lists with every kind of placement, second
# levels of 5 inside the classes, structures at 7; every clause asserted by rowlib.analyze.  Stops by the clock.
import sys, random, time
import refcnt as rc, rowlib as rl, rformulas as rf
from itertools import product
seed = int(sys.argv[1]); budget = float(sys.argv[2]); random.seed(seed)
out = open('t_row24-%d.out' % seed, 'w')
LISTS = list(rf.N24.keys())
V4 = [v for v in product(range(5), repeat=5) if sum(v) == 4]
D6 = [0, 0, 2, 3, 83, 87, 91, 164, 246, 249, 262, 325, 325, 326, 334, 343]
BEST = [x for x in [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319] for _ in range(2)]

_PC = {}
def placements(s, kind):
    if s not in _PC:
        P = [(y, z) for y in V4 for z in V4 if all(y[t] + z[t] <= s[t] for t in range(5))]
        Q = [p for p in P if rf.even_proper(s, p[0]) and rf.even_proper(s, p[1])]   # F is largest among these (ref_arith.out)
        fv = [rf.F(s, *p) for p in Q]; m = max(fv)
        _PC[s] = (P, [p for p, f in zip(Q, fv) if f == m])
    P = _PC[s][0]
    if kind == 'maxF':
        return random.choice(_PC[s][1])
    if kind == 'bothheavy':
        Q = [p for p in P if rf.even_proper(s, p[0]) and rf.even_proper(s, p[1])]
        return random.choice(Q)
    if kind == 'oneheavy':
        Q = [p for p in P if rf.even_proper(s, p[0]) != rf.even_proper(s, p[1])]
        return random.choice(Q)
    if kind == 'maxK':
        Q = [p for p in P if not rf.even_proper(s, p[1])]
        m = max(rf.K(tuple(s[t] - p[1][t] for t in range(5))) for p in Q)
        return random.choice([p for p in Q if rf.K(tuple(s[t] - p[1][t] for t in range(5))) == m])
    return random.choice(P)

def spread(k, mode):
    """k elements of one class modulo 5: their second digits (classes modulo 25)"""
    if mode == 'one': return [0] * k
    if mode == 'rand': return [random.randrange(5) for _ in range(k)]
    # laid: fill the five subclasses as evenly odd/even as possible: (1,1,1,1,1) first, the rest into one or by twos
    if k < 5: return [random.randrange(5)] * k if random.random() < .5 else [0] * k
    d = list(range(5)); rest = k - 5
    if mode == 'laid1': d += [0] * rest                      # (1+rest,1,1,1,1)
    else:
        j = 0
        while rest >= 2: d += [j % 5, j % 5]; rest -= 2; j += 1
        d += [0] * rest
    random.shuffle(d); return d

def build(s, y, z, n3, lvl2, seven, three):
    """positions: for each class t: C_t, Y_t, Z_t elements; returns n, C, Y, Z"""
    mods = [n3]; 
    five = 25 if lvl2 != 'none' else 5
    mods.append(five)
    if seven != 'none': mods.append(7)
    cls5 = random.sample(range(5), 5)
    items = []   # (role, residue mod five)
    for t in range(5):
        k = s[t]
        roles = ['C'] * (s[t] - y[t] - z[t]) + ['Y'] * y[t] + ['Z'] * z[t]
        random.shuffle(roles)
        if lvl2 == 'none': dig = [0] * k
        else:
            m = lvl2 if lvl2 != 'mix' else random.choice(['one', 'rand', 'laid1', 'laid2'])
            dig = spread(k, m)
        for r, dg in zip(roles, dig): items.append((r, cls5[t] + 5 * dg if five == 25 else cls5[t]))
    Cs = [it for it in items if it[0] == 'C']; Ys = [it for it in items if it[0] == 'Y']; Zs = [it for it in items if it[0] == 'Z']
    # the 3-part
    if three == 'best' and n3 == 243: c3 = [b % 243 for b in BEST]
    elif three == 'd6' and n3 >= 81: c3 = [(3 * b) % n3 for b in D6]
    else: c3 = [3 * random.randrange(n3 // 3) for _ in range(16)] if n3 > 3 else [0] * 16
    random.shuffle(c3)
    y3 = [1 + 3 * random.randrange(n3 // 3)] * 4 if (n3 > 3 and random.random() < .7) else [1 + 3 * (random.randrange(n3 // 3) if n3 > 3 else 0) for _ in range(4)]
    z3 = [2 + 3 * random.randrange(n3 // 3)] * 4 if (n3 > 3 and random.random() < .7) else [2 + 3 * (random.randrange(n3 // 3) if n3 > 3 else 0) for _ in range(4)]
    # the 7-part
    allit = Cs + Ys + Zs
    if seven == 'rand': r7 = [random.randrange(7) for _ in range(24)]
    elif seven == 'few': 
        pool = random.sample(range(7), 3); r7 = [random.choice(pool) for _ in range(24)]
    elif seven == 'heavy':
        sizes = random.choice([(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (8,4,4,2,2,2,2), (6,6,4,2,2,2,2)])
        r7 = [c for c, k in zip(random.sample(range(7), 7), sizes) for _ in range(k)]; random.shuffle(r7)
    elif seven == 'A':   # the twenty elements of A = C + Y one full group (4,4,4,2,2,2,2), Z anywhere
        r = [c for c, k in zip(random.sample(range(7), 7), (4,4,4,2,2,2,2)) for _ in range(k)]; random.shuffle(r)
        r7 = r + [random.randrange(7) for _ in range(4)]
    elif seven == 'Asingle':  # A with single elements at 7: (14 or 13 in one class, six singles)
        c7 = random.sample(range(7), 7); r = [c7[0]] * 14 + c7[1:7]; random.shuffle(r)
        r7 = r + [random.randrange(7) for _ in range(4)]
    else: r7 = [0] * 24
    res3 = c3 + y3 + z3
    el = []
    for k, it in enumerate(allit):
        rs = [res3[k], it[1]] + ([r7[k]] if seven != 'none' else [])
        el.append(rc.crt(rs, mods))
    n = 1
    for m in mods: n *= m
    return n, el[:16], el[16:20], el[20:]

t0 = time.time(); nrun = 0; kinds = {}
summ = {}
while time.time() - t0 < budget:
    s = LISTS[nrun % 13]
    NHMODE = len(sys.argv) > 3 and sys.argv[3] == 'nh'      # second run: unions that are not heavy, second levels laid
    pk = ['maxF', 'bothheavy', 'oneheavy', 'maxK', 'any', 'any'][(nrun // 13) % 6] if not NHMODE else ['maxK', 'oneheavy', 'any'][(nrun // 13) % 3]
    try: y, z = placements(s, pk)
    except IndexError: y, z = placements(s, 'any')
    n3 = random.choice([3, 3, 9, 81, 243]) if not NHMODE else random.choice([3, 3, 9])
    lvl2 = random.choice(['none', 'mix', 'mix', 'laid1', 'laid2', 'rand']) if not NHMODE else random.choice(['mix', 'laid1', 'laid2', 'laid2'])
    seven = random.choice(['none', 'rand', 'few', 'heavy', 'A', 'Asingle']) if lvl2 != 'none' or n3 < 243 else random.choice(['heavy', 'A', 'few'])
    if n3 == 243 and lvl2 != 'none': seven = 'none'       # keep the modulus small
    three = random.choice(['best', 'd6', 'rand'])
    n, C, Y, Z = build(s, y, z, n3, lvl2, seven, three)
    name = 'list=%s kind=%s n3=%d lvl2=%s seven=%s three=%s' % (s, pk, n3, lvl2, seven, three)
    t1 = time.time()
    r = rl.analyze(n, C, Y, Z, name, out)
    nrun += 1
    print(nrun, 'n =', n, name, 'seconds', round(time.time() - t1, 1)); sys.stdout.flush()
    key = (r.get('s') and tuple(sorted(r['s'], reverse=True)))
    st = summ.setdefault(key, {'n': 0, 'maxSN': 0, 'maxout': 0, 'Fmet': 0, 'Fless': 0, 'nh': 0, 'maxNnh': (0, None), 'maxP5': (0, None), 'rest': 0, 'clb': 0, 'maxZ': 0, 'notpure_nh': 0})
    st['n'] += 1; st['maxSN'] = max(st['maxSN'], r['SN']); st['maxout'] = max(st['maxout'], r['out']); st['maxZ'] = max(st['maxZ'], r['ZC']); st['clb'] += int(r['clause_b'])
    if r['heavy']:
        if r['pureboth_outside_N'] == r['F']: st['Fmet'] += 1
        else: st['Fless'] += 1
        for nm in ('A', 'Ap'):
            if r[nm][0] == 'not heavy':
                st['nh'] += 1
                if r[nm][2] > st['maxNnh'][0]: st['maxNnh'] = (r[nm][2], (r[nm][1], 'nb', r[nm][5]))
                if r[nm][3] > st['maxP5'][0]: st['maxP5'] = (r[nm][3], (r[nm][1], 'K', r[nm][4]))
                st['notpure_nh'] = max(st['notpure_nh'], r['SN'])
            else: st['rest'] = max(st['rest'], r[nm][5])
print('multisets counted:', nrun, 'seconds', round(time.time() - t0, 1), '; no assertion failed')
for k, st in sorted(summ.items(), key=lambda kv: str(kv[0])):
    print(k, st)
