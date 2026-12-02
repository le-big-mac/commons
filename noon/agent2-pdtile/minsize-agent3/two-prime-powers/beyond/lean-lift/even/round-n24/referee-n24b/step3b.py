# Referee n24b, second look: Step 3's last case.  Heavy B with the list (14,4,2,2,2) or (16,2,2,2,2) at 5 and one
# full group (10,4,2^5) or (12,2^6) at 7, on Z_1925; laid for signings of T'' outside A(B) of the kind 7 (the
# structures of the argument, then perturbed), of the kind 11 (D with Q as one full group with single elements at 11,
# the single elements in the big class of 7), in random pairs, and at random.  Counts from the definition (cntb.py).
# ASSERTED for each multiset with one of the two lists at 7: |A| + |T'' \ A| <= 2056, |A| <= 2008 (1912),
# |T'' \ A| <= 48 for (10,4,2^5) and <= 78 for (12,2^6); for every multiset: N' <= 27616 (26984).
import random, sys, time
import cntb, buildb
seconds, seed = float(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed)
MET = {(14,4,2,2,2): 27616, (16,2,2,2,2): 26984}
L7 = [(10,4,2,2,2,2,2), (12,2,2,2,2,2,2)]
def sizes7(r7):
    return tuple(sorted([r7.count(c) for c in range(7) if r7.count(c)], reverse=True))
def lay_k7(lst, l7):
    # residues modulo 7 by class of 5 (D, c1, c2, c3, Q), the structures that the argument derives; class 0 is big
    if lst == (14,4,2,2,2):
        opts = {(10,4,2,2,2,2,2): [[[1,1,1,1,2,2,3,3,4,4,5,5,6,6], [0,0,0,0], [0,0], [0,0], [0,0]],
                                   [[0,0,1,1,2,2,3,3,4,4,5,5,6,6], [0,0,1,1], [0,0], [0,0], [0,0]]],
                (12,2,2,2,2,2,2): [[[0,0,1,1,2,2,3,3,4,4,5,5,6,6], [0,0,0,0], [0,0], [0,0], [0,0]]]}
    else:
        opts = {(10,4,2,2,2,2,2): [[[0,0,1,1,1,1,2,2,3,3,4,4,5,5,6,6], [0,0], [0,0], [0,0], [0,0]]],
                (12,2,2,2,2,2,2): [[[0,0,0,0,1,1,2,2,3,3,4,4,5,5,6,6], [0,0], [0,0], [0,0], [0,0]]]}
    o = rng.choice(opts[l7])
    r7 = []
    for part in o:
        r7 += part
    return r7
def lay_k11(lst, l7):
    # D with Q: one class T of six (sixteen elements) or eight (eighteen) at 11 and ten single elements, which are
    # the big class of 7 (ten of it); T with one single element laid as (1^7) or (3,1^6) at 7
    nD = lst[0]
    dq = list(range(nD)) + [22, 23]                  # D first, Q last in the order of 5
    rng.shuffle(dq)
    T, sing = dq[:len(dq) - 10], dq[len(dq) - 10:]
    r7 = [None] * 24; r11 = [None] * 24
    for k, j in enumerate(sing):
        r7[j] = 0; r11[j] = k + 1
    if len(T) == 6:
        for k, j in enumerate(T):
            r7[j] = k + 1; r11[j] = 0
    else:
        cls = [1, 1, 1, 2, 3, 4, 5, 6]
        for k, j in enumerate(T):
            r7[j] = cls[k]; r11[j] = 0
    rest = [j for j in range(24) if r7[j] is None]
    rng.shuffle(rest)
    # fill the classes of 7 up to the list l7 (class 0 has ten already)
    target = [l7[0]] + list(l7[1:])
    have = [r7.count(c) for c in range(7)]
    order = sorted(range(1, 7), key=lambda c: -have[c])
    want = {0: l7[0]}
    for c, s in zip(order, l7[1:]):
        want[c] = s
    for j in rest:
        c = next(c for c in range(7) if have[c] < want[c])
        r7[j] = c; have[c] += 1
        r11[j] = rng.choice([0, rng.randrange(11)])
    return r7, r11
