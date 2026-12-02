"""Referee r20bb: multisets of my own building for every row of the table of Statement 9 (and 9+), and a random search in
case (alpha) around them; counted exactly with rfcnt / rfframe (mine).  C: the class of Z20's Fact 8 (a) with its residues
modulo 81 (times 3) and 25, laid modulo 7^K by FORM (my own laying), modulo 11 and 13 in several ways; the two pairs in the
fifth class modulo 5, placed modulo 7^l by row.  Nothing is asserted to stop: every clause that fails prints a line VIOLATION.
usage: t_rows.py NAME SEED SECONDS ROWS      NAME: n7, n7x11, n49, n49x11, n7x13, n7x11x13 ; ROWS: comma list or 'all'"""
import sys, time, random
import numpy as np
from collections import Counter
from math import comb
import rfcnt, rfframe as F

name = sys.argv[1]; seed = int(sys.argv[2]); limit = float(sys.argv[3]); want = sys.argv[4]
MODS = {'n7': [243, 25, 7], 'n7x11': [243, 25, 7, 11], 'n49': [243, 25, 49], 'n49x11': [243, 25, 49, 11], 'n7x13': [243, 25, 7, 13], 'n7x11x13': [243, 25, 7, 11, 13]}[name]
n = 1
for q in MODS: n *= q
K = 2 if 49 in MODS else 1; has11 = 11 in MODS; has13 = 13 in MODS
rng = random.Random(seed); t0 = time.time()
CZ = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
parts = {}
for i, x in enumerate(CZ): parts.setdefault(x % 3, []).append(i)
K8, K6, K6b = sorted(parts.values(), key=lambda p: -len(p)); assert (len(K8), len(K6), len(K6b)) == (8, 6, 6)
miss = [w for w in range(5) if all(x % 5 != w for x in CZ)]; assert len(miss) == 1; miss = miss[0]
NQ = {'first': [2, 2, 2, 2, 0, 0, 0], '4433222': [2, 2, 2, 1, 1, 0, 0], '4333322': [2, 2, 1, 1, 1, 1, 0], '3333332': [2, 1, 1, 1, 1, 1, 1]}

