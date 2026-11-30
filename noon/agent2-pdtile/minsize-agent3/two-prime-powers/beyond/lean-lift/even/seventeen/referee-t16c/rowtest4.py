# Referee's test of the rows of Theorem A16: sixteen elements, every signing, every divisor, exact (rflib).
# usage: rowtest.py random SEED SECONDS            (all 30 first splits in turn, random built multisets)
#        rowtest.py search SEED SECONDS a,b,c OBJ  (hill climbing inside one row; OBJ in tot, IIx, III, II)
import sys, time, random, math, os
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16c')
import rflib as L
import numpy as np
TEXT = {(16,): (0, 0, 136), (15, 1): (0, 0, 136), (14, 2): (None, 1228, 1364), (13, 3): (0, 1886, 2022), (12, 4): (None, 924, 1060),
 (11, 5): (None, 2092, 2228), (10, 6): (None, 1384, 1520), (9, 7): (None, 2028, 2164), (8, 8): (None, 1184, 1320), (14, 1, 1): (1202, 0, 1338),
 (13, 2, 1): (0, 0, 136), (12, 3, 1): (990, 0, 1126), (12, 2, 2): (1618, 584, 2338), (11, 4, 1): (932, 0, 1068), (11, 3, 2): (694, 936, 1766),
 (10, 5, 1): (920, 0, 1056), (10, 4, 2): (1728, 480, 2344), (10, 3, 3): (990, 664, 1790), (9, 6, 1): (1016, 0, 1152), (9, 5, 2): (368, 1140, 1644),
 (9, 4, 3): (1136, 756, 2028), (8, 7, 1): (910, 0, 1046), (8, 6, 2): (1720, 448, 2304), (8, 5, 3): (920, 828, 1884), (8, 4, 4): (1880, 288, 2304),
 (7, 7, 2): (338, 924, 1398), (7, 6, 3): (936, 832, 1904), (7, 5, 4): (1038, 768, 1942), (6, 6, 4): (1890, 336, 2348), (6, 5, 5): (1012, 768, 1916)}
ROWS = list(TEXT)

def crt(res, mods):
    n = math.prod(mods); x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n

def ppowers(n):
    out = []; p = 3
    while n > 1:
        if n % p == 0:
            q = 1
            while n % p == 0:
                n //= p; q *= p
            out.append(q)
        p += 2
    return out

def counts(B, n):
    A = L.analyse(B, n)
    out = ~A['F0']; S = A['S']
    r = dict(sizes=A['sizes'], j0=A['j0'])
    r['tot'] = 2 * int((A['ANY'] & out).sum())
    r['all'] = 2 * int(A['ANY'].sum())
    r['Np'] = 2 * int((A['N'] & out).sum())
    r['II'] = 2 * int((A['II'] & out).sum())
    r['III'] = 2 * int((A['III'] & out).sum())
    r['IIoutN'] = 2 * int((A['II'] & out & ~A['N']).sum())
    r['IIIoutN'] = 2 * int((A['III'] & out & ~A['N']).sum())
    r['lowbad'] = 2 * int((A['LOW'] & ~A['N']).sum())
    r['soft'] = 1000 * r['tot'] + sum(2 * int(mk.sum()) for d, mk in A['bm'].items() if d > 1)
    r['softIII'] = 1000 * r['III'] + sum(2 * int(mk.sum()) for d, mk in A['bm'].items() if d > 1)
    r['softII'] = 1000 * r['II'] + sum(2 * int(mk.sum()) for d, mk in A['bm'].items() if d > 1)
    if len(A['classes']) == 3:
        cs = [S[:, c].sum(axis=1) for c in A['classes']]
        eq = (cs[0] == cs[1]) & (cs[1] == cs[2])
        r['IIx'] = 2 * int((A['II'] & out & ~eq).sum())
        r['eq'] = 2 * int((A['II'] & out & eq).sum())
    else:
        r['IIx'] = 0; r['eq'] = 0
    return r

