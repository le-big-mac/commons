# Referee: Lemma A128 against the set Pi(X, Y) formed from its definition, on families of classes of twelve and eight.
# usage: ref_fam.py family seed seconds
import sys, time, random
import numpy as np
from reflib import *

XSPLITS = [(8, 2, 2), (6, 4, 2), (4, 4, 4), (7, 5), (5, 4, 3), (10, 2), (9, 3), (6, 6), (6, 3, 3), (7, 3, 2), (5, 5, 2),
           (8, 4), (10, 1, 1), (6, 5, 1), (8, 3, 1), (7, 4, 1), (11, 1), (9, 2, 1), (12,)]
YSPLITS = [(4, 2, 2), (6, 2), (5, 3), (6, 1, 1), (4, 3, 1), (3, 3, 2)]

def partition_to(idx, weights, sizes, rng):
    """a partition of idx into parts whose weights add up to the given sizes, or None"""
    for _ in range(60):
        order = idx[:]
        rng.shuffle(order)
        parts, cur, tot, t = [], [], 0, 0
        ok = True
        for i in order:
            cur.append(i)
            tot += weights[i]
            if tot == sizes[t]:
                parts.append(cur)
                cur, tot, t = [], 0, t + 1
                if t == len(sizes):
                    break
            elif tot > sizes[t]:
                ok = False
                break
        if ok and t == len(sizes) and sum(len(p) for p in parts) == len(idx):
            return parts
    return None

def gen3(atoms, K, rng, first=None, jfirst=1, psplit=0.6):
    na = len(atoms)
    res = [0] * na
    def rec(idx, level, forced):
        if level > K:
            return
        nxt = None
        if forced is not None and level < jfirst:
            parts = [idx]
            nxt = forced
        elif forced is not None and level == jfirst:
            parts = partition_to(idx, atoms, list(forced), rng) or [idx]
        else:
            if len(idx) == 1:
                if rng.random() < 0.5:
                    return
                parts = [idx]
            elif rng.random() > psplit:
                parts = [idx]
            else:
                kparts = rng.choice([2, 3, 3]) if len(idx) >= 3 else 2
                order = idx[:]
                rng.shuffle(order)
                cuts = sorted(rng.sample(range(1, len(order)), kparts - 1))
                parts = [order[a:b] for a, b in zip([0] + cuts, cuts + [len(order)])]
        digs = [0, 1, 2]
        rng.shuffle(digs)
        for part, dg in zip(parts, digs):
            for i in part:
                res[i] += dg * 3 ** (level - 1)
            rec(part, level + 1, nxt)
    rec(list(range(na)), 1, first)
    return res

def genq(atoms, q, a, rng, rule):
    na = len(atoms)
    qa = q ** a
    if rule == 'const':
        return [0] * na
    if rule == 'rand2':
        u = rng.randrange(1, qa)
        return [u * rng.randrange(2) % qa for _ in range(na)]
    if rule == 'rand':
        return [rng.randrange(qa) for _ in range(na)]
    if rule == 'spread':
        off = rng.randrange(q)
        r = [(i + off) % q for i in range(na)]
        if a > 1:
            r = [x + q * rng.randrange(q) * rng.randrange(2) for x in r]
        return r
    if rule == 'few':
        vals = [rng.randrange(qa) for _ in range(rng.choice([2, 3]))]
        return [rng.choice(vals) for _ in range(na)]
    raise ValueError(rule)

ATOMS12 = [[2] * 6, [2] * 6, [2] * 6, [2] * 5 + [1, 1], [2] * 4 + [1] * 4, [1] * 12, [4, 2, 2, 2, 2], [3, 3, 2, 2, 2], [2, 2, 2, 2, 2, 1, 1],
           [3, 3, 3, 3], [4, 4, 4], [2, 2, 2, 3, 3], [1] * 12]