def cs(r, w):                      # number of signings of r elements with sum w
    return comb(r, (r + w) // 2) if (r + w) % 2 == 0 and abs(w) <= r else 0

def lay(shape, lst, level):
    """residues modulo 7^K of the elements of C; the sizes of the classes modulo 7^level; the class of C modulo 7^(level-1) (shape A)"""
    r = [None] * 20
    if shape == 'A':
        nq = list(NQ[lst]); rng.shuffle(nq)
        g = rng.randrange(7)
        cls = list(range(7)) if level == 1 else [g + 7 * t for t in range(7)]
        for part, cnt in ((K8, nq), (K6, [2 - x for x in nq]), (K6b, [2 - x for x in nq])):
            slots = [cls[t] for t in range(7) for _ in range(cnt[t])]; rng.shuffle(slots)
            for i, w in zip(part, slots): r[i] = w
        if level == 1 and K == 2:
            how = rng.choice(['zero', 'class', 'free'])
            if how == 'class': up = [rng.randrange(7) for _ in range(7)]; r = [w + 7 * up[w] for w in r]
            elif how == 'free':
                lift = {}                                    # equal elements of CZ stay equal
                for i in range(20): lift.setdefault(CZ[i], rng.randrange(7)); r[i] = r[i] + 7 * lift[CZ[i]]
        sz = {cls[t]: 4 - nq[t] for t in range(7)}
    else:
        assert K == 2 and level == 2
        g1, g2 = rng.sample(range(7), 2); n1 = rng.randrange(1, 8); n2 = 8 - n1
        c1 = [g1 + 7 * t for t in range(7)]; c2 = [g2 + 7 * t for t in range(7)]; rng.shuffle(c1); rng.shuffle(c2)
        single = c1[:n1] + c2[:n2]; double = c1[n1:] + c2[n2:]; assert len(single) == 8 and len(double) == 6
        rng.shuffle(single); d1 = list(double); d2 = list(double); rng.shuffle(d1); rng.shuffle(d2)
        for i, w in zip(K8, single): r[i] = w
        for i, w in zip(K6, d1): r[i] = w
        for i, w in zip(K6b, d2): r[i] = w
        sz = {w: 1 for w in single}; sz.update({w: 2 for w in double})
    return r, sz

def live_levels(U, p, kmax):
    out = []
    for k in range(1, kmax + 1):
        groups = {}
        for u in U: groups.setdefault(u % p ** (k - 1), set()).add(u % p ** k)
        if any(len(s) == p for s in groups.values()): out.append(k)
    return out

def build(row):
    """returns C, P, P', a description, the level l of FORM"""
    level = 1 if K == 1 else rng.choice([1, 2])
    if row in ('r6b',): level = 2
    if row in ('r6c',): level = 2
    shape = 'B' if row == 'r6b' else 'A'
    lst = rng.choice(['4433222', '4333322', '3333332']) if row == 'r6a' else 'first'
    r7, sz = lay(shape, lst, level)
    by = {}
    for w, s in sz.items(): by.setdefault(s, []).append(w)
    keys = list(sz); q = 7 ** level
    if row == 'r1': a, b = rng.sample(by[2], 2); res = [a, a, b, b]
    elif row == 'r2': a = rng.choice(by[4]); b = rng.choice(by[2]); res = [a, a, b, b] if rng.random() < .5 else [b, b, a, a]
    elif row == 'r3': a, b = rng.sample(by[4], 2); res = [a, a, b, b]
    elif row == 'r4': a = rng.choice(by[2]); res = [a, a, a, a]
    elif row == 'r5': a = rng.choice(by[4]); res = [a, a, a, a]
    elif row in ('r6a', 'r6b'):
        a = rng.choice(keys); b = rng.choice(keys); res = [a, a, b, b]
        if row == 'r6b' and rng.random() < .3:                 # a pair on a class modulo 49 that C does not meet
            free = [w for w in range(49) if w not in sz]; b = rng.choice(free); res = [a, a, b, b]
    elif row == 'r6c':
        g = keys[0] % 7; o = (g + 1 + rng.randrange(6)) % 7 + 7 * rng.randrange(7)
        k = rng.randrange(4)
        if k == 0: a = rng.choice(by[2]); res = [a, a, o, o]
        elif k == 1: a = rng.choice(by[4]); res = [o, o, a, a]
        elif k == 2: res = [o, o, o, o]
        else: o2 = (g + 1 + rng.randrange(6)) % 7 + 7 * rng.randrange(7); res = [o, o, o2, o2]
    elif row == 'split':                                        # a pair with its two elements in two classes modulo 7^l
        a, b = rng.sample(keys, 2); c = rng.choice(keys); res = [a, b, c, c] if rng.random() < .5 else [c, c, a, b]
    elif row == 'splitsame': a, b = rng.sample(keys, 2); res = [a, b, a, b]
    else: raise SystemExit('row?')
    note = ''
    if level < K:                                               # the digits of the pairs above the level
        how = rng.choice(['zero', 'eq', 'free'])
        if how == 'eq': u = rng.randrange(7); u2 = rng.randrange(7); res = [res[0] + 7 * u, res[1] + 7 * u, res[2] + 7 * u2, res[3] + 7 * u2]
        elif how == 'free': res = [w + 7 * rng.randrange(7) for w in res]
        note += ' pairs above the level: ' + how
    # modulo 243: C is 3 * (x % 81); the pairs in the classes 1 and 2 modulo 3
    h3 = rng.choices(['eq', 'diff'], [6, 1])[0]
    a3 = 1 + 3 * rng.randrange(81); b3 = 2 + 3 * rng.randrange(81)
    p3 = [a3, a3, b3, b3]
    if h3 == 'diff':
        k = rng.randrange(4); lev = rng.choice([1, 2, 3, 4]); p3[k] = (p3[k] + 3 ** lev * rng.choice([1, 2])) % 243
    note += ' pairs modulo 243: %s' % h3
    # modulo 25: the fifth class, any second digits
    h5 = rng.choice(['rec', 'same', 'free'])
    if h5 == 'rec': p5 = [miss, miss, miss + 5, miss + 5]
    elif h5 == 'same': u = 5 * rng.randrange(5); p5 = [miss + u] * 4
    else: p5 = [miss + 5 * rng.randrange(5) for _ in range(4)]
    note += ' modulo 25: %s' % h5
    cols = [[3 * (x % 81) for x in CZ] + p3, [x % 25 for x in CZ] + p5, r7 + res]
    if has11:
        h11 = rng.choices(['rec', 'rnd', 'one', 'recsplit'], [5, 1, 1, 1])[0]
        if h11 in ('rec', 'recsplit'):
            order = sorted(range(20), key=lambda i: (CZ[i], rng.random())) if rng.random() < .7 else rng.sample(range(20), 20)
            perm = rng.sample(range(11), 11); r11 = [None] * 20
            for k, i in enumerate(order): r11[i] = perm[1 + k // 2]
            c11 = r11 + ([perm[0]] * 4 if h11 == 'rec' else [perm[0], perm[0], perm[1], perm[1]])
        elif h11 == 'rnd': c11 = [rng.randrange(11) for _ in range(24)]
        else: c11 = [0] * 24
        cols.append(c11); note += ' modulo 11: %s' % h11
    if has13:
        h13 = rng.choice(['one', 'rnd', 'two'])
        if h13 == 'one': c13 = [0] * 24
        elif h13 == 'rnd': c13 = [rng.randrange(13) for _ in range(24)]
        else: c13 = [rng.randrange(2) for _ in range(24)]
        cols.append(c13); note += ' modulo 13: %s' % h13
    B = [F.crt([col[i] for col in cols], MODS) for i in range(24)]
    return B[:20], B[20:22], B[22:], 'FORM level %d shape %s list %s; pairs modulo 7^l %s;%s' % (level, shape, lst, res, note), level, shape, lst

ROWB = {'r1': (7204, 2056, 501452, 7204, 2056, 501452), 'r2': (7204, 1928, 501324, 7204, 1928, 501324), 'r3': (7204, 1808, 501204, 7204, 1808, 501204),
        'r4': (7714, 1928, 501834, 7458, 1928, 501578), 'r5': (7714, 1800, 501706, 7426, 1800, 501418),
        'r6a': (7714, 2016, 501922, 7714, 400, 500306), 'r6b': (7714, 2016, 501922, 7714, 400, 500306), 'r6c': (7714, 2016, 501922, 7714, 1360, 501266)}

def classify(C, P, Pp, level):
    """the row of Statement 9 from the structure itself (not from the builder's word); None if a pair is not inside one class modulo 7^l"""
    q = 7 ** level
    if P[0] % q != P[1] % q or Pp[0] % q != Pp[1] % q: return None
    B = C + P + Pp
    one_group = len(set(b % (q // 7) for b in B)) == 1
    sC = sorted(Counter(c % q for c in C).values(), reverse=True); sB = sorted(Counter(b % q for b in B).values(), reverse=True)
    four = {(4, 4, 4, 4, 4, 2, 2), (6, 4, 4, 4, 2, 2, 2), (6, 6, 4, 2, 2, 2, 2), (8, 4, 4, 2, 2, 2, 2)}
    if one_group and tuple(sB) in four:
        same = P[0] % q == Pp[0] % q
        if tuple(sB) == (4, 4, 4, 4, 4, 2, 2): return 'r1'
        if tuple(sB) == (6, 6, 4, 2, 2, 2, 2): return 'r3'
        if tuple(sB) == (8, 4, 4, 2, 2, 2, 2): return 'r5'
        return 'r4' if same else 'r2'
    if len(set(c % (q // 7) for c in C)) == 1 and sC == [4, 4, 4, 2, 2, 2, 2]: return 'r6c'
    return 'r6a'                                               # an odd list or the shape (B): the same numbers

rows_all = ['r1', 'r2', 'r3', 'r4', 'r5', 'r6a'] + (['r6b', 'r6c'] if K == 2 else []) + ['split', 'splitsame']
rows = rows_all if want == 'all' else want.split(',')
done = 0; viol = 0; best = {}; k = 0
while time.time() - t0 < limit:
    row = rows[k % len(rows)]; k += 1
    C, P, Pp, desc, level, shape, lst = build(row)
    r = F.analyse(C, P, Pp, n)
    B = C + P + Pp; q = 7 ** level; msgs = []
    # the clauses, whatever the row
    if not r['cover_equal']: msgs.append('cover')
    if r['T'] != 335920: msgs.append('T')
    if r['low_outside_N']: msgs.append('Lemma T')
    if r['out'] > 501954: msgs.append('Theorem R24 (alpha): %d > 501954' % r['out'])
    if r['XW'] > 31850: msgs.append('X_W > 31850')
    if r['S'] > 7714 or r['eta_values'] != r['S']: msgs.append('Statement 6 (alpha): S %d, eta values %d' % (r['S'], r['eta_values']))
    if r['Np'] > 28872 + r['AB'] or r['AB'] > 2056: msgs.append('N24 (d) / A24')
    # Statement 7: no live level of 7 for A, or P, P' not congruent as multisets modulo 7^(l_A)
    A = C + P; lv = live_levels(A, 7, K); lvB = live_levels(B, 7, K); lvC = live_levels(C, 7, K)
    hyp7 = (not lv) or sorted(p % 7 ** lv[0] for p in P) != sorted(p % 7 ** lv[0] for p in Pp)
    if hyp7 and r['S'] > 7204: msgs.append('Statement 7: S %d > 7204' % r['S'])
    crow = classify(C, P, Pp, level)
    extra = ''
    if r['XW'] > 31848:
        # Statement 8
        if r['XW'] != 31850: msgs.append('X_W odd')
        if crow is None: msgs.append('Statement 8: X_W > 31848 with a pair over two classes modulo 7^l')
        j1 = r['j0'] + 1
        for pr in (P, Pp):
            if (pr[0] - pr[1]) % (3 ** j1 * q): msgs.append('Statement 8: a pair not congruent modulo 3^j1 7^l')
        if not lvB or lvB[0] != level: msgs.append('Statement 8: first live level of B %s, l %d' % (lvB, level))
        if lvC != [level] or lv != [level]: msgs.append('Statement 8: live levels of C %s of A %s' % (lvC, lv))
        if crow is not None:
            S9, A9, T9, S9p, A9p, T9p = ROWB[crow]
            if r['S'] > S9 or r['AB'] > A9 or r['Np'] > 28872 + A9 or r['out'] > T9: msgs.append('Statement 9, row %s' % crow)
            if r['S'] > S9p or r['AB'] > A9p or r['out'] > T9p: msgs.append('Statement 9+, row %s' % crow)
            extra = ' | row %s: bounds 9: %d, 9+: %d; S bound 9+ %d; below 9+ by %d' % (crow, T9, T9p, S9p, T9p - r['out'])
            key = crow; best[key] = max(best.get(key, (0, 0, 0, 0)), (r['out'], r['S'], r['Np'], r['AB']))
            if crow in ('r1', 'r2', 'r3') and r['S'] > 7202: extra += ' | S above 7202'
    else:
        best['X_W<=31848'] = max(best.get('X_W<=31848', (0, 0, 0, 0)), (r['out'], r['S'], r['Np'], r['AB']))
    # Statement 9+ (a), whatever X_W: A one full group at a level l of 7 and P u P' inside one class
    for lA in range(1, K + 1):
        qa = 7 ** lA
        if len(set(a % (qa // 7) for a in A)) == 1 and len(set(a % qa for a in A)) == 7 and len(set(p % qa for p in P + Pp)) == 1:
            dr = P[0] % qa; kq = Counter(c % qa for c in C)
            Q7 = 0
            for w in range(-8, 9):
                if w == 0: continue
                for tau in (2, -2):
                    t = cs(kq.get(dr, 0), w + tau)
                    for cl in range(qa):
                        if cl != dr and (cl in kq): t *= cs(kq[cl], w)
                    if len([cl for cl in kq if cl != dr]) < 6: t = 0      # an empty class other than d_r cannot have the sum w
                    Q7 += t
            idx7 = rfcnt.bad_at(A, qa); idx5 = rfcnt.bad_at(A, 5)
            NA = 1 << 22; b7 = np.zeros(NA, dtype=bool); b7[idx7] = True; b5 = np.zeros(NA, dtype=bool); b5[idx5] = True
            sA = 2 * (F.popc(np.arange(NA, dtype=np.int32) & 0xFFFFF) + F.popc(np.arange(NA, dtype=np.int32) >> 20)) - 22
            AA = np.zeros(NA, dtype=bool)
            for d in rfcnt.divisors(n):
                if d > 1 and d % 3 and d % 5: AA[rfcnt.bad_at(A, d)] = True
            AA &= sA != 0; A7 = b7 & (sA != 0)
            rest = int((AA & ~A7).sum())
            # the signings of S with eta bad at 7^l and not in Pure: recompute S's eta from the pieces
            cnt7 = int((b7 & ~b5)[r['eta']].sum())
            extra += ' | 9+(a): level %d, Q_7 %d, signings of S with eta bad at 7^l and not in Pure %d, |A(A)| %d, |A^7| %d, |A(A) minus A^7| %d, bound for S %d' % (lA, Q7, cnt7, int(AA.sum()), int(A7.sum()), rest, 7200 + Q7 + rest)
            if cnt7 > Q7: msgs.append('Statement 9+ (a): %d > Q_7 %d' % (cnt7, Q7))
            if r['S'] > 7200 + Q7 + rest: msgs.append('Statement 9+ (a): S %d > %d' % (r['S'], 7200 + Q7 + rest))
    done += 1; viol += bool(msgs)
    print('%s | %s | %s | live levels of 7: B %s A %s C %s%s%s' % (row, desc, F.line(r), lvB, lv, lvC, extra, ' | VIOLATION: ' + '; '.join(msgs) if msgs else ''), flush=True)
for key in sorted(best): print('SUMMARY %s: largest (outside sum 0, S, N\', A(B)) = %s' % (key, best[key]))
print('DONE %s seed %d: %d multisets, %d with a violation; %.0f s' % (name, seed, done, viol, time.time() - t0))
