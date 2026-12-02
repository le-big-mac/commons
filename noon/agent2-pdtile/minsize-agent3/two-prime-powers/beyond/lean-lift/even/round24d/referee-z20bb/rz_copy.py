"""Referee's family "copy": rows (16,2,2), (12,4,4), (8,6,6); the union A of the large class and one small class
is laid out for a signing of the kind E at 7, at 7*11 or at 7*13 (the structures of R14a's Fact E16 and R16a's
Fact E18+), the other small class copies the first modulo n/3; the sizes modulo 5 obey (H10), in about half of
the cases in the form of Statement 6 (so that the new kind stands beside the kind E).  Every multiset is counted
exactly and checked against every clause by rz_lib.analyse.   usage: rz_copy.py SEED SECONDS"""
import sys
import time
import random
from rz_lib import analyse

seed = int(sys.argv[1])
limit = float(sys.argv[2])
rng = random.Random(seed)


def crt(parts):
    n = 1
    for _, mm in parts:
        n *= mm
    x = 0
    for r, mm in parts:
        if mm > 1:
            M = n // mm
            x += (r % mm) * M * pow(M, -1, mm)
    return x % n


def pattern(r, q, rng):
    """residues modulo 7 and modulo q (q = 1, 11, 13) for r elements carrying a signing of the kind E; returns a
    list of (res7, resq) in a fixed role order"""
    c7 = list(range(7))
    rng.shuffle(c7)
    beta = c7[6]
    out = []
    if q == 1:
        sizes = {14: [[2] * 7], 16: [[4] + [2] * 6], 18: [[4, 4] + [2] * 5, [6] + [2] * 6]}[r]
        sz = list(rng.choice(sizes))
        rng.shuffle(sz)
        for x in range(7):
            out += [(c7[x], 0)] * sz[x]
        return out
    cq = list(range(q))
    rng.shuffle(cq)
    if q == 11 and r == 16:      # (6,1^10) at 11; the six and one single element in seven classes modulo 7
        out += [(c7[x], cq[0]) for x in range(6)]
        out += [(beta, cq[1 + x]) for x in range(10)]
    elif q == 11 and r == 18:
        if rng.random() < 0.5:   # (6,3,1^9): sum 4
            gam = c7[0]
            out += [(c7[x], cq[0]) for x in range(6)]
            out += [(gam, cq[1]), (beta, cq[1]), (gam, cq[1])]
            out += [(beta, cq[2 + x]) for x in range(9)]
        else:                    # (8,1^10): sum 18
            out += [(c7[x], cq[0]) for x in range(6)] + [(beta, cq[0])] * 2
            out += [(beta, cq[1 + x]) for x in range(10)]
    elif q == 13 and r == 18:    # (6,1^12) at 13: sum 6
        out += [(c7[x], cq[0]) for x in range(6)]
        out += [(beta, cq[1 + x]) for x in range(12)]
    else:
        return None
    return out


ROWS = {(16, 2, 2): 18, (12, 4, 4): 16, (8, 6, 6): 14}


