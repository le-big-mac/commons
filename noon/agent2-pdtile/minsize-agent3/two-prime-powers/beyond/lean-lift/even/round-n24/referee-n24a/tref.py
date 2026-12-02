"""Referee n24a, 1 December 2026: tests of Lemmas S24, F24, A24 and of clauses of C24 against exact counts (cntref.py).
usage: tref.py MODE MODULUS SEED SECONDS
MODE: four   multisets with one of the lists of 7 from the top as one full group at level 1 of 7; 11, 13, 17, 19 laid in forms
             that could give signings of their kinds (single elements laid into the large classes of the earlier primes)
      climb  the same starts, then moves of one residue modulo 11^a, 13, 17, 19; kept if |A(B)| does not fall
      f24    level 1 of 7 one full group of seven classes of at least two elements, a class of seven to twelve; deeper levels random
      s24    moduli with 23 (N_23 empty) and with 121 (no signing at a live second level of 11 above the first)
      c7     moduli with 5 and 7: |N_7 \\ F_0| against 13006 / 5832
Every REFUTATION is printed with its multiset; the run goes on."""
import sys, time, random
import numpy as np
from cntref import factor, divisors, bad_set, analyse, union, kinds, crt, structure, live_levels, level, classes

MODE = sys.argv[1]; N = int(sys.argv[2]); SEED = int(sys.argv[3]); SECONDS = float(sys.argv[4])
rnd = random.Random(SEED); F = factor(N); T0 = time.time()
PURE7 = {(4, 4, 4, 4, 4, 2, 2): 2048, (6, 4, 4, 4, 2, 2, 2): 1920, (6, 6, 4, 2, 2, 2, 2): 1800, (8, 4, 4, 2, 2, 2, 2): 1792,
         (8, 6, 2, 2, 2, 2, 2): 1680, (10, 4, 2, 2, 2, 2, 2): 1680, (12, 2, 2, 2, 2, 2, 2): 1584}
FOUR = list(PURE7)[:4]
bad = []          # refutations
def refute(what, B, extra=''):
    bad.append(what); print('REFUTATION', what, 'n =', N, 'B =', sorted(B), extra, flush=True)

def compositions(total, parts, least, rnd):
    """a random list of `parts` sizes of at least `least` with the given sum"""
    s = [least] * parts
    for _ in range(total - least * parts): s[rnd.randrange(parts)] += 1
    return sorted(s, reverse=True)

def lay(p, a, groups, order, rnd):
    """residues modulo p^a: groups = list of lists of sizes (the subclasses of one group at level a each); the elements are taken
    in the order `order`; the groups lie in different classes modulo p^(a-1)"""
    q0 = p ** (a - 1); bases = rnd.sample(range(q0), len(groups)); res = {}; pos = 0
    for g, sizes in enumerate(groups):
        digs = rnd.sample(range(p), len(sizes))
        for s, dg in zip(sizes, digs):
            for _ in range(s): res[order[pos]] = bases[g] + q0 * dg; pos += 1
    assert pos == len(order), (pos, groups)
    return [res[j] for j in range(len(order))]

def order_by(resid, q, rnd, mode):
    """elements with those of the largest classes modulo q first (mode 'big'), last ('small') or at random"""
    idx = list(range(len(resid)))
    if mode == 'rand': rnd.shuffle(idx); return idx
    cnt = {}
    for r in resid: cnt[r % q] = cnt.get(r % q, 0) + 1
    key = lambda j: (cnt[resid[j] % q], resid[j] % q)
    rnd.shuffle(idx); idx.sort(key=key, reverse=(mode == 'big'))
    return idx

