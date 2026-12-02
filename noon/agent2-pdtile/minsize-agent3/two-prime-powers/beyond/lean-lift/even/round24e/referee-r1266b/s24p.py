# Referee's test of Lemma S1266 and Theorem R1266 on multisets of the row (12,6,6), single elements and pairs,
# on moduli with 25 and with 9: two large unions, one, none.  usage: s24ref.py n SEED SECONDS
import sys, random, time
from s24lib import *
n = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
pp = dict(factor(n)); rng = random.Random(seed)
a3 = pp[3]; a5 = pp.get(5, 0)
def comps(total, k):
    if k == 1:
        yield (total,); return
    for a in range(total + 1):
        for r in comps(total - a, k - 1): yield (a,) + r
# the triples of vectors with both unions large
C6 = list(comps(6, 5)); C12 = list(comps(12, 5))
TR = []; TRtop = []; TReven = []
for kX in C12:
    ok = [kY for kY in C6 if tuple(sorted((a + b for a, b in zip(kX, kY)), reverse=True)) in LIST5]
    for kY in ok:
        for kZ in ok:
            t = (kX, kY, kZ); TR.append(t)
            s = tuple(sorted((a + b + c for a, b, c in zip(*t)), reverse=True))
            if s in ((6,6,4,4,4), (8,4,4,4,4)): TRtop.append(t)
            if all(v % 2 == 0 for k in t for v in k): TReven.append(t)
FORCE = sys.argv[4] if len(sys.argv) > 4 else None
ONE = []; ONEany = []
for kX in C12:
    ok = [kY for kY in C6 if tuple(sorted((a + b for a, b in zip(kX, kY)), reverse=True)) in LIST5]
    for kY in ok:
        for kZ in C6:
            if tuple(sorted((a + b for a, b in zip(kX, kZ)), reverse=True)) in LIST5: continue
            t = (kX, kY, kZ)
            s_ = tuple(sorted((a + b + c for a, b, c in zip(*t)), reverse=True))
            if s_ in ((6,6,4,4,4), (8,4,4,4,4)): ONE.append(t)
            elif s_ in NB and kX <= tuple(reversed(kX)) : ONEany.append(t)
