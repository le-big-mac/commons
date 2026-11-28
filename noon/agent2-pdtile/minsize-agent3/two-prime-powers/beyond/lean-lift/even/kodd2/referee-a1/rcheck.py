# Referee's checks of Lemma 1, Lemma 2, Lemma 3, Theorem A (inequality, equality, 3/4), fact (alpha) at prime powers.
# E on Z_M plays D deg; two marked elements b1, b2 of E; M2 = gcd(M, b1 - b2); Es = E without b2, modulo M2, plays D*.
import sys, math, itertools, random, time
from fractions import Fraction as F
from collections import Counter
from rlib import *

stats = Counter()
fails = []
maxima = {}


def note_max(key, val, info):
    if key not in maxima or val > maxima[key][0]:
        maxima[key] = (val, info)


def fail(tag, info):
    fails.append((tag, info))
    stats['FAIL ' + tag] += 1
    print('FAIL', tag, info, flush=True)


_cache = {}


def vals_cached(E, M):
    key = (tuple(sorted(x % M for x in E)), M)
    if key not in _cache:
        if len(_cache) > 2000:
            _cache.clear()
        _cache[key] = Vals(E, M)
    return _cache[key]


def lemma1(V, who):
    """Lemma 1 for the decoration of V at every divisor d and every prime q with q^i || d, i >= 2."""
    E, M = V.E, V.M
    fm = factor(M)
    for d in V.divs:
        for q, i in factor(d).items():
            if i < 2:
                continue
            cl = Counter(x % q ** (i - 1) for x in E)
            lone = [c for c, n in cl.items() if n == 1 and c != 0]
            hv = V.has_value(d)
            if lone:
                stats['L1 cases (decoration, d, q) with a lone class other than 0'] += 1
                if hv:
                    fail('L1', (who, E, M, d, q, lone))
            else:
                if hv:
                    stats['L1 no lone class other than 0, value exists'] += 1
                    if cl.get(0, 0) == 1:
                        stats['L1 lone element in the class of 0 and a value exists'] += 1