ATOMS8 = [[2] * 4, [2] * 4, [2] * 4, [2, 2, 2, 1, 1], [2, 2, 1, 1, 1, 1], [1] * 8, [4, 2, 2], [3, 3, 2], [3, 3, 1, 1], [3, 1, 1, 1, 1, 1], [1] * 8,
          [3, 2, 1, 1, 1], [4, 2, 1, 1]]

def make(atomlists, K, primes, rng, first, jfirst, rules, psplit):
    atoms = rng.choice(atomlists)
    r3 = gen3(atoms, K, rng, first, jfirst, psplit)
    mods = [3 ** K] + [q ** a for q, a in primes]
    cols = [r3] + [genq(atoms, q, a, rng, rng.choice(rules)) for q, a in primes]
    elems = []
    for i, w in enumerate(atoms):
        x = crt([c[i] for c in cols], mods)
        elems += [x] * w
    return elems

FAMS = {
    # name: (list of (K, primes)), X first splits, Y first splits, rules, forced?
    'top3': ([(3, []), (4, []), (5, [])], XSPLITS[:4], YSPLITS[:1] * 3 + YSPLITS, ['const'], True),
    'all3': ([(3, []), (4, []), (5, [])], XSPLITS, YSPLITS, ['const'], True),
    'top5': ([(2, [(5, 1)]), (3, [(5, 1)]), (4, [(5, 1)])], XSPLITS[:4], YSPLITS[:1] * 3 + YSPLITS, ['const', 'spread', 'spread', 'rand2', 'rand', 'few'], True),
    'all5': ([(2, [(5, 1)]), (3, [(5, 1)]), (4, [(5, 1)])], XSPLITS, YSPLITS, ['const', 'spread', 'rand2', 'rand', 'few'], True),
    'all7': ([(2, [(7, 1)]), (3, [(7, 1)]), (4, [(7, 1)])], XSPLITS, YSPLITS, ['const', 'spread', 'rand2', 'rand', 'few'], True),
    'all35': ([(2, [(5, 1), (7, 1)]), (3, [(5, 1), (7, 1)])], XSPLITS, YSPLITS, ['const', 'spread', 'rand2', 'rand', 'few'], True),
    'all11': ([(2, [(11, 1)]), (3, [(11, 1)]), (2, [(5, 1), (11, 1)]), (3, [(5, 1), (11, 1)])], XSPLITS, YSPLITS, ['const', 'spread', 'rand2', 'rand', 'few'], True),
    'all25': ([(2, [(5, 2)]), (3, [(5, 2)]), (4, [(5, 2)])], XSPLITS, YSPLITS, ['const', 'spread', 'spread', 'rand2', 'rand', 'few'], True),
    # the cases that the author's counts do not meet: (C2) with Y other than (4,2,2) (levels of Y at or below j_X),
    # (C3) with X other than (8,2,2), (6,4,2), (4,4,4) (j_X = 1, Y split above)
    'c2other': ([(3, []), (4, []), (3, [(5, 1)]), (4, [(5, 1)]), (3, [(7, 1)])], XSPLITS[:6] + [(12,)], YSPLITS[1:], ['const', 'const', 'spread', 'rand2', 'few'], True),
    'c3other': ([(3, []), (4, []), (3, [(5, 1)]), (4, [(5, 1)]), (3, [(7, 1)])], XSPLITS[3:16], YSPLITS[:1] * 2 + YSPLITS[:3], ['const', 'const', 'spread', 'rand2', 'few'], True),
    'tree': ([(2, []), (3, []), (4, []), (5, []), (3, [(5, 1)]), (3, [(7, 1)]), (2, [(5, 1), (7, 1)]), (3, [(11, 1)]), (3, [(5, 2)])], None, None, ['const', 'spread', 'rand2', 'rand', 'few'], False),
}