ONEeven = [t for t in ONE if all(v % 2 == 0 for k in t for v in k)]
ONEanyeven = [t for t in ONEany if all(v % 2 == 0 for k in t for v in k)]
print("triples with exactly one union large: under the two top lists %d (all even: %d); under other heavy lists (a part) %d (all even: %d)" % (len(ONE), len(ONEeven), len(ONEany), len(ONEanyeven)), flush=True)
TRten = [t for t in TR if max(a + b for a, b in zip(t[0], t[1])) == 10 or max(a + b for a, b in zip(t[0], t[2])) == 10]
def tree3(k, levels, rng):
    # digits of k elements at the levels above the split level: whole, split in three, or free
    out = [0] * k
    for l in range(levels):
        st = rng.random()
        if st < 0.35: dig = [0] * k
        elif st < 0.75: dig = [(t * 3) // k if k % 3 == 0 else t % 3 for t in range(k)]
        else: dig = [rng.randrange(3) for _ in range(k)]
        for t in range(k): out[t] += dig[t] * 3**l
    return out
def sub5(sizes_by_class, rng, pairs):
    # second digits of 5 inside each class of the first level
    out = []
    for r in sizes_by_class:
        st = rng.random()
        if st < 0.4 or r < 2: dig = [0] * r
        elif st < 0.75:
            full = {5: [1]*5, 6: [2,1,1,1,1], 10: [2]*5, 12: [4,2,2,2,2], 8: [4,1,1,1,1], 14: [6,2,2,2,2], 16: [4,4,4,2,2], 7: [3,1,1,1,1], 9: [5,1,1,1,1]}
            if r in full: dig = [q for q, sz in enumerate(full[r]) for _ in range(sz)]
            elif r % 2 == 0: dig = [t // 2 % 5 for t in range(r)]
            else: dig = [t % 5 for t in range(r)]
        else: dig = [rng.randrange(5) for _ in range(r)]
        out.append(dig)
    return out
def build(rng):
    pairs = rng.random() < 0.45
    r = rng.random()
    if r < 0.40:   kind = 'both'
    elif r < 0.75: kind = 'top'       # B one full group (6,6,4,4,4) or (8,4,4,4,4), X, Y, Z placed freely
    elif r < 0.90: kind = 'free'
    else:          kind = 'x12'       # X one class modulo 5
    if FORCE: kind = FORCE
    perm = list(range(5)); rng.shuffle(perm)
    if kind == 'plant':
        # second look: B one full group (6,6,4,4,4) at 5; one class of six elements (Z or Y) has one element in each
        # six of B and four elsewhere; the two classes of five of the other union are full groups (1^5) at 25
        pairs = False
        k = [[12, 0, 0, 0, 0], [6, 0, 0, 0, 0], [6, 0, 0, 0, 0]]
        c1, c2, c3, c4, c5 = perm
        slots = [c1] * 5 + [c2] * 5 + [c4] * 4 + [c5] * 4
        second = [0, 1, 2, 3, 4] + [0, 1, 2, 3, 4] + [rng.randrange(5)] * 4 + [rng.randrange(5)] * 4
        if rng.random() < 0.3: second[10:14] = [0, 0, 1, 1]
        idx = list(range(18)); rng.shuffle(idx); xs = sorted(idx[:12]); ys = sorted(idx[12:])
        dA = [slots[t] + 5 * second[t] for t in xs]; dB = [slots[t] + 5 * second[t] for t in ys]
        rest = rng.choice([[c3] * 4, [c3] * 4, [c3, c3, c4, c5]])
        dC = [c1 + 5 * rng.randrange(5), c2 + 5 * rng.randrange(5)] + [c + 5 * rng.randrange(5) for c in rest]
        plant_d5 = [dA, dB, dC] if rng.random() < 0.5 else [dA, dC, dB]
    elif kind in ('one', 'oneany'):
        if kind == 'one': t = rng.choice(ONEeven if pairs else ONE)
        else: t = rng.choice(ONEanyeven if pairs else ONEany)
        k = [[t[w][perm[c]] for c in range(5)] for w in range(3)]
        if rng.random() < 0.5: k = [k[0], k[2], k[1]]
    elif kind == 'both':
        q = rng.random()
        t = rng.choice(TReven if pairs else (TRtop if q < 0.45 else (TRten if q < 0.65 else TR)))
        k = [[t[w][perm[c]] for c in range(5)] for w in range(3)]
    elif kind == 'top':
        s = rng.choice([(6,6,4,4,4), (8,4,4,4,4)]); s = [s[perm[c]] for c in range(5)]
        while True:
            if pairs:
                slots = [c for c in range(5) for _ in range(s[c] // 2)]; rng.shuffle(slots)
                k = [[2 * slots[0:6].count(c) for c in range(5)], [2 * slots[6:9].count(c) for c in range(5)], [2 * slots[9:12].count(c) for c in range(5)]]
            else:
                slots = [c for c in range(5) for _ in range(s[c])]; rng.shuffle(slots)
                k = [[slots[0:12].count(c) for c in range(5)], [slots[12:18].count(c) for c in range(5)], [slots[18:24].count(c) for c in range(5)]]
            break
    elif kind == 'free':
        m = 2 if pairs else 1
        k = [[0] * 5 for _ in range(3)]
        for w, tot in enumerate((12, 6, 6)):
            for _ in range(tot // m): k[w][rng.randrange(5)] += m
    else:
        k = [[0] * 5 for _ in range(3)]; k[0][perm[0]] = 12
        m = 2 if pairs else 1
        for w in (1, 2):
            for _ in range(6 // m): k[w][rng.randrange(5)] += m
    # digits of 5: first level by k; second level inside the classes of B modulo 5
    d5 = [[c for c in range(5) for _ in range(k[w][c])] for w in range(3)]
    if a5 >= 2:
        allidx = [(w, t) for w in range(3) for t in range(len(d5[w]))]
        byc = {}
        for w, t in allidx: byc.setdefault(d5[w][t], []).append((w, t))
        cls = sorted(byc)
        if pairs:
            # keep pairs: elements 2t, 2t+1 of a class of X, Y, Z in one class modulo 5 are a pair (k even, sorted)
            for c in cls:
                members = sorted(byc[c]); half = members[0::2]; assert len(members) % 2 == 0
                dig = sub5([len(half)], rng, True)[0]
                rng.shuffle(dig) if rng.random() < 0.5 else None
                for (w, t), dd in zip(half, dig):
                    d5[w][t] += 5 * dd
                for (w, t), (w2, t2) in zip(members[0::2], members[1::2]):
                    assert w == w2; d5[w2][t2] = d5[w][t]
        else:
            for c in cls:
                members = byc[c][:]
                if rng.random() < 0.5: rng.shuffle(members)
                dig = sub5([len(members)], rng, False)[0]
                for (w, t), dd in zip(members, dig): d5[w][t] += 5 * dd
    if kind == 'plant': d5 = plant_d5
    # other primes: a structure for the 24 elements (pairs kept in pairs mode), aligned or shuffled
    res = {}
    for q in pp:
        if q in (3, 5): continue
        st = rng.random()
        if q == 7: sizes = rng.choice([[4,4,4,4,4,2,2], [4,4,4,4,4,2,2], [6,4,4,4,2,2,2], [24], [8,4,4,2,2,2,2], [12, 12]])
        elif q == 11: sizes = rng.choice([[4] + [2] * 10, [24], [3] + [2] * 9 + [1] * 3 if not pairs else [4] + [2] * 10])
        else: sizes = [24]
        if pairs: slots = [c for c, sz in enumerate(sizes) for _ in range(sz // 2)]
        else: slots = [c for c, sz in enumerate(sizes) for _ in range(sz)]
        if st < 0.6: rng.shuffle(slots)
        if not pairs and rng.random() < 0.3:      # a few single elements moved
            for _ in range(rng.choice([1, 2, 3])): slots[rng.randrange(len(slots))] = rng.randrange(q)
        res[q] = slots
    # 3: X = 0, Y = 1, Z = 2 at the split level j0 (1, or 2 on a modulus with 9), tree-shaped above
    j0 = 1 if (a3 == 1 or rng.random() < 0.75) else 2
    up = a3 - j0
    base = 3**(j0 - 1)
    d3 = [[w * base + 3**j0 * x for x in tree3((6 if pairs else 12) if w == 0 else (3 if pairs else 6), up, rng)] for w in range(3)]
    out = []
    pos = 0
    for w, tot in enumerate((12, 6, 6)):
        els = []
        cnt = tot // 2 if pairs else tot
        for t in range(cnt):
            mods = [3**a3]; rs = [d3[w][t]]
            if a5: mods.append(5**a5); rs.append(d5[w][2 * t if pairs else t] % 5**a5)
            for q in res: mods.append(q); rs.append(res[q][pos + t])
            x = crt(rs, mods)
            els += [x, x] if pairs else [x]
        pos += cnt
        out.append(els)
    return out, kind, pairs
t0 = time.time()
st = {}
mx = dict(S=0, SN=0, tot=0, IIIo=0, D=0, n_notlarge=0, sxo=0, o=0, E_IIIo=0, slack=10**9, SY=0, S_notboth=0, S_top_notboth=0, n_top_notlarge=0, j2=0)
cnt = 0
while time.time() - t0 < secs:
    (X, Y, Z), kind, pairs = build(rng)
    try:
        o = analyse(X, Y, Z, n)
    except AssertionError as ex:
        print("FAILURE at", X, Y, Z, "on Z_%d:" % n, ex, flush=True); raise
    cnt += 1
    nl = (1 if o['lXY'] else 0) + (1 if o['lXZ'] else 0)
    key = ('pairs' if pairs else 'single', nl)
    b = st.setdefault(key, [0, 0, 0, 0, 0]); b[0] += 1; b[1] = max(b[1], o['S']); b[2] = max(b[2], o['S'] + o['Np']); b[3] = max(b[3], o['tot']); b[4] += o['heavy']
    mx['S'] = max(mx['S'], o['S']); mx['SN'] = max(mx['SN'], o['S'] + o['Np']); mx['tot'] = max(mx['tot'], o['tot']); mx['IIIo'] = max(mx['IIIo'], o['IIIo'])
    mx['D'] = max(mx['D'], o['D']); mx['E_IIIo'] = max(mx['E_IIIo'], o['E_IIIo']); mx['SY'] = max(mx['SY'], o['SY'], o['SZ']); mx['j2'] += (o['j0'] == 2)
    for l, v in ((o['lXY'], o['nXY']), (o['lXZ'], o['nXZ'])):
        if not l:
            mx['n_notlarge'] = max(mx['n_notlarge'], v)
            if o['s'] in ((6,6,4,4,4), (8,4,4,4,4)): mx['n_top_notlarge'] = max(mx['n_top_notlarge'], v)
    if nl < 2:
        mx['S_notboth'] = max(mx['S_notboth'], o['S'])
        if o['s'] in ((6,6,4,4,4), (8,4,4,4,4)): mx['S_top_notboth'] = max(mx['S_top_notboth'], o['S'])
    else:
        mx['sxo'] = max(mx['sxo'], o['sxo']); mx['o'] = max(mx['o'], o['oXY'], o['oXZ']); mx['slack'] = min(mx['slack'], o['bound'] - o['S'])
print("Lemma S1266 / Theorem R1266, referee's test on Z_%d, seed %d: %d multisets, every clause ASSERTED for each (%d with split level 2)" % (n, seed, cnt, mx['j2']))
print("   by kind (pairs or single elements; number of large unions): multisets, largest |S'|, largest |S'| + |N'(B)|, largest number outside F_0, heavy")
for k in sorted(st): print("     ", k, st[k])
print("   largest |S'| %d, |S'| + |N'(B)| %d, outside F_0 %d, |III deg| %d, |D| %d, |S_Y| or |S_Z| %d, signings of E in III deg %d" % (mx['S'], mx['SN'], mx['tot'], mx['IIIo'], mx['D'], mx['SY'], mx['E_IIIo']))
print("   largest |N'| of a union that is not large: %d (under (6,6,4,4,4) or (8,4,4,4,4): %d); largest |S'| when not both unions are large: %d (under the two lists: %d)" % (mx['n_notlarge'], mx['n_top_notlarge'], mx['S_notboth'], mx['S_top_notboth']))
print("   both large: most signings of S_X outside FF %d, of N'(union) outside Pure_i %d, least (bound of (c)) - |S'|: %s" % (mx['sxo'], mx['o'], mx['slack']))
print("   %.0f s" % (time.time() - t0))