def check(E, M, b1, b2, kind=''):
    """b1, b2: residues of the two marked elements (E contains both; if b1 == b2 it contains two copies)."""
    E = sorted(x % M for x in E)
    r = len(E)
    M2 = math.gcd(M, b1 - b2)
    Erest = list(E)
    Erest.remove(b2 % M)
    Es = sorted(x % M2 for x in Erest)
    V = vals_cached(E, M)
    Vs = vals_cached(Es, M2)
    info = (kind, tuple(E), M, b1, b2)
    stats['decorations with a marked pair'] += 1
    lemma1(V, 'E')
    lemma1(Vs, 'E*')
    for p, b in factor(M).items():
        b2p = factor(M2).get(p, 0)
        # (alpha) at prime powers, for every prime (the proof needs p >= 3 only)
        for i in range(1, b2p + 1):
            d = p ** i
            if V.has_value(d) and Vs.has_value(d):
                stats['alpha: both have a value at p^i'] += 1
                if b1 % d != 0:
                    fail('alpha p^i | b1', (info, d))
                pa = set(((V.val[d][V.ex[d]] - r) % 2).tolist())
                pb = set(((Vs.val[d][Vs.ex[d]] - (r - 1)) % 2).tolist())
                if not (len(pa) == 1 and pa == pb):
                    fail('alpha parity', (info, d, pa, pb))
        if p < 5:
            continue
        stats['prime parts'] += 1
        fp = F(1, 2 ** (p - 2))
        qp = F(1, 2 ** (p - 1) - 1)
        hp = fp * fp * qp / 2
        pw = [p ** i for i in range(1, b + 1)]
        Op = F(V.K(divs=pw, parity='other'), V.tot)
        A = {i: F(V.count(V.new(p ** i) & V.other(p ** i)), V.tot) for i in range(1, b + 1)}
        Bq = {i: (F(Vs.count(Vs.new(p ** i) & Vs.same(p ** i)), Vs.tot) if i <= b2p else F(0)) for i in range(1, b + 1)}
        part = Op + sum(Bq.values()) / 2
        lv, kk = live_levels(E, M, p)
        sj = single_structure(E, M, p)
        note_max(('part/f', p), part / fp, info)
        # (gamma), (P1)
        if Op > sum(A.values()):
            fail('gamma', info)
        for i in range(1, b + 1):
            if A[i] > 0 or Bq[i] > 0:
                if i not in lv:
                    fail('P1 live', (info, i))
                else:
                    j = lv.index(i) + 1
                    if kk[i] < 1 + (j - 1) * (p - 1):
                        fail('P1 cells', (info, i))
                    if A[i] > F(1, 2 ** (kk[i] - 1)) * fp:
                        fail('P1 Lemma C', (info, i))
                    if Bq[i] > F(1, 2 ** (kk[i] - 1)) * fp * fp:
                        fail('P1 Lemma Eo', (info, i))
                    if j >= 2:
                        stats['positive A or B at rank >= 2'] += 1
            if A[i] * Bq[i] != 0:
                fail('A*B', (info, i))
        # Theorem A
        if part > fp:
            fail('TA', (info, p, part))
        if (part == fp) != (sj is not None):
            fail('EQ', (info, p, part, sj))
        if sj is None and part > F(3, 4) * fp:
            fail('TA 3/4', (info, p, part))
        if sj is None:
            note_max(('part/f without the single structure', p), part / fp, info)
        if part == fp:
            stats['equality part = f'] += 1
        if not lv:
            stats['prime parts without a live level'] += 1
            if part != 0:
                fail('no live level', info)
            continue
        stats['prime parts with a live level'] += 1
        i1 = lv[0]
        k = kk[i1]
        a, bb = A[i1], Bq[i1]
        # Lemma 2 (i)
        if Op > a + qp * fp:
            fail('L2i O', info)
        if sum(Bq.values()) / 2 > bb / 2 + hp:
            fail('L2i B', info)
        # hypothesis of Lemma 3
        hypE = [e for e in V.divs if e % p ** (i1 + 1) == 0 and V.has_value(e)]
        hypS = [e for e in Vs.divs if e % p ** (i1 + 1) == 0 and Vs.has_value(e)]
        hyp = bool(hypE or hypS)
        comp = any(len(factor(e)) >= 2 for e in hypE + hypS)
        onlycomp = hyp and all(len(factor(e)) >= 2 for e in hypE + hypS)
        if a == 0:
            case = 'A=0,B>0' if bb > 0 else 'A=B=0'
            if part > 2 * qp * fp:
                fail('L2ii', info)
        elif k >= 2:
            case = 'A>0,k>=2'
            if part > (F(1, 2) + qp) * fp + hp:
                fail('L2iii', info)
        else:
            case = 'A>0,k=1'
            pj = p ** (i1 - 1)
            if any(x % pj for x in E):
                fail('L2iv zero class', info)
            n = [sum(1 for x in E if x % (pj * p) == t * pj) for t in range(1, p)]
            if any(x % 2 == 0 for x in n):
                fail('L2iv odd', info)
            best = min(math.prod(cn(n[t]) for t in range(p - 1) if t != t0) for t0 in range(p - 1))
            if a > best:
                fail('L2iv bound', info)
            exact = sum(math.prod(Pn(nt, u) for nt in n) for u in range(-max(n), max(n) + 1))
            if a != exact:
                stats['A>0,k=1: A differs from sum_u prod P (allowed: only <=)'] += 1
                if a > exact:
                    fail('L2iv A <= P', info)
            if hyp:
                # new case of Lemma 3
                if a > F(3, 8) ** (p - 2):
                    fail('L3 A', (info, a))
                if part > F(473, 960) * fp:
                    fail('L3 473/960', (info, part))
                t2 = None
                if (b2 % (pj * p)) % pj == 0 and (b2 % (pj * p)) != 0:
                    t2 = (b2 % (pj * p)) // pj
                small = [t for t in range(1, p) if n[t - 1] < 3]
                if hypE and small:
                    fail('L3 n_t >= 3 (value of E)', (info, n))
                if (not hypE) and any(t != t2 for t in small):
                    fail('L3 n_t >= 3 (value of E*)', (info, n, t2))
                stats['L3 new case (A>0,k=1) p=%d M=%d' % (p, M)] += 1
                if comp:
                    stats['L3 new case through a composite e (too) p=%d M=%d' % (p, M)] += 1
                if onlycomp:
                    stats['L3 new case through composite e ONLY p=%d M=%d' % (p, M)] += 1
                if not hypE:
                    stats['L3 new case with a value of E* only p=%d M=%d' % (p, M)] += 1
                note_max(('L3 new case part/f', p), part / fp, info)
            else:
                # last case of Theorem A
                stats['TA last case (A>0,k=1, no deeper value)'] += 1
                if Op != exact:
                    fail('TA last case O_p', (info, Op, exact))
                if any(v != 0 for v in Bq.values()):
                    fail('TA last case B', info)
                if sj is None and all(x == 1 for x in n):
                    fail('TA single', info)
        stats['case at the first live level: ' + case] += 1
        if hyp:
            stats['L3 hypothesis holds: ' + case] += 1
            if comp:
                stats['L3 hypothesis through a composite e (too)'] += 1
            if part > F(137, 240) * fp:
                fail('L3', (info, p, part))
            note_max(('L3 part/f ' + case, p), part / fp, info)
        if sj is not None:
            stats['single structure'] += 1
            if hyp or Op != fp or any(v != 0 for v in Bq.values()) or k != 1 or i1 != sj + 1:
                fail('single structure consequences', info)
            # other-parity values at powers of p only at the first live level
            for i in range(1, b + 1):
                if i != i1 and V.count(V.other(p ** i)) > 0:
                    fail('single: other parity elsewhere', (info, i))


