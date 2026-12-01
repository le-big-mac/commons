"""Referee: (1) classes of twelve elements alone, every 3-split, with a climb: II and III outside F_0 from the definition
against T12's two columns, |II| against Fact II12, |O*| against the sum of the columns, Bad minus F_0 against the row.
(2) Fact 5 on multisets of five elements (complete families on Z_27, Z_45, Z_63; samples elsewhere)."""
import sys, time, random, itertools
import numpy as np
import ref_lib as L
import ref_pairs as RP

ROWS = sorted(RP.T12)
BEST = {}
NCHK = [0]


def measure(X, M):
    NCHK[0] += 1
    mx = L.masks(X, M)
    sx = L.sums(12)
    jX, spX, parts = L.split(X, M)
    nz = sx != 0
    P0 = M.Vm[0]
    Np = int(((mx & P0) != 0)[nz].sum())
    Oall = int((mx != 0)[nz].sum())
    if jX is None:
        IIall = IIout = IIIout = Ostar = 0
    else:
        IIm, IIIm = M.Vm[jX], M.GE[jX + 1]
        IIall = int(((mx & IIm) != 0).sum())
        IIout = int(((mx & IIm) != 0)[nz].sum())
        IIIout = int(((mx & IIIm) != 0)[nz].sum())
        Ostar = int(((mx & M.GE[jX]) != 0)[nz].sum())
    t2, t3, tall = RP.T12[spX]
    if IIout > t2 or IIIout > t3 or Oall > tall or Np > 8 or Ostar > t2 + t3:
        RP.fail('T12 Theorem A, row %s: II out %d (%d), III out %d (%d), Bad out %d (%d), O* %d, N\' %d' % (spX, IIout, t2, IIIout, t3, Oall, tall, Ostar, Np), X, [], M.n)
    if IIall > 924 + Np or (len(spX) == 3 and IIall > RP.II12[spX]):
        RP.fail('Fact II12, %s: |II| = %d, N\' = %d' % (spX, IIall, Np), X, [], M.n)
    b = BEST.setdefault(spX, dict(n=0, IIout=0, IIIout=0, Ostar=0, Oall=0, IIall=0, IIallX=None))
    b['n'] += 1
    for key, val in (('IIout', IIout), ('IIIout', IIIout), ('Ostar', Ostar), ('Oall', Oall), ('IIall', IIall)):
        if val > b[key]:
            b[key] = val
            if key in ('IIIout', 'IIout'):
                b[key + 'X'] = (M.n, sorted(X))
    return dict(IIout=IIout, IIIout=IIIout, Ostar=Ostar, Oall=Oall, IIall=IIall, sp=spX)


def build(rng, sp, K, m):
    """a class of twelve with the 3-split sp at level 1: (offset modulo 3^K, residue modulo m) for each element"""
    digs = rng.sample(range(3), len(sp))
    offs = []
    for size, t in zip(sp, digs):
        sub = RP.tree(size, 0, K - 1, rng, rng.choice([0.05, 0.2, 0.4]), rng.choice([0.0, 0.2, 0.5]), rng.random() < 0.5)
        offs += [t + 3 * x for x in sub]
    res = RP.residues(offs, m, rng)
    return offs, res