def check(B, n, r, fails):
    row = r['sizes']; t = TEXT[row]; bad = []
    if r['Np'] > 136: bad.append("N' %d > 136" % r['Np'])
    if r['lowbad']: bad.append('Lemma T: %d signings bad below the split level and not in N' % r['lowbad'])
    if len(row) == 2:
        if r['IIoutN']: bad.append('two classes: %d signings of II outside F_0 and outside N\'' % r['IIoutN'])
    if row == (12, 2, 2):
        if r['IIoutN'] > t[0]: bad.append('II outside N\' %d > %d' % (r['IIoutN'], t[0]))
        if r['IIIoutN'] > t[1]: bad.append('III outside N\' %d > %d' % (r['IIIoutN'], t[1]))
    else:
        if len(row) != 2 and r['II'] > t[0]: bad.append('II %d > %d' % (r['II'], t[0]))
        if r['III'] > t[1]: bad.append('III %d > %d' % (r['III'], t[1]))
    if r['tot'] > t[2]: bad.append('ROW: %d > %d' % (r['tot'], t[2]))
    if r['all'] > 15218: bad.append('MORE THAN 15218: %d' % r['all'])
    if bad:
        fails.append((row, n, sorted(B), bad))
        print('FAILURE', row, 'Z_%d' % n, sorted(B), bad, flush=True)

def build(rng, n, row):
    a = L.v3(n); r = n // 3 ** a
    pp = ppowers(r)
    j0 = 1 if (a == 1 or rng.random() < 0.8) else 2
    # class residues modulo 3^j0 (all congruent modulo 3^(j0-1))
    base = rng.randrange(3 ** (j0 - 1))
    cls = rng.sample(range(3), len(row))
    # pools modulo each prime power of r
    pools = [rng.sample(range(q), min(q, rng.randint(1, 7))) for q in pp]
    kind = rng.random()
    B = []
    for size, c in zip(row, cls):
        up_pool = rng.sample(range(3 ** (a - j0)), min(3 ** (a - j0), rng.randint(1, 5)))
        els = []
        while len(els) < size:
            up = rng.choice(up_pool)
            x3 = (base + 3 ** (j0 - 1) * c + 3 ** j0 * up) % 3 ** a
            res = [rng.choice(pl) for pl in pools]
            x = crt([x3] + res, [3 ** a] + pp) if pp else x3
            els.append(x)
            if kind < 0.5 and len(els) < size:
                els.append(x)
        B += els
    return B