def lay7(rnd, a, lists):
    L = rnd.choice(lists); digs = rnd.sample(range(7), 7); r = []
    for c, s in enumerate(L):
        cls = [digs[c]] * s
        if a >= 2:
            t = rnd.random()
            if s >= 7 and t < 0.6:      # a full group at level 2 inside the class
                sizes = compositions(s, 7, 1, rnd); d2 = rnd.sample(range(7), 7); sub = [d for d, z in zip(d2, sizes) for _ in range(z)]
            elif t < 0.8: sub = [rnd.randrange(7)] * s
            else:
                vals = [rnd.randrange(7) for _ in range(rnd.choice([1, 2, 2, 3]))]; sub = [rnd.choice(vals) for _ in range(s)]
            cls = [c0 + 7 * d for c0, d in zip(cls, sub)]
            if a >= 3: cls = [c0 + 49 * rnd.choice([0, 0, 0, 1, 2]) for c0 in cls]
        r += cls
    return L, r

def forms11(a):
    f = [('E0 (4,2^10)', [[4] + [2] * 10]), ('E0 (3,3,2^9)', [[3, 3] + [2] * 9])]
    if a >= 2:
        f += [('E0 (2^11)+2', [[2] * 11, [2]]), ('E0 (2^11)+1+1', [[2] * 11, [1, 1]]), ('(3,2^10)+1', [[3] + [2] * 10, [1]]),
              ('E2 (1^11),(1^11)+2', [[1] * 11, [1] * 11, [2]]), ('E2 (2,1^10),(1^11)+1', [[1] * 10 + [2], [1] * 11, [1]]),
              ('E2 (3,1^10),(1^11)', [[1] * 10 + [3], [1] * 11]), ('E2 (2,2,1^9),(1^11)', [[1] * 9 + [2, 2], [1] * 11]),
              ('E2 (2,1^10),(2,1^10)', [[1] * 10 + [2], [1] * 10 + [2]])]
    return f

def single_form(p, rnd, kmin, kmax, allow_out):
    """one full group of p with k single elements laid FIRST, the other classes of at least 2 (mostly at least 3), maybe elements outside"""
    for _ in range(1000):
        k = rnd.randint(kmin, kmax); rest = 24 - k; out = []
        if allow_out and rnd.random() < 0.3:
            R = rnd.choice([2, 4, 6, 7, 8]);
            if rest - R < 2 * (p - k): continue
            out = [R] if rnd.random() < 0.6 else compositions(R, 2, 1, rnd); rest -= R
        least = 3 if rest >= 3 * (p - k) and rnd.random() < 0.8 else 2
        if p - k == 0:
            if rest != 0: continue
            sizes = []
        else:
            if rest < least * (p - k): continue
            sizes = compositions(rest, p - k, least, rnd)
        g = [[1] * k + sizes]
        if out: g.append(out)
        return ('single k=%d %s out %s' % (k, sizes, out), g)
    raise ValueError

def make(rnd, lists7):
    res = {}; desc = []
    L, r7 = lay7(rnd, F.get(7, 0), lists7) if 7 in F else (None, None)
    prev = None
    if 7 in F: res[7 ** F[7]] = r7; prev = (r7, 7)
    if 5 in F:
        q = 5 ** F[5]; k = rnd.choice([1, 2, 3, 5]); vals = rnd.sample(range(5), k)
        res[q] = [rnd.choice(vals) + (5 * rnd.choice([0, 0, 1]) if F[5] > 1 else 0) for _ in range(24)]
    for p in (11, 13, 17, 19, 23):
        if p not in F: continue
        a = F[p]; t = rnd.random()
        mode = rnd.choice(['big', 'big', 'big', 'small', 'rand']) if prev else 'rand'
        order = order_by(prev[0], prev[1], rnd, mode) if prev else list(range(24))
        if p == 11 and t < 0.35:
            name, g = rnd.choice(forms11(a))
        elif t < 0.85:
            kmin = {11: 4, 13: 8, 17: 13, 19: 16, 23: 22}[p]; kmax = {11: 10, 13: 13, 17: 17, 19: 19, 23: 23}[p]
            if a == 1: kmax = min(kmax, p - 1)
            name, g = single_form(p, rnd, kmin, kmax, a >= 2)
        else:
            k = rnd.choice([1, 1, 2, 3]); name = 'few %d' % k; g = [compositions(24, k, 1, rnd)]
            if a >= 2: g = [[z] for z in g[0]] if rnd.random() < 0.5 else g
        if a >= 2 and len(g) == 1 and len(g[0]) == p and rnd.random() < 0.3:
            # the same full group at level 1 of p, second digits random (then a second level may be live)
            r1 = lay(p, 1, g, order, rnd); rp = [x + p * rnd.choice([0, 0, 1, 2]) for x in r1]
        else:
            rp = lay(p, a, g, order, rnd)
        res[p ** a] = rp; desc.append('%d: %s (%s)' % (p, name, mode))
        if p in (11, 13): prev = (rp, p ** a) if rnd.random() < 0.7 else prev
    mods = list(res); B = [crt([res[q][j] for q in mods], mods) for j in range(24)]
    return B, L, res, '; '.join(desc)

