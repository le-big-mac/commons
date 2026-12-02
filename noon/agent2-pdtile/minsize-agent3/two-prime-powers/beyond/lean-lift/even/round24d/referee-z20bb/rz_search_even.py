"""Referee's search: classes of twenty under (H10), built to meet or to miss the form of Statement 6,
with and without a kind E at 7 beside; every clause of Statements 5 to 10 is checked by rz_lib.analyse
(violations are listed, not asserted away).  usage: rz_search.py SEED SECONDS [i5]"""
import sys
import time
import random
from rz_lib import analyse, vp

seed = int(sys.argv[1])
limit = float(sys.argv[2])
I5 = int(sys.argv[3]) if len(sys.argv) > 3 else 1
rng = random.Random(seed)


def crt3(r3, m3, r5, m5, rq, mq):
    n = m3 * m5 * mq
    for x in range(r3, n, m3):
        if x % m5 == r5 and x % mq == rq:
            return x
    raise ValueError


def crt_fast(r3, m3, r5, m5, rq, mq):
    # m3, m5, mq coprime
    n = m3 * m5 * mq
    x = 0
    for r, mm in ((r3, m3), (r5, m5), (rq, mq)):
        M = n // mm
        x += r * M * pow(M, -1, mm)
    return x % n


def cut(sz, rng, tight):
    """how a class of sz elements modulo 5^i is cut over the three classes of C"""
    if sz == 3:
        opts = [(1, 1, 1)] if tight else [(1, 1, 1), (2, 1, 0), (3, 0, 0), (2, 1, 0)]
    elif sz == 4:
        opts = [(4, 0, 0), (2, 2, 0)] if tight else [(4, 0, 0), (2, 2, 0), (2, 1, 1), (3, 1, 0), (2, 2, 0), (4, 0, 0)]
    elif sz == 2:
        opts = [(2, 0, 0)] if tight else [(2, 0, 0), (1, 1, 0)]
    else:
        raise ValueError
    c = list(rng.choice(opts))
    rng.shuffle(c)
    return c


