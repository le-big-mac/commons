# Referee's test of Lemma L5 and Lemma H22 (a) on the class of eighteen C = B \ c_b, B one full group (6,4,4,4,4) at
# level 1 of 5, on moduli with 25 or 125, where a higher level of 5 can be live for parts of C.
# usage: l5.py SECONDS SEED K Q5 QS...     modulus 3^K * Q5 * prod QS,  Q5 = 25 or 125
import sys, time, random
import numpy as np
import cnt22 as L

secs = float(sys.argv[1])
seed = int(sys.argv[2])
K = int(sys.argv[3])
Q5 = int(sys.argv[4])
QS = [int(x) for x in sys.argv[5:]]
n = 3 ** K * Q5
for q in QS:
    n *= q
rng = random.Random(seed)
mods = [3 ** K, Q5] + QS
coef = []
for mm in mods:
    o = n // mm
    coef.append(o * pow(o, -1, mm) % n)
divs = L.divisors(n)


def live(U, p, k):
    g = {}
    for b in U:
        g.setdefault(b % p ** (k - 1), set()).add(b % p ** k)
    return any(len(v) == p for v in g.values())


def top_live(U, e):
    for p in L.prime_list(e):
        k = 0
        x = e
        while x % p == 0:
            x //= p
            k += 1
        if not live(U, p, k):
            return False
    return True


def tree(idx, level, out):
    if level >= K or len(idx) <= 1:
        return
    if rng.random() < 0.3:
        dg = rng.randrange(3)
        for u in idx:
            for t in u:
                out[t][level] = dg
        tree(idx, level + 1, out)
        return
    parts = [[], [], []]
    for u in idx:
        parts[rng.randrange(3)].append(u)
    for dg, p in enumerate(parts):
        for u in p:
            for t in u:
                out[t][level] = dg
        tree(p, level + 1, out)