def form11(B):
    """the form of the first live level of 11: 'E5', 'E0/E2 ...' or None"""
    live = live_levels(B, N)
    if 11 not in live or not live[11]: return None, None
    a = live[11][0]; fulls, R = structure(B, 11, a)
    if len(fulls) == 1 and fulls[0][-1] == 1: return 'E5', (fulls, R)
    return 'other', (fulls, R)

def check_A(B, stats, tag=''):
    """the clauses of Lemma A24 (and of S24) for one multiset; returns |A(B)|"""
    res, live = analyse(B, N, with5=(5 in F))
    A = union([s for d, s in res.items() if d % 5]); kq = kinds(res, live, prime_to_5=True)
    assert len(A) == len(union(list(kq.values()))), 'F2 for A'
    a = {q: len(kq.get(q, [])) for q in (7, 11, 13, 17, 19, 23)}
    for q, b in ((7, 2048), (11, 252), (13, 76), (17, 6), (19, 2), (23, 0)):
        if a[q] > b: refute('A_%d = %d > %d' % (q, a[q], b), B, tag)
        stats['a%d' % q] = max(stats.get('a%d' % q, 0), a[q])
    if a[11] and a[13]: stats['A_11 and A_13 both non-empty (any multiset)'] = stats.get('A_11 and A_13 both non-empty (any multiset)', 0) + 1
    if len(A) > 2056: refute('|A| = %d > 2056' % len(A), B, tag)
    stats['A'] = max(stats.get('A', 0), len(A))
    l7 = live.get(7, [])
    s7 = structure(B, 7, l7[0]) if l7 else None
    f11, s11 = form11(B)
    is2056 = bool(s7 and s7 == (((4, 4, 4, 4, 4, 2, 2),), 0) and s11 and s11 == (((4,) + (2,) * 10,), 0))
    if len(A) > 2054 and not is2056: refute('|A| = %d > 2054 outside the structure' % len(A), B, tag)
    if is2056:
        stats['n2056'] = stats.get('n2056', 0) + 1
        if len(A) != 2056: refute('the structure has |A| = %d, not 2056' % len(A), B, tag)
    four = bool(s7 and len(s7[0]) == 1 and s7[1] == 0 and s7[0][0] in FOUR)
    if not four and len(A) > 2016: refute('|A| = %d > 2016 outside the four full groups' % len(A), B, tag)
    if four:
        stats['four'] = stats.get('four', 0) + 1
        p7 = len(res[7 ** l7[0]]); want = PURE7[s7[0][0]]
        if p7 != want: refute('pure7 = %d, list number %d' % (p7, want), B, tag)
        if a[7] != p7: refute('A_7 = %d but pure7 = %d' % (a[7], p7), B, tag)
        ex = len(A) - p7; stats['excess'] = max(stats.get('excess', 0), ex)
        stats.setdefault('excess values', set()).add(ex)
        if ex > 8: refute('excess %d > 8 under the four full groups' % ex, B, tag)
        if ex == 8 and not (s11 and s11 == (((4,) + (2,) * 10,), 0)): refute('excess 8 without (4,2^10)', B, tag)
        if a[17] or a[19]: refute('A_17 or A_19 not empty under the four', B, tag)
        if a[13] > 6: refute('A_13 = %d > 6 under the four' % a[13], B, tag)
        if a[11] and a[13]: refute('A_11 and A_13 both non-empty under the four', B, tag)
        if f11 == 'E5':
            stats['four with E5'] = stats.get('four with E5', 0) + 1
            if a[11]: refute('A_11 = %d in the form (E5) under the four' % a[11], B, tag)
        if a[13]:
            stats['four with A_13'] = stats.get('four with A_13', 0) + 1
            if f11 != 'E5': refute('A_13 not empty and level a_11 not (E5)', B, tag)
        # no signing at a live level of 7 above the first, at divisors prime to 15
        for d, s in res.items():
            if d % 5 and d % 7 == 0 and len(s):
                e = factor(d)[7]
                if e != l7[0] and e in l7: refute('a signing at a second live level of 7 under the four, d = %d' % d, B, tag)
    else:
        # Lemma F24 (b) for every multiset: a signing at a live level of 7 above the first, divisor prime to 15
        if l7:
            hi = union([s for d, s in res.items() if d % 5 and d % 7 == 0 and factor(d)[7] in l7 and factor(d)[7] > l7[0]])
            if len(hi):
                stats['F24b met'] = stats.get('F24b met', 0) + 1
                if not (s7 == (((7, 7, 2, 2, 2, 2, 2),), 0) and len(hi) == 64): refute('F24 (b): %d signings, structure %s' % (len(hi), s7), B, tag)
    if f11 == 'E5' and a[11]:
        stats['E5 with A_11'] = stats.get('E5 with A_11', 0) + 1
        # every signing of A_11 is not bad at 11^a alone
        a11 = live[11][0]
        if len(res[11 ** a11]) and np.isin(res[11 ** a11], kq[11]).any(): refute('(E5): a signing bad at 11^a', B, tag)
    if f11 == 'other':
        stats.setdefault('A_11 by form', {})
        key = str(s11); stats['A_11 by form'][key] = max(stats['A_11 by form'].get(key, 0), a[11])
    # Lemma S24: nothing at a live level of 23; nothing at a live level of 11 above the first
    for d, s in res.items():
        fd = factor(d)
        if 23 in fd and fd[23] in live[23] and len(s): refute('a signing at a live level of 23', B, tag)
        if 11 in fd and fd[11] in live[11] and fd[11] > live[11][0] and len(s): refute('a signing at a second live level of 11', B, tag)
    if 5 in F:
        nq = kinds(res, live, prime_to_5=False)
        for q, b in ((7, 13006), (11, 1202), (13, 330), (17, 26), (19, 8), (23, 0)):
            v = len(nq.get(q, []))
            if v > b: refute('N_%d = %d > %d' % (q, v, b), B, tag)
            stats['N%d' % q] = max(stats.get('N%d' % q, 0), v)
    return len(A)