def main():
    fam, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed)
    mods, xs, ys, rules, forced = FAMS[fam]
    t0 = time.time()
    stats = {}
    fails = []
    npairs = 0
    nfloat = 0
    bymod = {}
    over = {'max': 0, 'max_n0': 0, 'n_above_10896': 0}
    wmax = 0
    omax = {}
    while time.time() - t0 < secs:
        K, primes = rng.choice(mods)
        n = 3 ** K
        for q, a in primes:
            n *= q ** a
        # a pool of classes of twelve and of eight on this modulus
        PXs, PYs = [], []
        for _ in range(3):
            fx = rng.choice(xs) if forced else None
            jx = rng.randrange(1, K) if forced else 1
            if fam == 'c3other':
                jx = 1
            if fam == 'c2other':
                jx = rng.randrange(2, K + 1)
            X = make(ATOMS12, K, primes, rng, fx, jx, rules, rng.choice([0.4, 0.6, 0.8]))
            chk = rng.random() < 0.02
            nfloat += chk
            PXs.append(Prof(X, n, chk))
        for _ in range(4):
            fy = rng.choice(ys) if forced else None
            jy = rng.randrange(1, K + 1) if forced else 1
            if fam == 'c3other':
                jy = rng.randrange(2, K + 1)
            if fam == 'c2other':
                jy = rng.randrange(1, 3)
            Y = make(ATOMS8, K, primes, rng, fy, jy, rules, rng.choice([0.4, 0.6, 0.8]))
            chk = rng.random() < 0.02
            nfloat += chk
            PYs.append(Prof(Y, n, chk))
        for PX in PXs:
            npr = PX.np_
            bad = []
            if npr not in (0, 4, 6, 8):
                bad.append('|N\'(X)| = %d' % npr)
            iif = int((PX.II & ~PX.F0).sum())
            iiif = int((PX.III & ~PX.F0).sum())
            if PX.j < INF:
                if iif > T12II[PX.split]:
                    bad.append('II(X)\\F0 = %d above T12 column %d' % (iif, T12II[PX.split]))
                if iiif > T12III[PX.split]:
                    bad.append('III(X)\\F0 = %d above T12 column %d' % (iiif, T12III[PX.split]))
                if int(PX.II.sum()) > 924 + npr:
                    bad.append('Fact II12: |II(X)| = %d' % int(PX.II.sum()))
                if PX.split == (8, 2, 2) and iif > 112:
                    for Pc in PX.classes[1:]:
                        U = Prof(PX.classes[0] + Pc, n)
                        if U.np_ == 0:
                            bad.append('II(X)\\F0 > 112 with N\'(X_8 u P) empty')
            if bad:
                fails.append((bad, n, PX.elems, None))
            for PY in PYs:
                bad = []
                sp = PY.split
                if PY.o > OTAB.get(sp, 0):
                    bad.append('|O(Y)| = %d for %s' % (PY.o, sp))
                if not PY.onelevel:
                    bad.append('a signing of O(Y) with two levels')
                if PY.o and min(PY.levelset) < PY.j:
                    bad.append('a level of O(Y) below j_Y')
                if len(PY.levelset) > 1 and sp != (3, 3, 2):
                    bad.append('two levels of O(Y) for %s' % (sp,))
                if PY.o and sp not in MTAB:
                    bad.append('O(Y) not empty for %s' % (sp,))
                    fails.append((bad, n, PX.elems, PY.elems))
                    continue
                if PY.o and PY.M > MTAB[sp]:
                    bad.append('M_Y = %d for %s' % (PY.M, sp))
                if PY.o:
                    # Lemma L8: signings of sum 0 bad at some d with v >= the least level of O(Y): at most 24, and z by 3-split
                    mC = min(PY.levelset)
                    zz = np.zeros(1 << 8, dtype=bool)
                    for v in PY.badv:
                        if v >= mC:
                            zz |= PY.badv[v]
                    zc = int((zz & PY.F0).sum())
                    if zc > 24:
                        bad.append('Lemma L8 general clause: %d' % zc)
                    zl = PY.M if sp != (6, 2) else zc
                    zmax = 8 if sp == (6, 1, 1) else ZTAB[sp]
                    if zl > zmax:
                        bad.append('Lemma L8 z = %d for %s' % (zl, sp))
                w, vs = PY.W()
                wn = int(w.sum())
                wmax = max(wmax, wn)
                if PY.o:
                    om = omax.setdefault(sp, [0, 0, 0])
                    om[0] = max(om[0], PY.o)
                    om[1] = max(om[1], PY.M)
                    om[2] = max(om[2], wn)
                if wn > 24:
                    bad.append('|W(Y)| = %d' % wn)
                if wn and not PY.o:
                    bad.append('REFEREE OBSERVATION FAILS: W(Y) not empty with O(Y) empty')
                for v in vs:
                    if v not in PY.levelset and not (sp == (6, 1, 1) and v == PY.j):
                        bad.append('Remark W (1): v = %d not a level of O(Y)' % v)
                P = pi_set(PX, PY)
                tot = int(P.sum())
                case, label, fine, coarse = case_of(PX, PY)
                if tot > fine:
                    bad.append('|Pi| = %d above the number of its case with its own numbers %d (%s)' % (tot, fine, label))
                if tot > coarse:
                    bad.append('|Pi| = %d above the stated number %d (%s)' % (tot, coarse, label))
                if tot > 11152:
                    bad.append('|Pi| = %d above 11152' % tot)
                if npr == 0 and tot > 10988:
                    bad.append('|Pi| = %d above 10988 with N\'(X) empty' % tot)
                if tot > 10896:
                    over['n_above_10896'] += 1
                    ex1 = npr > 0 and case == 'C2' and sp == (4, 2, 2)
                    ex2 = PX.split == (8, 2, 2) and case == 'C3' and iif > 112
                    if not (ex1 or ex2):
                        bad.append('|Pi| = %d above 10896 outside the two exceptions' % tot)
                if case == 'C3':
                    A, b1, b2 = pi_types(PX, PY, P)
                    if b1:
                        bad.append('%d pairs of type B1 in case (C3)' % b1)
                over['max'] = max(over['max'], tot)
                if npr == 0:
                    over['max_n0'] = max(over['max_n0'], tot)
                key = (label, 'N\' not empty' if npr else 'N\' empty')
                st = stats.setdefault(key, [0, 0, 0, None])
                st[0] += 1
                if tot > st[1] or st[3] is None:
                    st[1] = tot
                    st[2] = coarse
                    st[3] = (n, PX.elems, PY.elems)
                npairs += 1
                bymod[n] = bymod.get(n, 0) + 1
                if bad:
                    fails.append((bad, n, PX.elems, PY.elems))
    print('family %s, seed %d: %d pairs of classes; %d classes also held against the floating criterion at every divisor; by modulus: %s'
          % (fam, seed, npairs, nfloat, ', '.join('Z_%d: %d' % (m, c) for m, c in sorted(bymod.items()))))
    print('largest |Pi| met: %d; with N\'(X) empty: %d; pairs above 10896: %d; largest |W(Y)| met: %d'
          % (over['max'], over['max_n0'], over['n_above_10896'], wmax))
    print('by 3-split of Y with O(Y) not empty, largest |O(Y)|, M_Y, |W(Y)| met: %s'
          % ', '.join('%s: %d, %d, %d' % (k, v[0], v[1], v[2]) for k, v in sorted(omax.items())))
    print('FAILURES: %d' % len(fails))
    for f in fails[:40]:
        print('   FAIL', f)
    for key in sorted(stats):
        c, mx, bd, where = stats[key]
        print('   %-52s %-13s %7d pairs, largest |Pi| %6d, stated number %6d  %s  at %s'
              % (key[0], key[1], c, mx, bd, 'MET' if mx == bd else ('ABOVE' if mx > bd else 'below'), where))
    print('%d s' % (time.time() - t0))

main()