SPL = [(3, 3, 3), (3, 3, 3), (7, 1, 1), (5, 2, 2), (4, 3, 2), (5, 3, 1), (6, 2, 1), (4, 4, 1), (6, 3), (5, 4), None]
t0 = time.time()
num = 0
stat = {}
nonvac = 0
nonvacU = 0
unions = {}
fails = 0
while time.time() - t0 < secs:
    dig = [[0] * K for _ in range(18)]
    pairs = [[2 * u, 2 * u + 1] for u in range(9)]
    kind = rng.choice(SPL)
    if kind is None:
        tree(pairs, 0, dig)
    else:
        sh = pairs[:]
        rng.shuffle(sh)
        pos = 0
        for c, s in enumerate(kind):
            part = sh[pos:pos + s]
            pos += s
            for u in part:
                for t in u:
                    dig[t][0] = c
            if s == 3 and rng.random() < 0.6:
                lv = rng.randrange(1, K)
                for w, u in enumerate(part):
                    for t in u:
                        dig[t][lv] = w
            else:
                tree(part, 1, dig)
    if rng.random() < 0.2:
        dig[rng.randrange(18)][rng.randrange(K)] = rng.randrange(3)
    # modulo 5: classes of sizes 6, 4, 4, 4 on the residues 1..4 (the residue 0 is the missing class c_b)
    al = rng.random() < 0.7
    units = pairs[:] if al else [[t] for t in range(18)]
    rng.shuffle(units)
    order = [t for u in units for t in u]
    r5 = [None] * 18
    cls = [order[:6], order[6:10], order[10:14], order[14:]]
    for c, v in enumerate(cls):
        for t in v:
            r5[t] = c + 1
    # the higher digits of 5: the class of six gets five different second digits often
    d2 = [rng.randrange(5) for _ in range(18)]
    d3 = [rng.randrange(5) for _ in range(18)]
    six = cls[0][:]
    rng.shuffle(six)
    mode = rng.random()
    if mode < 0.45:
        for w, t in enumerate(six[:5]):
            d2[t] = w
        d2[six[5]] = rng.randrange(5)          # (2,1,1,1,1) at level 2
    elif mode < 0.75 and Q5 == 125:
        for t in six[:5]:
            d2[t] = 0
        for w, t in enumerate(six[:5]):
            d3[t] = w                        # five single elements at level 3
        d2[six[5]] = rng.randrange(5)
        d3[six[5]] = rng.randrange(5)
    for v in cls[1:]:
        if rng.random() < 0.7:
            a, b = rng.randrange(5), rng.randrange(5)
            c3, c4 = rng.randrange(5), rng.randrange(5)
            for w, t in enumerate(v):
                d2[t] = a if w < 2 or rng.random() < 0.5 else b
                d3[t] = c3 if w < 2 or rng.random() < 0.5 else c4
    rs = []
    for t in range(18):
        x = r5[t] + 5 * d2[t] + (25 * d3[t] if Q5 == 125 else 0)
        row = [x]
        for q in QS:
            row.append(None)
        rs.append(row)
    for qi, q in enumerate(QS):
        for u in range(9):
            c = rng.randrange(q)
            rs[2 * u][1 + qi] = c
            rs[2 * u + 1][1 + qi] = c if rng.random() < 0.85 else rng.randrange(q)
    C = []
    for t in range(18):
        x = sum(dg * 3 ** k for k, dg in enumerate(dig[t])) * coef[0]
        for c, r in zip(coef[1:], rs[t]):
            x += c * r
        C.append(x % n)
    num += 1
    # the 3-split of C
    j1 = 1
    while j1 <= K and len(set(c % 3 ** j1 for c in C)) == 1:
        j1 += 1
    cc = {}
    for t, c in enumerate(C):
        cc.setdefault(c % 3 ** j1, []).append(t)
    split = tuple(sorted((len(v) for v in cc.values()), reverse=True)) if j1 <= K else (18,)
    # Lemma L5, first sentence, for U = C, the unions of two 3-classes and random even parts
    parts = [list(range(18))]
    cl3 = list(cc.values()) if j1 <= K else []
    for a in range(len(cl3)):
        for b in range(a + 1, len(cl3)):
            if (len(cl3[a]) + len(cl3[b])) % 2 == 0:
                parts.append(cl3[a] + cl3[b])
    for _ in range(3):
        k = rng.choice([6, 8, 10, 12, 14, 16])
        sub = rng.sample(range(18), k)
        if rng.random() < 0.7:
            # keep five elements of the class of six
            sub = list(set(six[:5]) | set(rng.sample([t for t in range(18) if t not in six[:5]], k - 5 - (k - 5) % 2 + 1)))
            if len(sub) % 2:
                continue
        parts.append(sub)
    for part in parts:
        U = [C[t] for t in part]
        u = len(U)
        h = u // 2
        nv = False
        for e in divs:
            if e % 3 == 0 or e % 5 != 0:
                continue
            if not top_live(U, e):
                continue
            nv = True
            if L.bad_at(U, e, h).any():
                fails += 1
                print('FAILURE L5 first sentence: U', U, 'e*', e, 'n', n, flush=True)
        if nv:
            nonvacU += 1
            if u == 18:
                nonvac += 1
        if u <= 16:
            NP = L.nprime(U, n, h)
            c = int(NP.sum())
            st = unions.setdefault(u, [0, 0])
            st[0] += 1
            st[1] = max(st[1], c)
            bad = False
            if u <= 12 and c > 0:
                bad = True
            if u == 14 and c > 0:
                # only the two constant signings: indices (0, 0) and (last, last)
                if c > 2 or not (NP[0, 0] or NP[-1, -1]) or int(NP[0, 0]) + int(NP[-1, -1]) != c:
                    bad = True
            if u == 16 and c > 8:
                bad = True
            if bad:
                fails += 1
                print('FAILURE L5 consequence: U', U, '|N\'(U)|', c, 'n', n, flush=True)
    # Lemma H22 (a): |Z(C)| by the 3-split
    Z = int(L.zset(C, n, 9).sum())
    lim = {(14, 2, 2): 8334, (10, 4, 4): 8330, (8, 6, 4): 8304, (6, 6, 6): 8432}.get(split, 8412)
    st = stat.setdefault(split, [0, 0])
    st[0] += 1
    st[1] = max(st[1], Z)
    if Z > lim:
        fails += 1
        print('FAILURE H22 (a): C', C, 'split', split, 'Z', Z, 'limit', lim, 'n', n, flush=True)
print('done: n', n, 'classes of eighteen', num, 'failures', fails, 'with a live top level of 5 (U = C):', nonvac, 'parts U with one:', nonvacU, 'seconds', round(time.time() - t0))
print('   |Z(C)| largest by 3-split [count, largest]:', dict(sorted(stat.items(), key=str)))
print('   N\'(U) by |U| [count, largest]:', dict(sorted(unions.items())))