def gen(rng):
    m3 = rng.choice([3, 3, 3, 9])
    if I5 == 1:
        m5 = rng.choice([25, 25, 125])
    else:
        m5 = 125
    mq = rng.choice([7, 7, 77, 91, 49])
    n = m3 * m5 * mq
    kmax = vp(m5, 5)
    sizes = rng.choice([(10, 4, 3, 3)] * 6 + [(10, 4, 4, 2)] * 2 + [(9, 4, 4, 3)] + [(8, 4, 4, 4)])
    tight = rng.random() < 0.25
    # which class of C each element lies in
    nD = sizes[0]
    if tight or rng.random() < 0.3:
        dcut = [nD, 0, 0]
    else:
        dcut = list(rng.choice([(nD - 1, 1, 0), (nD - 2, 2, 0), (nD - 2, 1, 1), (nD - 4, 4, 0), (nD - 5, 5, 0),
                                (nD - 4, 2, 2), (nD - 6, 4, 2), (nD - 3, 3, 0)]))
        rng.shuffle(dcut)
    if tight:
        dcut = [nD, 0, 0]
        rng.shuffle(dcut)
    elems = []  # (class of C, class modulo 5^i index, digits above i, residue modulo mq)
    # D: digits above level i
    struct = rng.choice(['b', 'b', 'c', 'c', 'a', 'nearb', 'nearc', 'rand']) if nD == 10 else 'rand'
    nl = kmax - I5  # number of digits above level i
    if struct == 'a' and nl < 2:
        struct = 'b'
    if struct == 'b':
        d1 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
    elif struct == 'c':
        d1 = [0, 0, 0, 0, 0, 0, 1, 2, 3, 4]
    elif struct == 'a':
        x, y = rng.sample(range(5), 2)
        d1 = [x] * 5 + [y] * 5
    elif struct == 'nearb':
        d1 = rng.choice([[0, 0, 0, 1, 2, 2, 3, 3, 4, 4], [0, 0, 0, 0, 1, 1, 2, 2, 3, 4], [0, 0, 1, 1, 2, 2, 3, 3, 3, 3],
                         [0, 0, 0, 1, 1, 1, 2, 2, 3, 4]])
    elif struct == 'nearc':
        d1 = rng.choice([[0, 0, 0, 0, 0, 1, 1, 2, 3, 4], [0, 0, 0, 0, 0, 0, 0, 1, 2, 3], [0, 0, 0, 0, 0, 0, 1, 1, 2, 3],
                         [0, 0, 0, 0, 0, 1, 2, 3, 4, 4]])
    else:
        d1 = [rng.randrange(5) for _ in range(10)]
    d1 = d1[:nD]
    digs = []
    for idx in range(nD):
        dg = [d1[idx]]
        if struct == 'a':
            dg.append(idx % 5)
        while len(dg) < nl:
            dg.append(0 if rng.random() < 0.6 else rng.randrange(5))
        digs.append(dg[:nl])
    # residues modulo mq of D
    q7 = 7
    base = rng.randrange(mq)
    if struct in ('c', 'nearc') and rng.random() < 0.85:
        # the six and one single element in seven classes modulo 7, the other single elements congruent to it
        sev = list(range(7))
        rng.shuffle(sev)
        six_i = [idx for idx in range(nD) if d1[idx] == 0]
        rq = [None] * nD
        hi = base - base % 7
        for pos, idx in enumerate(six_i[:6]):
            rq[idx] = (hi + sev[pos]) % mq
        for idx in range(nD):
            if rq[idx] is None:
                rq[idx] = (hi + sev[6]) % mq
    else:
        mode = rng.choice(['const', 'const', 'pal', 'sub'])
        pal = [base, rng.randrange(mq)]
        if mode == 'const':
            rq = [base] * nD
        elif mode == 'pal':
            rq = [rng.choice(pal) for _ in range(nD)]
        else:
            rq = [pal[sum(1 for j in range(idx) if d1[j] == d1[idx]) % 2] for idx in range(nD)]
    order = list(range(nD))
    rng.shuffle(order)
    kk = [t for t in range(3) for _ in range(dcut[t])]
    for pos, idx in enumerate(order):
        elems.append([kk[pos], 0, digs[idx], rq[idx]])
    # the small classes
    gpal = [rng.randrange(mq) for _ in range(2)]
    cuts = []
    for ci, sz in enumerate(sizes[1:], start=1):
        c = cut(sz, rng, tight and rng.random() < 0.9)
        cuts.append((sz, tuple(sorted(c, reverse=True))))
        same5 = rng.random() < 0.8
        dg0 = [rng.randrange(5) for _ in range(nl)]
        sameq = rng.random() < 0.75
        r0 = rng.choice(gpal)
        for t in range(3):
            for _ in range(c[t]):
                dg = dg0 if same5 else [rng.randrange(5) for _ in range(nl)]
                r = r0 if sameq else rng.choice(gpal + [rng.randrange(mq)])
                elems.append([t, ci, dg, r])
    # a kind E at 7 beside: a union of two classes one full group of even sizes modulo 7
    ksz = [sum(1 for e in elems if e[0] == t) for t in range(3)]
    if min(ksz) == 0 or any(x % 2 for x in ksz):
        return None
    if rng.random() < 0.3 and not (struct == 'c' and tight):
        prs = [(s, t) for (s, t) in ((0, 1), (0, 2), (1, 2)) if ksz[s] + ksz[t] in (14, 16, 18)]
        if prs:
            s, t = rng.choice(prs)
            r = ksz[s] + ksz[t]
            pat = {14: [[2] * 7], 16: [[4] + [2] * 6], 18: [[4, 4] + [2] * 5, [6] + [2] * 6]}[r]
            pat = list(rng.choice(pat))
            rng.shuffle(pat)
            slots = [x for x in range(7) for _ in range(pat[x])]
            rng.shuffle(slots)
            U = [e for e in elems if e[0] in (s, t)]
            for e, x in zip(U, slots):
                e[3] = (e[3] - e[3] % 7 + x) % mq
            third = [e for e in elems if e[0] not in (s, t)]
            small = [e for e in elems if e[0] == (s if ksz[s] <= ksz[t] else t)]
            if len(third) == len(small):
                for e, f in zip(third, small):
                    e[3] = f[3]
            else:
                for e in third:
                    e[3] = rng.choice(U)[3]
    B = []
    low = rng.randrange(5 ** (I5 - 1)) if I5 > 1 else 0
    cls5 = [0, 1, 2, 3]
    for (t, ci, dg, r) in elems:
        r3 = t if m3 == 3 else (t + 3 * rng.randrange(3))
        r5 = low + 5 ** (I5 - 1) * cls5[ci]
        for lev, x in enumerate(dg):
            r5 += x * 5 ** (I5 + lev)
        B.append(crt_fast(r3, m3, r5 % m5, m5, r % mq, mq))
    desc = 'sizes %s struct %s tight %s dcut %s cuts %s' % (sizes, struct, tight, sorted(dcut, reverse=True), cuts)
    ATT['multisets'] += 1
    dsp = sorted(dcut)[1] > 0
    t3 = any(s == 3 and c != (1, 1, 1) for s, c in cuts)
    t4 = any(s == 4 and c not in ((4, 0, 0), (2, 2, 0)) for s, c in cuts)
    t2 = any(s == 2 and c != (2, 0, 0) for s, c in cuts)
    ATT['D in two or three classes of C'] += dsp
    ATT['a class of three not one, one, one'] += t3
    ATT['a class of four cut (2,1,1) or (3,1,0)'] += t4
    ATT['a class of two cut (1,1,0)'] += t2
    ATT['none of these (the cuts of the form)'] += not (dsp or t3 or t4 or t2)
    ATT['exactly one of these'] += (dsp + t3 + t4 + t2 == 1)
    return n, B, desc, struct, tight, dcut


