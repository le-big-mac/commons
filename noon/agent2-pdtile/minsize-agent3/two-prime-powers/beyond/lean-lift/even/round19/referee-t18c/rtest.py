# Referee's test of the table on built multisets: every 3-split, split levels 1, 2 and 3; exact counts (rcount),
# every column asserted through rcheck.check.  Also Lemma 15s on fifteen elements.
# usage: rtest.py rows SEED PER_SPLIT   |   rtest.py named FILE   |   rtest.py fifteen SEED COUNT
import sys, random, time, json, re
import numpy as np
from rcount import Counter, parts, split3
from rcheck import check
from rrows import splits18, row


def build(sp, rnd, A, primes=(5, 7)):
    """eighteen elements of Z_(3^A * prod primes) with 3-split sp at level 1; classes are random 3-trees,
    often made of pairs; residues at 5 and 7 from few values"""
    P3 = 3 ** A
    n = P3
    for p in primes:
        n *= p
    res = []
    style = rnd.choice(['pairs', 'pairs', 'free', 'deep'])
    for k, s in enumerate(sp):
        units = []
        if style == 'pairs' and s % 2 == 0:
            cnt = [2] * (s // 2)
        elif style == 'pairs':
            cnt = [2] * (s // 2) + [1]
        elif style == 'deep':
            cnt = []
            left = s
            while left:
                c = rnd.choice([1, 2, 2, 3, 4])
                c = min(c, left)
                cnt.append(c); left -= c
        else:
            cnt = [1] * s
        for c in cnt:
            r3 = k
            for l in range(1, A):
                r3 += 3 ** l * rnd.choice([0, 0, 0, 1, 2])
            units.append((r3, c))
        for r3, c in units:
            res += [r3] * c
    B = []
    vals = {p: [rnd.randrange(p) for _ in range(rnd.choice([1, 2, 3, 4, 5, 5, 5, 7]))] for p in primes}
    prev = None
    for i, r3 in enumerate(res):
        if prev is not None and prev[0] == r3 and rnd.random() < 0.8:
            rp = prev[1]
        else:
            rp = {p: rnd.choice(vals[p]) for p in primes}
        prev = (r3, rp)
        # CRT
        x = r3
        mod = P3
        for p in primes:
            # x' = x mod mod, = rp[p] mod p
            t = ((rp[p] - x) * pow(mod, -1, p)) % p
            x += mod * t
            mod *= p
        B.append(x % n)
    return n, sorted(B)


def run_rows(seed, per):
    rnd = random.Random(seed)
    cnts = {}
    t0 = time.time()

    def counter(n):
        if n not in cnts:
            cnts[n] = Counter(n, seed=seed)
        return cnts[n]

    stats = {}
    nfail = 0
    total = {1: 0, 2: 0, 3: 0}
    for sp in splits18():
        for it in range(per):
            lvl = rnd.choice([1, 1, 2, 3])
            if lvl == 1:
                n, B = build(sp, rnd, 4, primes=rnd.choice([(5, 7), (5, 7), (5, 7), (5, 11), (7, 11), (5, 13), (25,)]))
            elif lvl == 2:
                n1, B1 = build(sp, rnd, 4)
                n = 3 * n1
                c = rnd.randrange(3)
                B = sorted((3 * b + c) % n for b in B1)
            else:
                n1, B1 = build(sp, rnd, 3)
                n = 9 * n1
                c = rnd.randrange(9)
                B = sorted((9 * b + c) % n for b in B1)
            p = parts(counter(n), B)
            if p['split'] != sp or p['j0'] != lvl:
                continue
            total[lvl] += 1
            f = check(p)
            if f:
                nfail += 1
                print('FAIL', sp, 'level', lvl, 'Z_%d' % n, B, f, p, flush=True)
            st = stats.setdefault(sp, {'n': 0, 'badout': 0, 'III': 0, 'S': 0, 'II': 0, 'Np': 0, 'lv': set()})
            st['n'] += 1
            st['lv'].add(lvl)
            st['badout'] = max(st['badout'], p['badout'])
            st['III'] = max(st['III'], p['IIIout'])
            st['Np'] = max(st['Np'], p['Nprime'])
            st['S'] = max(st['S'], p.get('Sprime', 0))
            st['II'] = max(st['II'], p['II'])
    print('seed', seed, ': multisets by split level', total, '; failures', nfail, '; seconds %.0f' % (time.time() - t0))
    print('| 3-split | multisets | levels | largest badout met | row | largest IIIout met | column III | largest S or II met | largest Nprime met |')
    for sp in splits18():
        st = stats.get(sp)
        if st is None:
            print('|', sp, '| 0 |')
            continue
        E, S, III, Np = [int(x) for x in row(sp)]
        tot = 8984 if sp == (6, 6, 6) else E + S + III + Np
        ev = len(sp) == 3 and all(x % 2 == 0 for x in sp)
        print('|', sp, '|', st['n'], '|', sorted(st['lv']), '|', st['badout'], '|', tot, '|', st['III'], '|', III, '|',
              st['S'] if ev else st['II'], '|', st['Np'], '|')


def run_named(path):
    cnts = {}
    k = 0
    for line in open(path, encoding='utf-8'):
        if line.startswith('#'):
            continue
        m = re.match(r'^\s*(\d+)\s*:\s*([0-9, ]+)$', line.strip())
        if not m:
            continue
        n = int(m.group(1)); B = [int(t) for t in m.group(2).split(',')]
        if len(B) != 18 or n % 2 == 0 or max(B) >= n:
            print('skipped line:', line.strip()[:80]); continue
        if n not in cnts:
            cnts[n] = Counter(n)
        p = parts(cnts[n], B)
        f = check(p)
        k += 1
        print('Z_%d' % n, B, 'bad', p['bad'], 'split', p['split'], 'level', p['j0'], 'E', p.get('Eevent'), 'S', p.get('Sprime'),
              'II', p['II'], 'IIIout', p['IIIout'], 'Nprime', p['Nprime'], 'badout', p['badout'], 'FAIL' if f else 'ok', f)
    print('named multisets counted:', k)


def run_fifteen(seed, count):
    rnd = random.Random(seed)
    T15 = (15015, [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375])
    cnts = {}
    worst = {}
    nfail = 0
    cases = [T15]
    for it in range(count):
        n = rnd.choice([315, 945, 3465, 2835, 1485])
        f3 = 0
        while n % 3 ** (f3 + 1) == 0:
            f3 += 1
        B = []
        style = rnd.random()
        nv = rnd.choice([1, 2, 3, 5])
        base = [rnd.randrange(n) for _ in range(nv)]
        for i in range(15):
            if style < 0.5 and B and rnd.random() < 0.5:
                B.append(rnd.choice(B))
            else:
                b = rnd.choice(base)
                # change the residue modulo a power of 3 or one prime
                q = rnd.choice([3 ** rnd.randrange(1, f3 + 1), n // 3 ** f3])
                B.append((b + (n // q) * rnd.randrange(q)) % n)
        cases.append((n, sorted(B)))
    # the split (13,1,1) made on purpose from the T15 multiset's kind: thirteen in one class, two single
    for it in range(count // 3):
        n = rnd.choice([945, 3465, 2835])
        B = [3 * rnd.choice([0, 0, 1, 5, 7, 35, 21, 15, rnd.randrange(n // 3)]) % n for _ in range(13)]
        B += [(1 + 3 * rnd.randrange(n // 3)) % n, (2 + 3 * rnd.randrange(n // 3)) % n]
        cases.append((n, sorted(B)))
    for n, B in cases:
        if n not in cnts:
            cnts[n] = Counter(n)
        c = cnts[n]
        tot = None
        for d in c.divs:
            a = c.bad_at(B, d)
            tot = a if tot is None else (tot | a)
        sums = c.allsums([1] * 15)
        other = 2 * int((tot & (np.abs(sums) != 3)).sum())
        bad = 2 * int(tot.sum())
        j0, cls = split3(B, n)
        sp = tuple(len(x) for x in cls)
        lim = 1236 if sp == (13, 1, 1) else 4384
        if other > lim or bad > 4654 or (sp != (13, 1, 1) and bad > 4384):
            nfail += 1
            print('FAIL fifteen', n, B, sp, bad, other)
        key = '(13,1,1)' if sp == (13, 1, 1) else 'other'
        w = worst.setdefault(key, [0, 0, 0])
        w[0] += 1; w[1] = max(w[1], bad); w[2] = max(w[2], other)
        if (n, B) == T15:
            print('the fifteen-element text\'s multiset on Z_15015: split', sp, 'bad', bad, 'with a sum other than +-3:', other)
    print('fifteen elements, seed', seed, ': by kind (multisets, largest bad, largest "sum other than +-3"):', worst, '; failures', nfail)


if __name__ == '__main__':
    if sys.argv[1] == 'rows':
        run_rows(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == 'named':
        run_named(sys.argv[2])
    else:
        run_fifteen(int(sys.argv[2]), int(sys.argv[3]))