def pairs_of(E, M):
    """distinct marked pairs by residues (unordered: removing either gives the same E* modulo M2)."""
    seen = set()
    for i in range(len(E)):
        for j in range(i + 1, len(E)):
            key = (min(E[i], E[j]), max(E[i], E[j]))
            if key not in seen:
                seen.add(key)
                yield key


def report(head):
    print('==', head)
    for k in sorted(stats):
        print('  %-70s %d' % (k, stats[k]))
    for k in sorted(maxima, key=str):
        v, info = maxima[k]
        print('  max', k, v, float(v), info)
    print('  failures:', len(fails), flush=True)


if __name__ == '__main__':
    mode = sys.argv[1]
    t0 = time.time()
    if mode == 'exh':
        M, rmin, rmax = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        limit = float(sys.argv[5]) if len(sys.argv) > 5 else 540
        done = True
        for r in range(rmin, rmax + 1):
            for E in itertools.combinations_with_replacement(range(M), r):
                stats['multisets r=%d M=%d' % (r, M)] += 1
                for (x, y) in pairs_of(E, M):
                    check(list(E), M, x, y, 'exh')
                    if x != y:
                        check(list(E), M, y, x, 'exh')
                if time.time() - t0 > limit:
                    done = False
                    break
            if not done:
                break
        report('exhaustive M=%d r=%d..%d %s' % (M, rmin, rmax, 'COMPLETE' if done else 'STOPPED BY THE CLOCK (partial: lexicographic start only)'))

    if mode == 'exhu':
        # one representative of every orbit of multisets under multiplication by the units of Z_M
        # (Q_{uE}(zeta) = Q_E(zeta^u): the same values at every divisor for every signing; marked pairs go along)
        M, rmin, rmax = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        limit = float(sys.argv[5]) if len(sys.argv) > 5 else 540
        units = [u for u in range(2, M) if math.gcd(u, M) == 1]
        done = True
        for r in range(rmin, rmax + 1):
            for E in itertools.combinations_with_replacement(range(M), r):
                if any(tuple(sorted(u * x % M for x in E)) < E for u in units):
                    continue
                stats['orbits of multisets under units r=%d M=%d' % (r, M)] += 1
                for (x, y) in pairs_of(E, M):
                    check(list(E), M, x, y, 'exhu')
                    if x != y:
                        check(list(E), M, y, x, 'exhu')
                if time.time() - t0 > limit:
                    done = False
                    break
            if not done:
                break
        report('exhaustive up to units M=%d r=%d..%d %s' % (M, rmin, rmax, 'COMPLETE' if done else 'STOPPED BY THE CLOCK (partial: lexicographic start only)'))