def mutate(rng, B, n, j0, pairs):
    a = L.v3(n); r = n // 3 ** a; pp = ppowers(r)
    B = list(B); i = rng.randrange(len(B))
    mods = [3 ** a] + pp
    comp = [B[i] % m for m in mods]
    k = rng.randrange(len(mods))
    mv = rng.random()
    if mv < 0.5:
        j = rng.randrange(len(B))
        newc = B[j] % mods[k]
    else:
        newc = rng.randrange(mods[k])
    if k == 0:
        # keep the residue modulo 3^j0, so that the first split stays
        if j0 is None: j0 = a
        low = comp[0] % 3 ** j0
        newc = (low + 3 ** j0 * (newc // 3 ** j0)) % 3 ** a
    old = B[i]
    comp[k] = newc
    x = crt(comp, mods)
    if pairs and rng.random() < 0.8:
        for t in range(len(B)):
            if B[t] == old:
                B[t] = x
    else:
        B[i] = x
    return B

def main():
    mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3])
    rng = random.Random(seed); t0 = time.time(); fails = []
    if mode == 'random':
        mods = [45, 135, 315, 405, 945, 945, 675, 1575, 495, 2835, 105, 63, 189, 27, 81]
        best = {row: dict(n=0, tot=0, II=0, III=0, Np=0, IIx=0, IIoutN=0, IIIoutN=0, B=None) for row in ROWS}
        k = 0; got = 0
        while time.time() - t0 < secs:
            row = ROWS[k % len(ROWS)]; k += 1
            n = rng.choice(mods)
            B = build(rng, n, row)
            r = counts(B, n)
            if r['sizes'] != row:
                continue
            got += 1
            check(B, n, r, fails)
            b = best[row]; b['n'] += 1
            for key in ('II', 'III', 'Np', 'IIx', 'IIoutN', 'IIIoutN'):
                b[key] = max(b[key], r[key])
            if r['tot'] > b['tot']:
                b['tot'] = r['tot']; b['B'] = (n, sorted(B))
        print('mode random seed %d: %d multisets counted exactly in %.0f s; failures %d' % (seed, got, time.time() - t0, len(fails)))
        for row in ROWS:
            b = best[row]; t = TEXT[row]
            print(' ', row, 'multisets', b['n'], '| largest met: beyond F_0', b['tot'], '(row %d)' % t[2], 'II', b['II'], '(%s)' % t[0], 'III', b['III'], '(%d)' % t[1],
                  "N'", b['Np'], 'II without three equal sums', b['IIx'], "II outside N'", b['IIoutN'], "III outside N'", b['IIIoutN'], '| at', b['B'])
    else:
        row = tuple(int(x) for x in sys.argv[4].split(',')); obj = sys.argv[5]
        mods = [945, 945, 2835, 315, 405, 135, 4725, 1485, 3465, 1575, 6615]
        if len(sys.argv) > 6:
            mods = [int(x) for x in sys.argv[6].split(',')]
        t = TEXT[row]; overall = dict(tot=0, II=0, III=0, Np=0, IIx=0, obj=-1, B=None); nev = 0; starts = 0; permod = {}
        while time.time() - t0 < secs:
            n = rng.choice(mods); starts += 1
            for _ in range(200):
                B = build(rng, n, row); r = counts(B, n)
                if r['sizes'] == row: break
            else:
                continue
            if os.environ.get('SEEDB'):
                sn, sb = os.environ['SEEDB'].split(':'); n = int(sn); B = [int(x) for x in sb.split(',')]
                for _ in range(rng.randint(0, 3)):
                    B3 = mutate(rng, B, n, 1, True)
                    if counts(B3, n)['sizes'] == row: B = B3
                r = counts(B, n)
            pairs = rng.random() < 0.6
            j0 = r['j0']; cur = r[obj]; stall = 0; T = 20.0 * (1000 if obj.startswith('soft') else 1)
            tstart = time.time()
            while stall < 400 and time.time() - t0 < secs and time.time() - tstart < 90:
                B2 = mutate(rng, B, n, j0, pairs)
                r2 = counts(B2, n); nev += 1
                if r2['sizes'] != row:
                    continue
                check(B2, n, r2, fails)
                for key in ('tot', 'II', 'III', 'Np', 'IIx'):
                    if r2[key] > overall[key]:
                        overall[key] = r2[key]
                        if key == 'tot': overall['B'] = (n, sorted(B2))
                if r2['tot'] > permod.get(n, (0,))[0]:
                    permod[n] = (r2['tot'], sorted(B2))
                d = r2[obj] - cur
                if d >= 0 or rng.random() < math.exp(d / T):
                    if d > 0: stall = 0
                    else: stall += 1
                    B, cur = B2, r2[obj]
                else:
                    stall += 1
                T = max(1.0, T * 0.99)
        print('mode search seed %d row %s objective %s: %d starts, %d multisets counted exactly in %.0f s; failures %d' % (seed, row, obj, starts, nev, time.time() - t0, len(fails)))
        print('  row numbers: II %s, III %d, row %d' % t)
        print('  largest met: beyond F_0 %d, II %d, III %d, N\' %d, II without three equal sums %d' % (overall['tot'], overall['II'], overall['III'], overall['Np'], overall['IIx']))
        print('  largest beyond F_0 at', overall['B'])
        for n in sorted(permod):
            print('  Z_%d: largest beyond F_0 %d at %s' % (n, permod[n][0], permod[n][1]))
    print('failures:', len(fails))
    for f in fails[:20]:
        print('  ', f)
main()