ATT = {'multisets': 0, 'D in two or three classes of C': 0, 'a class of three not one, one, one': 0, 'a class of four cut (2,1,1) or (3,1,0)': 0, 'a class of two cut (1,1,0)': 0, 'none of these (the cuts of the form)': 0, 'exactly one of these': 0}
t0 = time.time()
cnt = 0
rows = {}
nviol = 0
tot = {'Ynew>0': 0, 'YE>0': 0, 'both': 0, 'mixed': 0, 'Dsplit': 0, 'Dsplit,Y>0': 0, 'no live 7': 0, 'with 11 or 13': 0,
       'YE>0 with 11 or 13': 0, 'Ynew>0 with 11 or 13': 0}
bystruct = {}
while time.time() - t0 < limit:
    g = gen(rng)
    if g is None:
        continue
    n, B, desc, struct, tight, dcut = g
    r = analyse(B, n, I5)
    cnt += 1
    sp = r['split']
    row = rows.setdefault(sp, [0, 0, 0, 0, set()])
    row[0] += 1
    row[1] = max(row[1], r['YE'])
    row[2] = max(row[2], r['Ynew'])
    row[3] = max(row[3], r['Z'])
    row[4].add(r['sizes5'])
    if r['Ynew']:
        tot['Ynew>0'] += 1
        key = (r['struct'], sp)
        bystruct[key] = max(bystruct.get(key, 0), r['Ynew'])
    if r['YE']:
        tot['YE>0'] += 1
    if r['Ynew'] and r['YE']:
        tot['both'] += 1
    tot['mixed'] += r.get('mixed', 0)
    if sorted(dcut)[1] > 0:
        tot['Dsplit'] += 1
        if r['Y']:
            tot['Dsplit,Y>0'] += 1
    if n % 11 == 0 or n % 13 == 0:
        tot['with 11 or 13'] += 1
        if r['YE']:
            tot['YE>0 with 11 or 13'] += 1
        if r['Ynew']:
            tot['Ynew>0 with 11 or 13'] += 1
    if r['viol']:
        nviol += 1
        print('VIOLATION', n, B, desc, sorted(set(r['viol'])), flush=True)
    if r['Y'] or r['viol']:
        ws = sorted(set(e for (_, _, w, _) in r['info'] for e in w)) if 'info' in r else []
        print('n=%d split %s %s |Z|=%d E=%d III=%d Y_E=%d Y_new=%d mixed=%d witness e %s B=%s' % (
            n, sp, desc, r['Z'], r['E'], r['ZIII'], r['YE'], r['Ynew'], r.get('mixed', 0), ws, B), flush=True)
print('SUMMARY seed %d i5 %d: multisets %d; with a violation %d; %s' % (seed, I5, cnt, nviol, sorted(tot.items())))
for sp in sorted(rows, reverse=True):
    row = rows[sp]
    print('ROW', sp, 'multisets', row[0], 'largest Y_E', row[1], 'largest Y_new', row[2], 'largest Z', row[3], 'sizes', sorted(row[4]))
print('largest Y_new by (structure, k) and row:', sorted(bystruct.items(), key=str))
print('ATTACK KINDS (even rows only):', sorted(ATT.items()))