def gen(M, rng):
    """a shaped random decoration on Z_M with a marked pair (general engine: every divisor of M)."""
    fm = factor(M)
    big = [p for p in fm if p >= 5]
    p = rng.choice(big)
    b = fm[p]
    P = p ** b
    cof = M // P
    j0 = rng.randrange(0, b) if rng.random() < 0.5 else 0
    pj = p ** j0
    blocks = []  # lists of residues modulo P

    def fan(c, lvl):  # one element in each subclass modulo p^lvl of the class c modulo p^(lvl-1)
        return [(c + s * p ** (lvl - 1)) % P for s in range(p)]

    shape = rng.choice(['odd', 'odd', 'mixed', 'mixed', 'loose'])
    for t in range(1, p):
        c = (t * pj + pj * p * rng.randrange(P // (pj * p))) % P
        if shape == 'odd':
            w = rng.choice(['single', 'single', 'triple', 'fan', 'spread3', 'five', 'fan+pair'])
        elif shape == 'mixed':
            w = rng.choice(['single', 'single', 'single', 'pair', 'triple', 'fan', 'spread3', 'none', 'two'])
        else:
            w = rng.choice(['single', 'none', 'none', 'pair', 'two'])
        if w == 'single':
            blocks.append([c])
        elif w == 'pair':
            blocks.append([c, c])
        elif w == 'two':
            blocks.append([c, (c + pj * p * rng.randrange(P // (pj * p))) % P])
        elif w == 'triple':
            blocks.append([c, c, c])
        elif w == 'five':
            blocks.append([c] * 5)
        elif w == 'spread3':
            blocks.append(['spread3', c])
        elif w in ('fan', 'fan+pair'):
            if j0 + 2 <= b:
                f = fan(c % (pj * p), j0 + 2)
                if w == 'fan+pair':
                    f += [f[0], f[0]]
                blocks.append(f)
            else:
                blocks.append([c])
    inner = rng.choice(['none', 'none', 'zero', 'zeros2', 'singles', 'rand', 'fan'])
    if inner == 'zero':
        blocks.append([0])
    elif inner == 'zeros2':
        blocks.append([0, 0])
    elif inner == 'singles' and j0 + 2 <= b:
        blocks.append([(t * pj * p) % P for t in range(1, p)])
    elif inner == 'rand':
        blocks.append([(pj * p * rng.randrange(P // (pj * p))) % P for _ in range(rng.randrange(1, 4))])
    elif inner == 'fan' and j0 + 3 <= b:
        blocks.append(fan((pj * p * rng.randrange(1, p)) % (pj * p * p), j0 + 3))
    if j0 >= 1 and rng.random() < 0.4:  # outsiders: more cells at the first live level
        if rng.random() < 0.3:
            blocks.append([rng.randrange(P) for _ in range(rng.randrange(1, 3))])
        else:  # pairs of copies: cells that can be flat, so that A > 0 with k >= 2 is possible
            for _ in range(rng.randrange(1, 3)):
                x = rng.randrange(P)
                blocks.append([x, x])
    E = []
    for bl in blocks:
        if bl and bl[0] == 'spread3':
            c = bl[1]
            if cof % 3 == 0:
                y = rng.randrange(cof)
                for s in range(3):
                    E.append(_crt(c, P, (y + s * (cof // 3)) % cof, cof))
            else:
                y = rng.randrange(cof)
                E += [_crt(c, P, y, cof)] * 3
            continue
        mode = rng.choice(['zero', 'same', 'same', 'free']) if cof > 1 else 'zero'
        y = rng.randrange(cof) if cof > 1 else 0
        for x in bl:
            if mode == 'zero':
                E.append(_crt(x, P, 0, cof))
            elif mode == 'same':
                E.append(_crt(x, P, y, cof))
            else:
                E.append(_crt(x, P, rng.randrange(cof), cof))
    if cof > 1 and rng.random() < 0.4:  # singles of another prime, inside the multiples of p^b or of a power of p
        q = rng.choice([q for q in fm if q != p])
        mult = rng.choice([P, pj * p if j0 + 1 <= b else P, P])
        for t in range(1, q):
            E.append((M // q * t) % M if mult == P else _crt(0, mult, 0, 1) + (mult * (cof // q) * t) % M)
    E = [x % M for x in E]
    if len(E) < 2:
        E += [rng.randrange(M), rng.randrange(M)]
    # the marked pair
    how = rng.random()
    i = rng.randrange(len(E))
    cands = [j for j in range(len(E)) if j != i and E[j] == E[i]]
    if how < 0.45 and cands:
        j = rng.choice(cands)
    elif how < 0.75:
        cands = [j for j in range(len(E)) if j != i and (E[j] - E[i]) % (pj * p) == 0]
        j = rng.choice(cands) if cands else rng.choice([j for j in range(len(E)) if j != i])
    else:
        j = rng.choice([j for j in range(len(E)) if j != i])
    return E, E[i], E[j]


def _crt(x, P, y, cof):
    if cof == 1:
        return x % P
    return (x + P * ((y - x) * pow(P, -1, cof) % cof)) % (P * cof)


if __name__ == '__main__' and sys.argv[1] == 'rand':
    M, seed, limit = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    maxrows = int(sys.argv[5]) if len(sys.argv) > 5 else 20000
    rng = random.Random(seed)
    sizes = Counter()
    while time.time() - t0 < limit:
        E, x, y = gen(M, rng)
        c = Counter(E)
        if math.prod(n + 1 for n in c.values()) > maxrows:
            stats['skipped: too many rows'] += 1
            continue
        sizes[len(E)] += 1
        check(E, M, x, y, 'rand')
    report('shaped random M=%d seed=%d; sizes %d to %d' % (M, seed, min(sizes), max(sizes)))


def gen_rank2(M, rng):
    """M = p^b (b >= 3): shapes with values at live levels of rank >= 2 (flat cells in the classes prime to p)."""
    (p, b), = factor(M).items()
    E = []
    top = rng.choice(['pairs', 'pairs', 'pairs', 'mixed', 'fans', 'odd3'])
    for t in range(1, p):
        x = (t + p * rng.randrange(M // p)) % M
        if top == 'pairs':
            w = rng.choice(['pair', 'pair', 'pair', 'two', 'four'])
        elif top == 'mixed':
            w = rng.choice(['pair', 'two', 'none', 'single', 'pair'])
        elif top == 'fans':
            w = rng.choice(['fan', 'fan', 'fan+pair'])
        else:
            w = rng.choice(['fan', 'triple', 'single'])
        if w == 'pair':
            E += [x, x]
        elif w == 'two':
            E += [x, (x + p * p * rng.randrange(M // (p * p))) % M]
        elif w == 'four':
            E += [x, x, x, x]
        elif w == 'single':
            E += [x]
        elif w == 'triple':
            E += [x, x, x]
        elif w.startswith('fan'):
            E += [(x % p + p * s + p * p * rng.randrange(M // (p * p))) % M for s in range(p)]
            if w == 'fan+pair':
                E += [x, x]
    inner = rng.choice(['singles', 'singles', 'singles+pairs', 'singles2', 'odd', 'singles+deep'])
    for t in range(1, p):
        y = (p * t + p * p * rng.randrange(M // (p * p))) % M
        if inner in ('singles', 'singles+pairs', 'singles+deep'):
            E += [y]
            if inner == 'singles+pairs' and rng.random() < 0.5:
                E += [y, y]
        elif inner == 'singles2':
            E += [y] if rng.random() < 0.7 else [y, y]
        else:
            E += [y] * rng.choice([1, 1, 3])
    if inner == 'singles+deep':
        E += [(p * p * t) % M for t in range(1, p)]
    if rng.random() < 0.4:
        E += [0] * rng.randrange(1, 3)
    i = rng.randrange(len(E))
    cands = [j for j in range(len(E)) if j != i and E[j] == E[i]]
    how = rng.random()
    if how < 0.6 and cands:
        j = rng.choice(cands)
    elif how < 0.85:
        cands = [j for j in range(len(E)) if j != i and (E[j] - E[i]) % (p * p) == 0]
        j = rng.choice(cands) if cands else rng.choice([j for j in range(len(E)) if j != i])
    else:
        j = rng.choice([j for j in range(len(E)) if j != i])
    return E, E[i], E[j]


if __name__ == '__main__' and sys.argv[1] == 'rank2':
    M, seed, limit = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    maxrows = int(sys.argv[5]) if len(sys.argv) > 5 else 70000
    rng = random.Random(seed)
    sizes = Counter()
    while time.time() - t0 < limit:
        E, x, y = gen_rank2(M, rng)
        c = Counter(E)
        if math.prod(n + 1 for n in c.values()) > maxrows:
            stats['skipped: too many rows'] += 1
            continue
        sizes[len(E)] += 1
        check(E, M, x, y, 'rank2')
    report('rank >= 2 shapes M=%d seed=%d; sizes %d to %d' % (M, seed, min(sizes), max(sizes)))


if __name__ == '__main__' and sys.argv[1] == 'near':
    # around the case of equality of Theorem A: the single structure at a level j with up to 4 more elements,
    # every marked pair
    M, seed, limit = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    (p, b), = factor(M).items()
    rng = random.Random(seed)
    while time.time() - t0 < limit:
        j = rng.randrange(0, b)
        pj = p ** j
        E = [(t * pj + pj * p * rng.randrange(M // (pj * p))) % M for t in range(1, p)]
        for _ in range(rng.randrange(0, 5)):
            w = rng.random()
            if w < 0.35:
                E.append(rng.choice(E))
            elif w < 0.6:
                E.append((pj * p * rng.randrange(M // (pj * p))) % M)
            elif w < 0.8:
                E.append((pj * rng.randrange(M // pj)) % M)
            else:
                E.append(rng.randrange(M))
        E.sort()
        stats['single structure with 0 to 4 more elements: decorations'] += 1
        for (x, y) in pairs_of(E, M):
            check(list(E), M, x, y, 'near')
            if x != y:
                check(list(E), M, y, x, 'near')
    report('near equality M=%d seed=%d' % (M, seed))
