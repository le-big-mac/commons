# Referee's builders and runs.  usage: tt.py MODE SEED SECONDS
# modes: x18 (eighteen elements, a signing made bad at two two-prime divisors), x16 (the same for sixteen: Lemma U16 probed),
#        h18 (eighteen: full groups at 5, incl. (4,4,4,3,3)), e20 (twenty on moduli prime to 15, by structures), n20 (twenty: the five lists at 5)
import sys, time, random, itertools
import rc, chk

mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed); t0 = time.time()

# ---------- signed multisets on Z_p x Z_q bad at pq:  f(a,b) = u(a) + w(b)
def gen_uw(p, q, m):
    u = [0] * p; w = [0] * q
    for _ in range(rng.choice((0, 1, 1, 2, 2, 3))): u[rng.randrange(p)] += rng.choice((1, -1, 1, -1, 2, -2))
    for _ in range(rng.choice((0, 1, 1, 2, 2, 3))): w[rng.randrange(q)] += rng.choice((1, -1, 1, -1, 2, -2))
    cells = []
    for a in range(p):
        for b in range(q):
            f = u[a] + w[b]
            cells += [(a, b, 1 if f > 0 else -1)] * abs(f)
    k = len(cells)
    if k == 0 or k > m or (m - k) % 2: return None
    for _ in range((m - k) // 2):
        if rng.random() < .5 and cells: a, b, _s = rng.choice(cells)
        else: a, b = rng.randrange(p), rng.randrange(q)
        cells += [(a, b, 1), (a, b, -1)]
    if sum(c[2] for c in cells) == 0: return None
    return cells

def pool(p, q, m, tries):
    out = {}
    for _ in range(tries):
        c = gen_uw(p, q, m)
        if c: out[tuple(sorted(c))] = c
    return list(out.values())

def combine_coprime(X, Y, mods):
    xs = {1: [c for c in X if c[2] == 1], -1: [c for c in X if c[2] == -1]}
    ys = {1: [c for c in Y if c[2] == 1], -1: [c for c in Y if c[2] == -1]}
    if len(xs[1]) != len(ys[1]): return None
    B = []
    for s in (1, -1):
        rng.shuffle(ys[s])
        B += [rc.crt([x[0], x[1], y[0], y[1]], mods) for x, y in zip(xs[s], ys[s])]
    return B

def marg(X):
    d = {}
    for a, b, s in X: d.setdefault(a, [0, 0])[0 if s == 1 else 1] += 1
    return d

def combine_shared(X, Y, p, q, s2):
    """X on (p,q), Y on (p,s2): the same prime p; elements matched within equal (residue modulo p, sign) after sorting the classes"""
    mx, my = marg(X), marg(Y)
    kx = sorted(((tuple(v), a) for a, v in mx.items())); ky = sorted(((tuple(v), a) for a, v in my.items()))
    if [k[0] for k in kx] != [k[0] for k in ky]: return None
    perm = {ya: xa for (_, xa), (_, ya) in zip(kx, ky)}
    B = []
    for a in mx:
        for s in (1, -1):
            xs = [c for c in X if c[0] == a and c[2] == s]; ys = [c for c in Y if perm[c[0]] == a and c[2] == s]
            assert len(xs) == len(ys)
            rng.shuffle(ys)
            B += [rc.crt([a, x[1], y[1]], [p, q, s2]) for x, y in zip(xs, ys)]
    return B

def run_cross(m):
    pairs = [(5, 7), (5, 11), (5, 13), (7, 11), (7, 13), (11, 13), (5, 17), (7, 17)]
    pools = {pq: pool(pq[0], pq[1], m, 60000) for pq in pairs}
    print("pools (two-prime modulus: number of signed multisets; absolute sums met):",
          {pq[0] * pq[1]: (len(v), sorted(set(abs(sum(c[2] for c in X)) for X in v))) for pq, v in pools.items()}, flush=True)
    st = chk.new18(); fails16 = {}; n16 = 0; nmade = {'coprime': 0, 'shared prime': 0}
    for pq in pairs: pools[pq] = pools[pq] + [[(a, b, -s) for a, b, s in X] for X in pools[pq]]
    byplus = {pq: {} for pq in pairs}; bymarg = {}
    for pq in pairs:
        for X in pools[pq]:
            byplus[pq].setdefault(sum(1 for c in X if c[2] == 1), []).append(X)
            for pos in (0, 1):
                d = {}
                for c in X: d.setdefault(c[pos], [0, 0])[0 if c[2] == 1 else 1] += 1
                bymarg.setdefault((pq, pq[pos], tuple(sorted(tuple(v) for v in d.values()))), []).append(X)
    while time.time() - t0 < secs:
        pq, rs = rng.sample(pairs, 2)
        if not pools[pq] or not pools[rs]: continue
        X = rng.choice(pools[pq])
        sh = set(pq) & set(rs)
        if not sh:
            cands = byplus[rs].get(sum(1 for c in X if c[2] == 1), [])
        else:
            p0 = list(sh)[0]; pos = pq.index(p0); d = {}
            for c in X: d.setdefault(c[pos], [0, 0])[0 if c[2] == 1 else 1] += 1
            cands = bymarg.get((rs, p0, tuple(sorted(tuple(v) for v in d.values()))), [])
        if not cands: continue
        Y = rng.choice(cands)
        if not sh:
            B = combine_coprime(X, Y, [pq[0], pq[1], rs[0], rs[1]]); n = pq[0] * pq[1] * rs[0] * rs[1]; kind = 'coprime'
        else:
            p = sh.pop(); q = [x for x in pq if x != p][0]; s2 = [x for x in rs if x != p][0]
            Xp = X if pq[0] == p else [(b, a, s) for a, b, s in X]; Yp = Y if rs[0] == p else [(b, a, s) for a, b, s in Y]
            B = combine_shared(Xp, Yp, p, q, s2); n = p * q * s2; kind = 'shared prime'
        if B is None: continue
        nmade[kind] += 1
        if m == 18: chk.check18(B, n, st)
        else:
            ds, cl = chk.classes(B, n); n16 += 1
            for Dall, s, cnt in cl:
                D = [d for d in Dall if d > 1 and d % 3 != 0]
                if s == 0 or not D: continue
                Mi = chk.minimal(D)
                if len(Mi) >= 2:
                    k = (tuple(sorted(Mi)), abs(s)); fails16[k] = fails16.get(k, 0) + cnt
                    if fails16[k] == cnt: print("SIXTEEN: no least divisor:", n, B, "sum", s, "bad at", D, flush=True)
    if m == 18: print("mode x18 seed", seed, ":", nmade, "; all assertions passed;", st)
    else: print("mode x16 seed", seed, ":", n16, "multisets of sixteen elements", nmade, "; signings outside sum 0 with two minimal divisors prime to 3 (Lemma U16 says none):", fails16)

# ---------- structured residues
def palette(units, P, full=None):
    """residues modulo P for the units: k distinct values, each used"""
    k = full if full else rng.randint(1, min(P, units))
    vals = rng.sample(range(P), k)
    r = vals + [rng.choice(vals) for _ in range(units - k)]
    rng.shuffle(r); return r[:units]

def sub5(size):
    """digits at the next level of 5 for a class of the given size"""
    menu = {6: [(2, 1, 1, 1, 1), (6,), (4, 2), (2, 2, 2), (3, 3), (2, 2, 1, 1)], 8: [(4, 1, 1, 1, 1), (3, 2, 1, 1, 1), (2, 2, 2, 1, 1), (8,), (2, 1, 1, 1, 1, 'x'), (4, 4), (6, 2), (2, 2, 2, 2)],
            4: [(4,), (2, 2), (1, 1, 1, 1), (3, 1)], 2: [(2,), (1, 1)], 3: [(3,), (2, 1), (1, 1, 1)], 10: [(10,), (2, 2, 2, 2, 2), (6, 1, 1, 1, 1), (4, 2, 2, 1, 1)], 12: [(12,), (4, 2, 2, 2, 2)]}
    ch = rng.choice(menu.get(size, [(size,)]))
    if ch == (2, 1, 1, 1, 1, 'x'): return [0, 0, 1, 2, 3, 4, None, None]      # None: a pair in another group at the next level
    dg = []
    for j, c in enumerate(ch): dg += [j] * c
    return dg

def build5(m, sizes, n5pow, rest):
    """m elements, one full group with the given sizes at level i of 5 (i = 1 or 2 if 25 | modulus), a deeper level inside the classes if there is room"""
    i = rng.randint(1, max(1, n5pow - 1)) if n5pow > 1 else 1
    base = rng.randrange(5 ** (i - 1))
    r5 = []
    cls = rng.sample(range(5), 5)
    for c, sz in zip(cls, sizes):
        dg = sub5(sz) if n5pow > i else [0] * sz
        deep = (None in dg) and n5pow > i + 1
        for d in dg:
            x = base + 5 ** (i - 1) * c
            if n5pow > i:
                if deep: x += (5 ** i) if d is None else (5 ** (i + 1) * d)
                else: x += 5 ** i * (0 if d is None else d)
            r5.append(x % 5 ** n5pow)
    # pairs coupling: sort so that equal residues modulo 5^n5pow are adjacent, then couple neighbours
    order = sorted(range(m), key=lambda t: (r5[t], rng.random()))
    coupled = rng.random() < .7
    res = [[r5[t]] for t in order]
    for P in rest:
        if coupled:
            pr = palette((m + 1) // 2, P, full=(P if (P <= (m + 1) // 2 and rng.random() < .6) else None))
            col = [pr[t // 2] for t in range(m)]
            for t in range(m):
                if rng.random() < .06: col[t] = rng.randrange(P)
        else:
            col = palette(m, P, full=(P if (P <= m and rng.random() < .6) else None))
        for t in range(m): res[t].append(col[t])
    mods = [5 ** n5pow] + rest
    return [rc.crt(r, mods) for r in res], rc.crt([0] * len(mods), mods) or (5 ** n5pow) * __import__('math').prod(rest)

def run_h(m):
    st = chk.new18() if m == 18 else chk.new20()
    if m == 18: lists = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (4, 4, 4, 3, 3), (4, 4, 4, 3, 3), (10, 2, 2, 2, 2), (6, 6, 4, 1, 1), (5, 5, 4, 2, 2)]
    else: lists = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2), (8, 6, 2, 2, 2), (8, 4, 4, 2, 2), (10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (8, 8, 2, 1, 1)]
    rests = [[7], [7], [49], [7, 11], [7, 13], [11], [13], [7, 11, 13], [7], [49, 11]]
    while time.time() - t0 < secs:
        sizes = rng.choice(lists); n5pow = rng.choice((1, 2, 2, 3)); rest = rng.choice(rests)
        n = 5 ** n5pow
        for P in rest: n *= P
        if n > 9000: continue                      # larger moduli: the table of x^k modulo Phi_d takes minutes (first run with seed 31 was ended for it)
        B, _ = build5(m, sizes, n5pow, rest)
        if m == 18:
            if sizes == (4, 4, 4, 3, 3) and rng.random() < .7:      # the residues of the proof of Lemma V18 at 7, or the heavy structure of 7
                B = v18_special(n5pow, rest)
            chk.check18(B, n, st)
        else: chk.check20(B, n, st)
    print("mode", mode, "seed", seed, ": all assertions passed;", st)

def v18_special(n5pow, rest):
    P7 = rest[0] if rest[0] in (7, 49) else 7
    i = rng.randint(1, n5pow); base = rng.randrange(5 ** (i - 1)); cls = rng.sample(range(5), 5)
    R3 = rng.sample(range(7), 3); R4 = [c for c in range(7) if c not in R3]
    els = []
    kind = rng.random(); up = rng.random() < .5
    heavy7 = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]; rng.shuffle(heavy7)
    t = 0
    for c, sz in zip(cls, (4, 4, 4, 3, 3)):
        for k in range(sz):
            r5 = (base + 5 ** (i - 1) * c + 5 ** i * rng.randrange(5 ** (n5pow - i))) % 5 ** n5pow
            if kind < .5: r7 = (R4 if sz == 4 else R3)[k]
            else: r7 = heavy7[t]
            if P7 == 49: r7 = (7 * r7 + 3) if up else (r7 + 7 * ((t * 3) % 7))
            row = [r5, r7 % P7] + [rng.randrange(P) for P in rest[1:]] if rest[0] in (7, 49) else [r5] + [rng.randrange(P) for P in rest]
            els.append(row); t += 1
    mods = [5 ** n5pow] + rest
    return [rc.crt(r, mods) for r in els]

# ---------- twenty elements on moduli prime to 15
def pat7(r, c0):
    oth = [c for c in range(7) if c != c0]
    pr = lambda k: [x for _ in range(k) for x in [rng.randrange(7)] * 2]
    if r == 1: return [c0]
    if r in (3, 5, 7, 9): return [c0] * r if rng.random() < .5 else [c0] + pr((r - 1) // 2)
    if r == 6: return oth
    if r == 8:
        if rng.random() < .5: return [c0, c0] + oth
        c1 = rng.choice(oth); return [c1] * 3 + [c for c in oth if c != c1]
    if r == 10:
        z = rng.random(); c1 = rng.choice(oth); rest5 = [c for c in oth if c != c1]
        if z < .4: return [c0] * 4 + oth
        if z < .7: return [c1] * 5 + rest5
        return [c0, c0] + [c1] * 3 + rest5
    return [rng.randrange(7) for _ in range(r)]

def out7(R):
    if R == 7: return list(range(7))
    if R == 9:
        c = rng.randrange(7); return [c] * 3 + [x for x in range(7) if x != c]
    if rng.random() < .5: return [rng.randrange(7)] * R
    return [x for _ in range(R // 2) for x in [rng.randrange(7)] * 2] + [rng.randrange(7)] * (R % 2)

K11 = [((3,) + (1,) * 10, 7), ((1,) * 11, 9), ((6,) + (1,) * 10, 4), ((6, 3) + (1,) * 9, 2), ((8,) + (1,) * 10, 2), ((6, 3, 3) + (1,) * 8, 0),
       ((6, 5) + (1,) * 9, 0), ((8, 3) + (1,) * 9, 0), ((10,) + (1,) * 10, 0), ((4,) + (1,) * 10, 6), ((5,) + (1,) * 10, 5), ((7, 3) + (1,) * 9, 1), ((5, 5) + (1,) * 9, 1)]
K13 = [((1,) * 13, 7), ((6,) + (1,) * 12, 2), ((8,) + (1,) * 12, 0), ((6, 3) + (1,) * 11, 0), ((3, 3) + (1,) * 11, 3), ((5, 3) + (1,) * 11, 1), ((4,) + (1,) * 12, 4)]
K17 = [((4,) + (1,) * 16, 0), ((3, 2) + (1,) * 15, 0), ((2, 2, 2) + (1,) * 14, 0), ((2,) + (1,) * 16, 2), ((1,) * 17, 3)]
K19 = [((2,) + (1,) * 18, 0), ((1,) * 19, 1)]
S7 = [((4, 4, 4, 2, 2, 2, 2), None, 0), ((6, 4, 2, 2, 2, 2, 2), None, 0), ((8, 2, 2, 2, 2, 2, 2), None, 0), ((6, 2, 2, 2, 2, 2, 2), None, 2), ((4, 4, 2, 2, 2, 2, 2), None, 2), ((4, 2, 2, 2, 2, 2, 2), None, 4), ((2,) * 7, None, 6),
      ((7,) + (1,) * 6, (1,) * 7, 0), ((5, 3) + (1,) * 5, (1,) * 7, 0), ((3, 3, 3) + (1,) * 4, (1,) * 7, 0), ((5,) + (1,) * 6, (3,) + (1,) * 6, 0), ((3, 3) + (1,) * 5, (3,) + (1,) * 6, 0),
      ((5,) + (1,) * 6, (1,) * 7, 2), ((3, 3) + (1,) * 5, (1,) * 7, 2), ((3,) + (1,) * 6, (3,) + (1,) * 6, 2), ((3,) + (1,) * 6, (1,) * 7, 4), ((1,) * 7, (1,) * 7, 6)]

def build_q(q, sizes, R, extra):
    """one full group with the given sizes at a level of q (level 2 if R > 0), R elements outside in another class modulo q; residues modulo 7 by the plan; extra: other moduli"""
    lev2 = R > 0 or rng.random() < .2
    c0 = rng.randrange(7); rows = []
    subs = rng.sample(range(q), q)
    for j, sz in enumerate(sizes):
        p7 = pat7(sz, c0)
        for k in range(sz):
            rq = (3 + q * subs[j]) if lev2 else subs[j]
            rows.append([rq, p7[k]])
    if R > 0:
        o7 = out7(R)
        if R == 9 and rng.random() < .4: o7 = list(range(7)) + [rng.randrange(7)] * 2; split = [0] * 7 + [1] * 2
        elif R % 2 == 0: split = [t // 2 if rng.random() < .5 else 0 for t in range(R)] if rng.random() < .5 else [0] * R
        else: split = [0] * R
        for k in range(R): rows.append([4 + q * split[k], o7[k]])
    mods = [q * q if lev2 else q, 7]
    nfree = rng.choice((0, 0, 1, 2))
    for _ in range(nfree):
        t = rng.randrange(len(rows)); rows[t][1] = rng.randrange(7)
    for P in extra:
        single = rng.randrange(P)
        col = [single if rng.random() < .8 else rng.randrange(P) for _ in rows]
        for r, c in zip(rows, col): r.append(c)
        mods.append(P)
    if rng.random() < .25:      # level 2 of 7: all in one class modulo 7, the plan one level up
        for r in rows: r[1] = 2 + 7 * r[1]
        mods[1] = 49
    n = 1
    for P in mods: n *= P
    return [rc.crt(r, mods) for r in rows], n

def build_7(st3, extra):
    g1, g2, R = st3
    lev2 = (g2 is not None) or R > 0 or rng.random() < .2
    rows = []
    cl = rng.sample(range(7), 7)
    for gi, g in enumerate([g1] + ([g2] if g2 else [])):
        for j, sz in enumerate(g):
            for k in range(sz): rows.append([(gi + 7 * cl[j]) if lev2 else cl[j]])
    if R:
        sp = [t // 2 for t in range(R)] if rng.random() < .5 else [0] * R
        for k in range(R): rows.append([3 + 7 * sp[k]])
    mods = [49 if lev2 else 7]
    for P in extra:
        if rng.random() < .5: col = palette(len(rows), P, full=(P if P <= len(rows) and rng.random() < .7 else None))
        else:
            pr = palette(10, P, full=(P if P <= 10 and rng.random() < .5 else None)); col = [pr[t // 2] for t in range(len(rows))]
        for r, c in zip(rows, col): r.append(c)
        mods.append(P)
    n = 1
    for P in mods: n *= P
    return [rc.crt(r, mods) for r in rows], n

def both_11_13():
    """the referee's multiset on Z_1001: fourteen elements in one class modulo 7 and one in each other class; kinds 11 and 13 together"""
    c = rng.randrange(7); oth = [x for x in range(7) if x != c]
    s13 = rng.sample(range(13), 13); s11 = rng.sample(range(11), 11)
    rows = []
    # elements 0..13 in the class c modulo 7; elements 14..19 the others
    # modulo 13: twelve single elements among 0..13 (all but two), T13 = the two + the six others
    t13 = rng.sample(range(14), 2); t11 = rng.sample(range(14), 4)
    i13 = 1; i11 = 1
    for t in range(14):
        r13 = s13[0] if t in t13 else s13[i13]; i13 += (t not in t13)
        r11 = s11[0] if t in t11 else s11[i11]; i11 += (t not in t11)
        rows.append([c, r11, r13])
    for o in oth: rows.append([o, s11[0], s13[0]])
    return [rc.crt(r, [7, 11, 13]) for r in rows], 1001

def two7(extra):
    """two live levels of 7: H full at level 1 with a class K0 of seven to ten elements that holds a full group at level 2"""
    k0 = rng.choice((7, 8, 8, 9, 10))
    restsz = []
    left = 20 - k0
    for j in range(6):
        mn = 1 if rng.random() < .15 else 2
        sz = mn if j < 5 else None
        restsz.append(mn)
    # distribute what is left
    sizes = [k0] + [1] * 6; left = 20 - k0 - 6
    while left > 0:
        j = rng.randrange(1, 7); sizes[j] += 1; left -= 1
    rows = []
    for j, sz in enumerate(sizes):
        if j == 0:
            up = list(range(7)) + [rng.randrange(7) for _ in range(sz - 7)]
        else:
            u = rng.randrange(7); up = [u] * sz if rng.random() < .8 else [rng.randrange(7) for _ in range(sz)]
        for k in range(sz): rows.append([j + 7 * up[k]])
    mods = [49]
    for P in extra:
        if rng.random() < .5: col = palette(20, P)
        else:
            col = [rng.randrange(P)] * 20
            for t in range(20):
                if rng.random() < .3: col[t] = rng.randrange(P)
        for r, c in zip(rows, col): r.append(c)
        mods.append(P)
    n = 1
    for P in mods: n *= P
    return [rc.crt(r, mods) for r in rows], n

def run_e20():
    st = chk.new20(); made = {}
    by = {}
    while time.time() - t0 < secs:
        z = rng.random()
        if z < .30:
            sizes, R = rng.choice(K11[:9] * 3 + K11[9:]);
            if R < 0: continue
            B, n = build_q(11, sizes, R, rng.choice(([], [], [13], [5][:0])) ); kind = ('11', sizes[:3], R)
        elif z < .45:
            sizes, R = rng.choice(K13[:4] * 3 + K13[4:]); B, n = build_q(13, sizes, R, rng.choice(([], [], [11]))); kind = ('13', sizes[:3], R)
        elif z < .52:
            sizes, R = rng.choice(K17); B, n = build_q(17, sizes, R, rng.choice(([], [11], [13]))); kind = ('17', sizes[:3], R)
        elif z < .57:
            sizes, R = rng.choice(K19); B, n = build_q(19, sizes, R, rng.choice(([], [11], [13]))); kind = ('19', sizes[:3], R)
        elif z < .80:
            s3 = rng.choice(S7); B, n = build_7(s3, rng.choice(([], [11], [13], [11], [11, 13], [17]))); kind = ('7', s3[0][:3], s3[1] is not None, s3[2])
        elif z < .90:
            B, n = both_11_13(); kind = ('11 and 13 together',)
            if rng.random() < .3:
                t = rng.randrange(20); B[t] = rng.randrange(n)
        else:
            B, n = two7(rng.choice(([], [11], [13], [5], [11], [5, 11]))); kind = ('two levels of 7',)
        if len(B) != 20: continue
        E, k7, k11, k13, npr = chk.check20(B, n, st)
        b = by.setdefault(kind, [0, 0, 0, 0, 0]); b[0] += 1; b[1] = max(b[1], E); b[2] = max(b[2], k7); b[3] = max(b[3], k11); b[4] = max(b[4], k13)
    print("mode e20 seed", seed, ": all assertions passed;", st)
    print("by builder (multisets, largest |E|, largest kind 7, kind 11, kind 13):")
    for k in sorted(by, key=str): print("  ", k, by[k])

if mode == 'x18': run_cross(18)
elif mode == 'x16': run_cross(16)
elif mode == 'h18': run_h(18)
elif mode == 'n20': run_h(20)
elif mode == 'e20': run_e20()
print("seconds", round(time.time() - t0))