def report(stats, n):
    print('mode %s, modulus %d, seed %d, %.0f s: %d multisets of twenty-four elements; refutations: %d' % (MODE, N, SEED, time.time() - T0, n, len(bad)))
    print('   ', {k: (sorted(v) if isinstance(v, set) else v) for k, v in stats.items()})

if MODE == 'four':
    stats = {}; n = 0
    while time.time() - T0 < SECONDS:
        lists7 = FOUR if rnd.random() < 0.7 else list(PURE7) + [(7, 7, 2, 2, 2, 2, 2), (18, 1, 1, 1, 1, 1, 1), (9, 9, 2, 1, 1, 1, 1), (15, 4, 1, 1, 1, 1, 1), (16, 3, 1, 1, 1, 1, 1), (9, 5, 2, 2, 2, 2, 2)]
        B, L, res, desc = make(rnd, lists7); check_A(B, stats, desc); n += 1
    report(stats, n)

elif MODE == 'climb':
    stats = {}; n = 0; best = (-1, None); runs = 0
    mods = None
    while time.time() - T0 < SECONDS:
        B, L, res, desc = make(rnd, FOUR); runs += 1
        cur = check_A(B, stats, desc); n += 1
        mods = [q for q in res if q % 7]
        for step in range(150):
            if time.time() - T0 > SECONDS: break
            q = rnd.choice(mods); new = dict(res); v = list(res[q]); j = rnd.randrange(24)
            v[j] = v[rnd.randrange(24)] if rnd.random() < 0.7 else rnd.randrange(q)
            if rnd.random() < 0.3:
                j2 = rnd.randrange(24); v[j2] = v[rnd.randrange(24)]
            new[q] = v; ms = list(new); B2 = [crt([new[m][i] for m in ms], ms) for i in range(24)]
            val = check_A(B2, stats, 'climb from ' + desc); n += 1
            if val >= cur: cur = val; res = new
        if cur > best[0]: best = (cur, sorted(B2))
    report(stats, n); print('    runs', runs, ' largest |A| at the end of a run', best[0])