def lay_pairs(lst, l7):
    slots = []
    for c, s in enumerate(l7):
        slots += [c] * (s // 2)
    rng.shuffle(slots)
    r7 = []
    for c in slots:
        r7 += [c, c]
    if rng.random() < 0.5:
        # pairs of D and Q into different classes: rotate D by one
        nD = lst[0]
        d = r7[:nD]; d = d[1:] + d[:1]
        q = r7[22:]; 
        r7 = d + r7[nD:]
    return r7
t0 = time.time(); n = 0
stat = {}
while time.time() - t0 < seconds:
    lst = rng.choice(list(MET)); l7 = rng.choice(L7)
    first = []
    for k, s in enumerate(lst):
        first += [k] * s
    r25 = buildb.second_digits(first, {0: buildb.SPLIT[lst[0]]}, rng)
    mode = rng.choice(['k7', 'k7p', 'k11', 'k11', 'pairs', 'rand'])
    r11 = None
    if mode in ('k7', 'k7p'):
        r7 = lay_k7(lst, l7)
        if mode == 'k7p':
            for _ in range(rng.choice([1, 2])):
                a, b = rng.sample(range(24), 2)
                r7[a], r7[b] = r7[b], r7[a]
    elif mode == 'k11':
        r7, r11 = lay_k11(lst, l7)
    elif mode == 'pairs':
        r7 = lay_pairs(lst, l7)
    else:
        r7 = buildb.classes(l7, 7, rng)
    if r11 is None:
        big = [j for j in range(24) if r7[j] == max(range(7), key=r7.count)]
        f = rng.random()
        if f < 0.35:
            r11 = buildb.classes(buildb.R11, 11, rng)
        elif f < 0.75:
            # a full group with single elements at 11, the single elements inside the big class of 7
            form = rng.choice([(14,) + (1,) * 10, (9, 6) + (1,) * 9, (12, 3) + (1,) * 9, (7, 6, 3) + (1,) * 8])
            ns = sum(1 for x in form if x == 1)
            sing = rng.sample(big, min(ns, len(big)))
            others = [j for j in range(24) if j not in sing]
            rng.shuffle(others)
            while len(sing) < ns:
                sing.append(others.pop())
            r11 = [None] * 24
            res = 0
            for j in sing:
                r11[j] = res; res += 1
            q = 0
            for s in form:
                if s > 1:
                    for j in others[q:q + s]:
                        r11[j] = res
                    q += s; res += 1
        else:
            r11 = [rng.randrange(rng.choice([1, 2, 3])) for _ in range(24)]
    B, N = buildb.combine([r25, r7, r11], [25, 7, 11])
    r = buildb.parts(B, N, 1)
    n += 1
    assert r['Nprime'] <= MET[lst], (lst, B, r)
    sz = sizes7(r7)
    key = (lst, sz if sz in L7 else 'other', mode)
    st = stat.setdefault(key, [0, 0, 0, 0, 0, 0])
    st[0] += 1
    if r['t2_not_a'] > 0:
        st[1] += 1
    st[2] = max(st[2], r['t2_not_a']); st[3] = max(st[3], r['a']); st[4] = max(st[4], r['a'] + r['t2_not_a']); st[5] = max(st[5], r['Nprime'])
    if sz in L7:
        assert r['a'] + r['t2_not_a'] <= 2056, (lst, sz, B, r)
        assert r['a'] <= (2008 if sz[0] == 10 else 1912), (lst, sz, B, r)
        assert r['t2_not_a'] <= (48 if sz[0] == 10 else 78), (lst, sz, B, r)
print('Step 3, last case, seed', seed, ':', n, 'multisets on Z_1925; no assertion failed')
print('   by (list at 5, list at 7, laying): multisets; with a T″-signing outside A; largest |T″ \\ A|; largest |A|; largest |A| + |T″ \\ A|; largest N′')
for key in sorted(stat, key=str):
    print('  ', buildb.fmt(key[0]), key[1] if key[1] == 'other' else buildb.fmt(key[1]), key[2], ':', *stat[key])