def gen(rng):
    row = rng.choice([(16, 2, 2)] * 3 + [(12, 4, 4)] * 2 + [(8, 6, 6)])
    big, sm = row[0], row[1]
    r = big + sm
    q = rng.choice([1, 11, 11, 13])
    pat = pattern(r, q, rng)
    if pat is None:
        return None
    m5 = rng.choice([25, 25, 125])
    n = 3 * m5 * 7 * q
    # sizes modulo 5: each class (x in the large class, y in each small class), size x + 2y
    sizes = rng.choice([(10, 4, 3, 3)] * 5 + [(10, 4, 4, 2)] * 2 + [(9, 4, 4, 3), (8, 4, 4, 4)])
    sols = []

    def rec(i, xs, ys):
        if i == len(sizes):
            if sum(xs) == big and sum(ys) == sm:
                sols.append((tuple(xs), tuple(ys)))
            return
        for y in range(0, sizes[i] // 2 + 1):
            x = sizes[i] - 2 * y
            rec(i + 1, xs + [x], ys + [y])
    rec(0, [], [])
    if not sols:
        return None
    tight = [s for s in sols if s[1][0] == 0]
    xs, ys = rng.choice(tight) if (tight and rng.random() < 0.6) else rng.choice(sols)
    nl = 1 if m5 == 25 else 2
    struct = rng.choice(['b', 'b', 'c', 'a', 'rand']) if sizes[0] == 10 else 'rand'
    if struct == 'a' and nl < 2:
        struct = 'b'
    d1 = {'b': [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], 'c': [0, 0, 0, 0, 0, 0, 1, 2, 3, 4], 'a': [0] * 5 + [1] * 5,
          'rand': [rng.randrange(5) for _ in range(10)]}[struct]
    # the elements of A: (class of C: 0 large, 1 small), residue modulo m5
    A = []
    for ci, sz in enumerate(sizes):
        if ci == 0:
            idxs = list(range(sizes[0]))
            rng.shuffle(idxs)
            digs = []
            for idx in idxs:
                dg = [d1[idx]]
                if struct == 'a':
                    dg.append(idx % 5)
                while len(dg) < nl:
                    dg.append(0)
                digs.append(dg)
            # the elements of D in the small classes come in pairs of copies: take xs[0] for the large class, ys[0] for the small
            take = digs[:xs[0] + ys[0]]
        else:
            dg0 = [rng.randrange(5) for _ in range(nl)]
            same = rng.random() < 0.85
            take = [dg0 if same else [rng.randrange(5) for _ in range(nl)] for _ in range(xs[ci] + ys[ci])]
        for pos, dg in enumerate(take):
            r5 = ci + sum(x * 5 ** (1 + lev) for lev, x in enumerate(dg))
            A.append((0 if pos < xs[ci] else 1, r5 % m5))
    assert len(A) == r
    roles = list(range(r))
    rng.shuffle(roles)
    B = []
    for (kc, r5), ro in zip(A, roles):
        r7, rq = pat[ro]
        if kc == 0:
            B.append(crt([(0, 3), (r5, m5), (r7, 7), (rq, q)]))
        else:
            B.append(crt([(1, 3), (r5, m5), (r7, 7), (rq, q)]))
            B.append(crt([(2, 3), (r5, m5), (r7, 7), (rq, q)]))
    if len(B) != 20:
        return None
    # (H10): the copies must not push a class above its size
    c = {}
    for b in B:
        c[b % 5] = c.get(b % 5, 0) + 1
    s = sorted(c.values(), reverse=True)
    if not (len(s) <= 4 and s[0] <= 10 and all(x <= 4 for x in s[1:])):
        return None
    return n, B, 'row %s q %d sizes %s cut %s/%s struct %s' % (row, q, sizes, xs, ys, struct)


t0 = time.time()
cnt = 0
nviol = 0
rows = {}
withq = {1: [0, 0], 11: [0, 0], 13: [0, 0]}
sums_met = {}
both = 0
mixed = 0
while time.time() - t0 < limit:
    g = gen(rng)
    if g is None:
        continue
    n, B, desc = g
    r = analyse(B, n, 1)
    cnt += 1
    q = 11 if n % 11 == 0 else (13 if n % 13 == 0 else 1)
    withq[q][0] += 1
    if r['YE']:
        withq[q][1] += 1
    sp = r['split']
    row = rows.setdefault(sp, [0, 0, 0, 0])
    row[0] += 1
    row[1] = max(row[1], r['YE'])
    row[2] = max(row[2], r['Ynew'])
    row[3] = max(row[3], r['Z'])
    if r['YE'] and r['Ynew']:
        both += 1
    mixed += r.get('mixed', 0)
    K = r.get('K')
    for (s, sums, wits, isE) in r.get('info', []):
        if isE:
            for (p, qq) in ((0, 1), (0, 2), (1, 2)):
                d = abs(sums[p] - sums[qq])
                if d:
                    key = (len(K[p]) + len(K[qq]), d, tuple(sorted(set(11 if e % 11 == 0 else (13 if e % 13 == 0 else 7) for e in wits))))
                    sums_met[key] = sums_met.get(key, 0) + 1
    if r['viol']:
        nviol += 1
        print('VIOLATION', n, B, desc, sorted(set(r['viol'])), flush=True)
    if r['Y']:
        ws = sorted(set(e for (_, _, w, _) in r['info'] for e in w))
        print('n=%d split %s %s |Z|=%d Y_E=%d Y_new=%d mixed=%d witness e %s B=%s' % (n, sp, desc, r['Z'], r['YE'], r['Ynew'], r.get('mixed', 0), ws, B), flush=True)
print('SUMMARY copy seed %d: multisets %d; with a violation %d; with Y_E and Y_new both %d; mixed signings %d; by q (multisets, with Y_E not empty): %s'
      % (seed, cnt, nviol, both, mixed, sorted(withq.items())))
for sp in sorted(rows, reverse=True):
    print('ROW', sp, 'multisets', rows[sp][0], 'largest Y_E', rows[sp][1], 'largest Y_new', rows[sp][2], 'largest Z', rows[sp][3])
print('pairs with unequal sums of the signings of Y_E: (elements of the union, |difference|, largest primes of the witness e) -> signings:', sorted(sums_met.items()))