elif MODE == 'f24':
    stats = {}; n = 0; a7 = F[7]
    def deeper(size, depth):
        """digits above level 1 for a class of `size` elements: list of residues (multiples of 7 taken out) below 7^(a7-1)"""
        if depth > a7: return [0] * size
        t = rnd.random()
        if size >= 7 and t < 0.65:
            sizes = compositions(size, 7, 1, rnd) if rnd.random() < 0.7 else ([1] * 7 + [size - 7] if False else compositions(size, 7, 1, rnd))
            d2 = rnd.sample(range(7), 7); out = []
            for d, z in zip(d2, sizes): out += [d + 7 * x for x in deeper(z, depth + 1)]
            return out
        if t < 0.85:
            d = rnd.randrange(7); return [d + 7 * x for x in deeper(size, depth + 1)]
        k = rnd.choice([2, 2, 3]); k = min(k, size); sizes = compositions(size, k, 1, rnd); d2 = rnd.sample(range(7), k); out = []
        for d, z in zip(d2, sizes): out += [d + 7 * x for x in deeper(z, depth + 1)]
        return out
    while time.time() - T0 < SECONDS:
        t = rnd.random()
        if t < 0.35: L = (7, 7, 2, 2, 2, 2, 2)
        else:
            big = rnd.randint(7, 12); rest = compositions(24 - big, 6, 2, rnd); L = tuple(sorted([big] + rest, reverse=True))
        digs = rnd.sample(range(7), 7); r7 = []
        for c, s in enumerate(L): r7 += [digs[c] + 7 * x for x in deeper(s, 2)]
        res = {7 ** a7: r7}
        for p in (11, 13):
            if p in F:
                t = rnd.random()
                if t < 0.4: rp = [0] * 24
                elif t < 0.7:
                    vals = rnd.sample(range(p), rnd.choice([2, 3])); rp = [rnd.choice(vals) for _ in range(24)]
                else:
                    order = order_by(r7, 49, rnd, rnd.choice(['big', 'small', 'rand']))
                    name, g = (rnd.choice(forms11(1)) if p == 11 and rnd.random() < 0.5 else single_form(p, rnd, 5 if p == 11 else 9, p - 1, False))
                    rp = lay(p, 1, g, order, rnd)
                res[p] = rp
        if 5 in F:
            vals = rnd.sample(range(5), rnd.choice([1, 2, 5])); res[5] = [rnd.choice(vals) for _ in range(24)]
        mods = list(res); B = [crt([res[q][j] for q in mods], mods) for j in range(24)]
        check_A(B, stats); n += 1
        live = live_levels(B, N)[7]
        key = 'live levels of 7 ' + str(live); stats[key] = stats.get(key, 0) + 1
    report(stats, n)