def mutate(rng, sp, K, m, offs, res):
    offs, res = list(offs), list(res)
    r = rng.random()
    starts = [0]
    for s in sp:
        starts.append(starts[-1] + s)
    if r < 0.3:
        c = rng.randrange(len(sp))
        t = offs[starts[c]] % 3
        sub = RP.tree(sp[c], 0, K - 1, rng, rng.choice([0.05, 0.2, 0.4]), rng.choice([0.0, 0.2, 0.5]), rng.random() < 0.5)
        offs[starts[c]:starts[c + 1]] = [t + 3 * x for x in sub]
    elif r < 0.5:
        res = RP.residues(offs, m, rng)
    elif r < 0.75 and m > 1:
        i = rng.randrange(12)
        res[i] = res[rng.randrange(12)] if rng.random() < 0.6 else rng.randrange(m)
    else:
        c = rng.randrange(len(sp))
        i = rng.randrange(starts[c], starts[c + 1])
        if rng.random() < 0.5:
            offs[i] = offs[rng.randrange(starts[c], starts[c + 1])]
        else:
            lv = rng.randrange(1, K)
            dgt = (offs[i] // 3 ** lv) % 3
            offs[i] += ((rng.randrange(3) - dgt) * 3 ** lv)
    return offs, res


def climb(seed, secs):
    rng = random.Random(seed)
    t0 = time.time()
    mods = {}
    choices = [(3, 5), (4, 5), (3, 7), (3, 35), (3, 1), (4, 1), (2, 5), (2, 35), (2, 55), (3, 25)]
    while time.time() - t0 < secs:
        sp = rng.choice(ROWS)
        if sp == (12,):
            continue
        K, m = rng.choice(choices)
        n = 3 ** K * m
        M = mods.get(n) or mods.setdefault(n, L.Mod(n))
        q = 3 ** K
        key = rng.choice(['IIout', 'IIIout', 'Ostar', 'IIall'])
        offs, res = build(rng, sp, K, m)
        cur = measure([RP.crt(o, q, a, m) for o, a in zip(offs, res)], M)
        for _ in range(60):
            o2, r2 = mutate(rng, sp, K, m, offs, res)
            new = measure([RP.crt(o, q, a, m) for o, a in zip(o2, r2)], M)
            if new['sp'] == sp and new[key] >= cur[key]:
                offs, res, cur = o2, r2, new
            if time.time() - t0 > secs:
                break
    print('classes of twelve checked: %d; failures: %d; %.0f seconds' % (NCHK[0], len(RP.FAIL), time.time() - t0))
    print('3-split | classes | II out met (T12) | III out met (T12) | O* met (sum) | Bad out met (row) | |II| met (Fact II12: 924 + N\' or the number of three classes)')
    for sp in ROWS:
        b = BEST.get(sp)
        if not b:
            continue
        t2, t3, tall = RP.T12[sp]
        print('  %-10s %6d | %4d (%d)%s | %4d (%d)%s | %4d (%d) | %4d (%d) | %4d (%s)' % (sp, b['n'], b['IIout'], t2, ' MET' if b['IIout'] == t2 else '', b['IIIout'], t3,
              ' MET' if b['IIIout'] == t3 else '', b['Ostar'], t2 + t3, b['Oall'], tall, b['IIall'], RP.II12.get(sp, '-')))
        if b.get('IIIoutX'):
            print('        largest III out at Z_%d %s' % b['IIIoutX'])


def five():
    t0 = time.time()
    tot = 0
    kinds = {}
    for n in (27, 45, 63):
        M = L.Mod(n)
        cnt = 0
        for rest in itertools.combinations_with_replacement(range(n), 4):
            T = [0] + list(rest)
            f = RP.facts5(T, M, T, [])
            cnt += 1
            k = (f['sp'], len(f['S']))
            kinds[k] = kinds.get(k, 0) + 1
        print('Z_%d: every multiset of five elements that contains 0: %d; failures so far %d; %.0f s' % (n, cnt, len(RP.FAIL), time.time() - t0), flush=True)
        tot += cnt
    rng = random.Random(5)
    for n in (81, 135, 243, 405, 189, 315, 729, 1215, 495, 2835):
        M = L.Mod(n)
        K = M.K
        m = n // 3 ** K
        cnt = 0
        while cnt < 6000:
            offs = RP.tree(5, 0, K, rng, 0.1, 0.3, False)
            res = RP.residues(offs, m, rng)
            T = [RP.crt(o, 3 ** K, a, m) for o, a in zip(offs, res)]
            f = RP.facts5(T, M, T, [])
            k = (f['sp'], len(f['S']))
            kinds[k] = kinds.get(k, 0) + 1
            cnt += 1
        tot += cnt
    print('multisets of five elements: %d; failures: %d; %.0f seconds' % (tot, len(RP.FAIL), time.time() - t0))
    print('by (3-split, number of signings of kind (S)):', sorted(kinds.items()))


if __name__ == '__main__':
    if sys.argv[1] == 'climb':
        climb(int(sys.argv[2]), float(sys.argv[3]))
    else:
        five()
