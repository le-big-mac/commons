# Referee of R16b: built families of twenty elements with first split (16,2,2); every clause asserted by pc.pieces.
# usage: fam.py MODE SEED SECONDS      MODE: g5 (structures of 5 on Z_2835, Z_4725, Z_6615), ex (E_x(A) not empty, Z_15015)
import sys, time, random
import pc

mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rnd = random.Random(seed)
t0 = time.time()

def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n

def tree3(a):
    # residues modulo 3^a for C (16 = 8 pairs, positions 0..15), P (16,17), P' (18,19)
    menu = [(3, 3, 2)] * 5 + [(5, 2, 1), (6, 1, 1), (4, 3, 1), (4, 2, 2), (5, 3), (4, 4), (8,), (3, 3, 2)]
    sh = rnd.choice(menu)
    res = []
    top = 3 ** (a - 2)
    for k9, npairs in enumerate(sh):
        ts = list(range(3)) * 3
        rnd.shuffle(ts)
        style = rnd.random()
        for i in range(npairs):
            if style < 0.6:
                t = (i % 3) + 3 * rnd.randrange(max(1, top // 3)) if top >= 3 else rnd.randrange(top)
            elif style < 0.8:
                t = rnd.randrange(top)
            else:
                t = (i // 2) % top
            t %= top
            t2 = t if rnd.random() < 0.93 else rnd.randrange(top)
            res.append(3 * k9 + 9 * t)
            res.append(3 * k9 + 9 * t2)
    for base in (1, 2):
        s = rnd.randrange(3 ** (a - 1))
        s2 = s if rnd.random() < 0.9 else rnd.randrange(3 ** (a - 1))
        res.append(base + 3 * s)
        res.append(base + 3 * s2)
    if rnd.random() < 0.15:                      # an unpaired element: move one element of C to another class modulo 9
        i = rnd.randrange(16)
        res[i] = 3 * rnd.randrange(3) + 9 * rnd.randrange(top)
    return res

def classes5(kind):
    # class index 0..4 for the twenty positions (C: 0..15 in pairs (2i, 2i+1); P: 16, 17; P': 18, 19)
    if kind == 'a':
        sizes = [4, 4, 4, 4, 4]; fixed = {16: 4, 17: 4, 18: 4, 19: 4}
    elif kind == 'b1':
        sizes = [4, 4, 4, 4, 4]; fixed = {16: 3, 17: 3, 18: 4, 19: 4}
    elif kind == 'b2':
        sizes = [4, 4, 4, 4, 4]
        fixed = {18: 3, 19: 4}
        r = rnd.randrange(5)
        if rnd.random() < 0.5: fixed.update({16: r, 17: r})
        else: fixed.update({16: r, 17: (r + 1 + rnd.randrange(4)) % 5})
    elif kind == 'o6':                           # (6,4,4,4,2) with P' inside the class of six: A is (4,4,4,4,2)
        sizes = [6, 4, 4, 4, 2]
        fixed = {18: 0, 19: 0}
        r = rnd.choice([0, 1, 4])
        fixed.update({16: r, 17: r})
    else:                                        # other even structures, pairs anywhere
        sizes = rnd.choice([[6, 4, 4, 4, 2], [8, 4, 4, 2, 2], [6, 6, 4, 2, 2], [6, 6, 4, 4], [5, 5, 4, 4, 2], [8, 6, 2, 2, 2]])
        fixed = {}
        for pr in ((16, 17), (18, 19)):
            r = rnd.randrange(len(sizes))
            fixed.update({pr[0]: r, pr[1]: r})
    cap = sizes[:]
    for p, c in fixed.items(): cap[c] -= 1
    if min(cap) < 0: return classes5(kind)
    out = dict(fixed)
    keep_pairs = rnd.random() < 0.75
    pairs = list(range(8)); rnd.shuffle(pairs)
    for i in pairs:
        ok = [c for c in range(len(cap)) if cap[c] >= 2]
        if keep_pairs and ok:
            c = rnd.choice(ok); out[2 * i] = c; out[2 * i + 1] = c; cap[c] -= 2
        else:
            for pos in (2 * i, 2 * i + 1):
                ok1 = [c for c in range(len(cap)) if cap[c] >= 1]
                c = rnd.choice(ok1); out[pos] = c; cap[c] -= 1
    perm = list(range(5)); rnd.shuffle(perm)
    return [perm[out[p]] for p in range(20)]

def res7(q):
    # residues modulo q (7 or 49) for the twenty positions
    style = rnd.random()
    out = [0] * 20
    if style < 0.6:                              # (4,4,4,2,2,2,2) by pairs
        cl = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6]; rnd.shuffle(cl)
        for i in range(10): out[2 * i] = out[2 * i + 1] = cl[i]
    elif style < 0.8:
        for i in range(10):
            out[2 * i] = rnd.randrange(7); out[2 * i + 1] = out[2 * i] if rnd.random() < 0.8 else rnd.randrange(7)
    else:
        cl = rnd.choice([[0, 0, 0, 1, 1, 2, 3, 4, 5, 6], [0, 0, 0, 0, 1, 2, 3, 4, 5, 6], [0, 0, 1, 1, 2, 2, 3, 3, 4, 5]])
        cl = cl[:]; rnd.shuffle(cl)
        for i in range(10): out[2 * i] = out[2 * i + 1] = cl[i]
    if q == 49:
        if rnd.random() < 0.5: out = [7 * x + 3 for x in out]            # the group at level 2
        else: out = [x + 7 * rnd.randrange(7) for x in out]
    return out

def gen_g5():
    conf = rnd.choice([(4, 1, 7)] * 4 + [(3, 2, 7), (3, 1, 49), (3, 1, 7)])
    a, i5, q7 = conf
    kind = rnd.choice(['a'] * 4 + ['b1'] * 2 + ['b2'] * 2 + ['o6'] * 2 + ['other']) if mode == 'g5' else rnd.choice(['b1'] * 4 + ['b2'] * 3 + ['a'] * 2 + ['o6', 'other'])
    r3 = tree3(a)
    c5 = classes5(kind)
    if i5 == 2: r5 = [2 + 5 * c for c in c5]
    else: r5 = c5
    r7 = res7(q7)
    mods = [3 ** a, 5 ** i5, q7]
    # the two pairs: with probability 0.8 the elements of P' follow P modulo 7 (S needs equal slices)
    if rnd.random() < 0.5:
        r7[18], r7[19] = r7[16], r7[17]
    B = [crt([r3[p], r5[p], r7[p]], mods) for p in range(20)]
    return B, mods[0] * mods[1] * mods[2], kind

A18 = [924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]   # copy B's, Z_1001

def gen_ex():
    # A = C u P with the kinds 11 and 13 on it (copy B's eighteen elements on Z_1001, sometimes disturbed),
    # one full group (4,4,4,4,2) modulo 5; P' congruent to P modulo m1 and to P swapped modulo m2
    base = A18[:]
    u = rnd.choice([x for x in range(1, 1001) if x % 7 and x % 11 and x % 13]); sft = rnd.randrange(1001)
    base = [(u * x + sft) % 1001 for x in base]
    if rnd.random() < 0.25:
        i = rnd.randrange(18); base[i] = rnd.randrange(1001)
    pos = list(range(18)); rnd.shuffle(pos)
    if mode == 'ex2':
        z = rnd.random()
        if z < 0.5: pr = [0, 1]
        elif z < 0.8: pr = [rnd.randrange(12, 18), rnd.randrange(0, 12)]
        else: pr = rnd.sample(range(18), 2)
        pos = [p for p in range(18) if p not in pr]; rnd.shuffle(pos); pos = pos + pr
    base = [base[p] for p in pos]                 # positions 0..15: C; 16, 17: P
    kind = rnd.choice(['Pclass2', 'any', 'any', 'B44444'])
    cl = [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2
    if kind == 'Pclass2':
        c16 = cl[:16]; rnd.shuffle(c16); c5 = c16 + [4, 4]
    else:
        rnd.shuffle(cl); c5 = cl
    primes = [5, 7, 11, 13]
    m1 = [p for p in primes if rnd.random() < 0.6]
    if rnd.random() < 0.3: m1 = primes[:]
    P = []
    for p in (16, 17):
        P.append({5: c5[p], 7: base[p] % 7, 11: base[p] % 11, 13: base[p] % 13})
    q = {p: (P[0][p] if p in m1 else P[1][p]) for p in primes}
    q1 = {p: (P[1][p] if p in m1 else P[0][p]) for p in primes}
    if kind == 'B44444':                          # make B one full group (4,4,4,4,4): P' into the class of two of A
        two = [c for c in range(5) if c5.count(c) == 2][0]
        q[5] = two; q1[5] = two
    elif rnd.random() < 0.3:
        q[5] = rnd.randrange(5); q1[5] = rnd.randrange(5)
    B = []
    for p in range(18):
        B.append(crt([0 if p < 16 else 1, c5[p], base[p] % 7, base[p] % 11, base[p] % 13], [3, 5, 7, 11, 13]))
    for z in (q, q1):
        B.append(crt([2, z[5], z[7], z[11], z[13]], [3, 5, 7, 11, 13]))
    return B, 15015, kind

best = {}
nmult = 0; nfail = 0; cnt = {}
def upd(key, name, val):
    k = (key, name)
    if val > best.get(k, -1): best[k] = val

while time.time() - t0 < secs:
    B, n, kind = gen_g5() if mode in ('g5', 'g5b') else gen_ex()
    try:
        info, fails = pc.pieces(B, n)
    except AssertionError as e:
        print('SKIP (not of the row)', e, flush=True); continue
    nmult += 1
    key = (kind, info['case'], info['splitC'])
    cnt[key] = cnt.get(key, 0) + 1
    for name in ('BAD', 'S', 'S1', 'W', 'XW', 'Y', 'NP', 'E', 'A_EX', 'A1_EX', 'A_dbl', 'A1_dbl', 'A_NP', 'A1_NP', 'A_E', 'A1_E'):
        upd(key, name, info.get(name, 0))
    for name in ('S1C', 'A_F4', 'A1_F4'):
        if name in info: upd(key, name, info[name])
    upd('all', 'S+4Y', info['S'] + 4 * info['Y'])
    upd('all', 'XW-bound', info['XW'] - info['XWbound'])
    for nm in ('A', 'A1'):
        if info.get(nm + '_g44442'):
            cnt['S20(0) applies to ' + nm] = cnt.get('S20(0) applies to ' + nm, 0) + 1
            upd('S20(0) ' + nm, 'S', info['S']); upd('S20(0) ' + nm, 'EX', info[nm + '_EX']); upd('S20(0) ' + nm, 'dbl', info[nm + '_dbl'])
            if info[nm + '_EX']:
                cnt['S20(0) applies to ' + nm + ' with EX > 0'] = cnt.get('S20(0) applies to ' + nm + ' with EX > 0', 0) + 1
                upd('S20(0) ' + nm + ' EX>0', 'S', info['S'])
                upd('S20(0) ' + nm + ' EX>0', 'S - Simg', info['S'] - info[nm + '_Simg'])
        if info.get(nm + '_dbl'):
            cnt['eta with two preimages on ' + nm] = cnt.get('eta with two preimages on ' + nm, 0) + 1
            print('DBL', nm, kind, n, B, {k: info[k] for k in info if k.startswith(nm)}, 'S', info['S'], flush=True)
        if info.get(nm + '_HUfail_patterns'):
            cnt['(HU) false on ' + nm] = cnt.get('(HU) false on ' + nm, 0) + 1
    if 'two_of_three' in info and info['two_of_three'] and any(info['live5_KD']):
        cnt["H20(a') wide form applies beyond the text's"] = cnt.get("H20(a') wide form applies beyond the text's", 0) + 1
    if info['g44444'] is None:
        upd('not44444', 'NP', info['NP']); upd('not44444', 'S+4Y+NP', info['S'] + 4 * info['Y'] + info['NP'])
        upd('not44444', 'BAD', info['BAD'])
    if fails:
        nfail += 1
        print('FAIL', fails, kind, n, B, info, flush=True)
    if info['BAD'] > 34434:
        print('RECORD', info['BAD'], n, B, flush=True)
print('mode', mode, 'seed', seed, 'seconds', round(time.time() - t0), 'multisets', nmult, 'with a failed clause', nfail)
for k in sorted(cnt, key=str): print('COUNT', k, cnt[k])
for k in sorted(best, key=str): print('MAX', k, best[k])