elif MODE == 's24':
    stats = {'with 23 live': 0, 'second level of 11 live': 0, 'signings at 23': 0, 'signings at the second level of 11': 0}; n = 0
    while time.time() - T0 < SECONDS:
        res = {}
        for p, a in F.items():
            q = p ** a; t = rnd.random()
            if p == 23:
                if a == 1: g = [[2] + [1] * 22]
                else: g = rnd.choice([[[2] + [1] * 22], [[1] * 23, [1]]])
                res[q] = lay(23, a, g, list(range(24)), rnd)
            elif p == 11 and a >= 2:
                # level 1 full with a class of at least eleven, which is spread at level 2
                big = rnd.randint(11, 14); rest = compositions(24 - big, 10, 1, rnd); order = list(range(24)); rnd.shuffle(order)
                r1 = lay(11, 1, [[big] + rest], order, rnd); cnt = {}
                for x in r1: cnt[x] = cnt.get(x, 0) + 1
                top = max(cnt, key=cnt.get); sizes = compositions(big, 11, 1, rnd); d2 = [d for d, z in zip(rnd.sample(range(11), 11), sizes) for _ in range(z)]
                rp = []
                for x in r1:
                    rp.append(x + 11 * (d2.pop() if x == top else rnd.choice([0, 0, 1])))
                res[q] = rp
            else:
                k = rnd.choice([1, 2, 2, 3, p]); vals = rnd.sample(range(p), min(k, p)); res[q] = [rnd.choice(vals) for _ in range(24)]
        mods = list(res); B = [crt([res[m][j] for m in mods], mods) for j in range(24)]
        live = live_levels(B, N); n += 1
        for d in divisors(N):
            if d == 1 or d % 3 == 0: continue
            fd = factor(d); hit23 = 23 in fd and fd[23] in live[23]
            hit11 = 11 in fd and len(live[11]) >= 2 and fd[11] in live[11][1:]
            if not (hit23 or hit11): continue
            s = bad_set(B, d, outside_f0=False)      # signings of sum 0 as well
            if hit23:
                stats['signings at 23'] += len(s)
                if len(s): refute('a signing bad at d = %d with a live level of 23' % d, B)
            if hit11:
                stats['signings at the second level of 11'] += len(s)
                if len(s): refute('a signing bad at d = %d, a live level of 11 above the first' % d, B)
        if 23 in F and live[23]: stats['with 23 live'] += 1
        if 11 in F and len(live[11]) >= 2: stats['second level of 11 live'] += 1
    report(stats, n)

elif MODE == 'c7':
    stats = {}; n = 0
    SINGLE = [(15, 4, 1, 1, 1, 1, 1), (18, 1, 1, 1, 1, 1, 1), (13, 6, 1, 1, 1, 1, 1), (13, 4, 3, 1, 1, 1, 1), (16, 3, 1, 1, 1, 1, 1), (11, 5, 4, 1, 1, 1, 1), (14, 5, 1, 1, 1, 1, 1)]
    while time.time() - T0 < SECONDS:
        fam = rnd.choice(['single', 'nosingle', 'nosingle'])
        if fam == 'single': L = rnd.choice(SINGLE)
        else: L = tuple(compositions(24, 7, rnd.choice([2, 2, 3]), rnd))
        digs = rnd.sample(range(7), 7); r7 = [digs[c] for c, s in enumerate(L) for _ in range(s)]
        # 5: single elements of 7 in one class; the others in few classes, mostly as full groups of small lists
        t = rnd.random(); r5 = []
        for c, s in enumerate(L):
            if s == 1: r5.append(0)
            elif t < 0.5:
                k = rnd.choice([1, 2, 5, 5]); vals = rnd.sample(range(5), k); r5 += [vals[i % k] for i in range(s)]
            else:
                vals = rnd.sample(range(5), rnd.choice([1, 2, 3, 5])); r5 += [rnd.choice(vals) for _ in range(s)]
        res = {7: r7, 5 ** F[5]: [x + (5 * rnd.choice([0, 0, 1]) if F[5] > 1 else 0) for x in r5]}
        mods = list(res); B = [crt([res[m][j] for m in mods], mods) for j in range(24)]
        rs, live = analyse(B, N); nq = kinds(rs, live, prime_to_5=False); v = len(nq.get(7, [])); n += 1
        if v > 13006: refute('N_7 = %d > 13006' % v, B)
        if fam == 'nosingle' and v > 5832: refute('N_7 = %d > 5832 without a single element' % v, B)
        stats[fam] = max(stats.get(fam, 0), v); stats['n ' + fam] = stats.get('n ' + fam, 0) + 1
    report(stats, n)
print('refutations in all:', len(bad), bad[:5])
