# Referee: the columns of the table, the single terms of (R4)/(R4'), the finer form of (R3) and
# Remark OS' against exact counts (mycount.py) on named and built multisets.
import sys, time, re, random
from math import comb
from fractions import Fraction as Fr
import numpy as np
import mycount as mc
import mytable as mt

G = mt.base(); TT = mt.T(G); ROWS = mt.table(G)
FAILS = []
STAT = {}

def Mc(r): return comb(r, r // 2)
def f4(T, o, T2, o2): return Fr(T * T2) - Fr((T - o) * (T2 - o2), 2)

def class_counts(B, n, cls):
    """(T, o, 3-split) of the class as a multiset on Z_n: all bad signings, those with a sum other than +-3"""
    A = [B[i] for i in cls]
    bad, sums = mc.count_all(A, n)
    T = 2 * int(bad.sum()); o = 2 * int((bad & (np.abs(sums) != 3)).sum())
    j, cl = mc.split3(A, n)
    return T, o, tuple(len(c) for c in cl)

def check(name, B, n, r):
    s = r['split']
    key = tuple(s)
    st = STAT.setdefault(key, dict(n=0, II=0, III=0, out=0, S=0))
    st['n'] += 1
    if r['Tless_fail'] or r['R0_fail']:
        FAILS.append((name, 'T< or R0', r['Tless_fail'], r['R0_fail']))
    row = ROWS[key]
    II = row['II2'] if row['II2'] is not None else row['II']
    III = row['III2'] if row['III2'] is not None else row['III']
    st['III'] = max(st['III'], r['IIIout']); st['out'] = max(st['out'], r['out'])
    if r['Nprime'] > row['N']: FAILS.append((name, 'N', r['Nprime']))
    if r['IIIout'] > III: FAILS.append((name, 'III', r['IIIout'], III))
    if len(s) <= 2:
        if r['II_notN']: FAILS.append((name, 'II not in N for two classes', r['II_notN']))
        if len(s) == 1 or s[1] == 1:
            if r['II'] or r['III']: FAILS.append((name, 'II, III not empty', r['II'], r['III']))
        if len(s) == 2 and s[0] % 2 == 1 and s[1] >= 3:
            T, o, sp = class_counts(B, n, r['classes'][0]); T2, o2, sp2 = class_counts(B, n, r['classes'][1])
            for (rr, TT_, oo) in ((s[0], T, o), (s[1], T2, o2)):
                if TT_ > G['b'][rr] or oo > G['os'][rr]: FAILS.append((name, 'b or os of a class', rr, TT_, oo))
            if r['IIIout'] > f4(T, o, T2, o2): FAILS.append((name, '(R3) finer', r['IIIout'], T, o, T2, o2))
            if s == (17, 7):
                okc = (T <= 17394 and o <= 4584) if sp == (15, 1, 1) else (T <= 15344)
                if not okc or r['IIIout'] > 429632: FAILS.append((name, 'OS\' (17,7)', sp, T, o, r['IIIout']))
            if s == (15, 9):
                okc = (T <= 4654 and o <= 1236) if sp == (13, 1, 1) else (T <= 4384)
                if not okc or r['IIIout'] > 420864: FAILS.append((name, 'OS\' (15,9)', sp, T, o, r['IIIout']))
            st.setdefault('cls', []).append((sp, T, o, sp2, T2, o2, r['IIIout'], int(f4(T, o, T2, o2))))
    else:
        if all(q % 2 == 0 for q in s):
            if r['E'] != row['E'] or r['E_notII'] or r['at3_ne_eq'] or r['IIeqF0']:
                FAILS.append((name, 'E', r['E'], row['E'], r['E_notII'], r['at3_ne_eq'], r['IIeqF0']))
            if r['Sprime'] > II: FAILS.append((name, 'S\'', r['Sprime'], II))
            st['S'] = max(st['S'], r['Sprime'])
            p = list(s)
            def t(i):
                X = p[i]; Y, Z_ = [p[j] for j in range(3) if j != i]
                return Fr(TT.NP(X + Y) * TT.NP(X + Z_), 2)
            def u(i):
                X = p[i]; Y, Z_ = [p[j] for j in range(3) if j != i]
                return min(t(i), TT.NP(X + Y) * Mc(Z_), TT.NP(X + Z_) * Mc(Y))
            SX, SY, SZ, D = r['S_parts']
            for i, S_ in enumerate((SX, SY, SZ)):
                if S_ > u(i): FAILS.append((name, 'S_A > u_A', i, S_, u(i)))
                if S_ + D > t(i): FAILS.append((name, 'S_C + D > t_C', i, S_ + D, t(i)))
            if D > min(t(0), t(1), t(2)): FAILS.append((name, 'D > min t', D))
        else:
            st['II'] = max(st['II'], r['II'])
            if r['II'] > II: FAILS.append((name, 'II', r['II'], II))
            if s[2] == 1 and r['III']: FAILS.append((name, 'III not empty', r['III']))
            if r['E']: FAILS.append((name, 'E not empty with mixed parity', r['E']))
    if r['out'] > row['row']: FAILS.append((name, 'row', r['out'], row['row']))

def run(name, B, n, quiet=False):
    t0 = time.time()
    j0, cl = mc.split3(B, n)
    sp = tuple(len(c) for c in cl)
    r6 = len(B) == 24 and len(sp) == 3 and sp[2] >= 2 and any(q % 2 for q in sp)
    r = mc.pieces(B, n, want_sets=r6)
    if not quiet: mc.show(name, B, n, r, time.time() - t0)
    if len(B) == 24: check(name, B, n, r)
    if r6:
        import r6terms
        fails, info = r6terms.check_r6(B, r, TT)
        R6INFO.setdefault(sp, []).append(info)
        for fl in fails: FAILS.append((name, '(R6) single terms') + fl)
        del r['sets']
    return r

R6INFO = {}

# ---------- builders ----------
def structured(r, m, rnd, a=0):
    kinds = ['equal', 'two', 'pal']
    if m % 3 == 0 and r >= 3: kinds += ['single3', 'single3', 'groups3']
    if m % 5 == 0 and r >= 5: kinds += ['single5', 'single5']
    if m % 7 == 0 and r >= 7: kinds += ['single7']
    k = rnd.choice(kinds)
    if k == 'equal': return [a] * r
    if k == 'two':
        b = (a + rnd.choice([m // p for p in (3, 5, 7) if m % p == 0] + [1])) % m
        j = rnd.randrange(1, r) if r > 1 else 0
        return [a] * (r - j) + [b] * j
    if k == 'pal':
        pal = [(a + rnd.choice([m // p * rnd.randrange(p) for p in (3, 5, 7) if m % p == 0] + [rnd.randrange(m)])) % m for _ in range(3)]
        return [rnd.choice(pal) for _ in range(r)]
    if k == 'single3': return [a] * (r - 2) + [(a + m // 3) % m, (a + 2 * m // 3) % m]
    if k == 'groups3':
        r1 = rnd.randrange(1, r - 1); r2 = rnd.randrange(1, r - r1)
        return [a] * (r - r1 - r2) + [(a + m // 3) % m] * r1 + [(a + 2 * m // 3) % m] * r2
    if k == 'single5': return [a] * (r - 4) + [(a + j * (m // 5)) % m for j in range(1, 5)]
    if k == 'single7': return [a] * (r - 6) + [(a + j * (m // 7)) % m for j in range(1, 7)]

def fam_III(split, m, rnd):
    B = []
    for t, r in enumerate(split):
        A = structured(r, m, rnd, a=0 if rnd.random() < 0.8 else rnd.randrange(m))
        B += [(9 * x + t) % (9 * m) for x in A]
    return B, 9 * m

def fam_II(split, m, rnd):
    # m prime to 3; elements CRT(t mod 3, x mod m) on Z_3m; the classes built alike so that slices can agree
    B = []
    for t, r in enumerate(split):
        A = structured(r, m, rnd, a=0)
        for x in A:
            y = x % m
            while y % 3 != t: y += m
            B.append(y)
    return B, 3 * m

def fam_pairs(split, rnd, n=8505):
    # pairs on Z_8505 = Z_(3^5*5*7): class t modulo 3, the higher digits of 3 from a small palette for each class,
    # the residues modulo 5 and 7 from small palettes common to the classes
    B = []
    pal5 = [rnd.randrange(5) for _ in range(rnd.choice((2, 3, 5)))]
    pal7 = [rnd.randrange(7) for _ in range(rnd.choice((2, 3, 4, 7)))]
    for t, r in enumerate(split):
        pal3 = [rnd.randrange(81) for _ in range(rnd.choice((1, 2, 3)))]
        for _ in range(r // 2):
            a3 = t + 3 * rnd.choice(pal3); a5 = rnd.choice(pal5); a7 = rnd.choice(pal7)
            x = next(a3 + 243 * k for k in range(35) if (a3 + 243 * k) % 5 == a5 and (a3 + 243 * k) % 7 == a7)
            B += [x, x]
    return B, n

which = sys.argv[1]
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
budget = float(sys.argv[3]) if len(sys.argv) > 3 else 420.0
T0 = time.time()
if which == 'named':
    txt = open('../t24/result.as-returned.md', encoding='utf-8').read()
    pat = re.compile(r'Z_8505, first split \(([0-9,]+)\): (\d+) bad signings \(the file: \d+, EQUAL\) = 2704156 \+ E (\d+) \+ the rest of II outside F_0 (\d+) \(column \d+\) \+ III outside F_0 (\d+) \(column \d+; outside N\' too: (\d+)\) \+ N\' (\d+); the row: (\d+); pairs at \[([0-9, ]+)\]')
    nn = 0; nd = 0
    for mm in pat.finditer(txt):
        s = tuple(int(q) for q in mm.group(1).split(','))
        tot, E, S, III, IIIn, Np, rowv = (int(mm.group(i)) for i in range(2, 9))
        L = [int(q) for q in mm.group(9).split(',')]
        B = L if len(L) == 24 else [x for x in L for _ in range(2)]
        r = run('named %s' % (mt.nm(s)), B, 8505)
        nn += 1
        mine = (r['split'], r['bad'], r['E'], r['Sprime'], r['IIIout'], r['IIIoutN'], r['Nprime'])
        if mine != (s, tot, E, S, III, IIIn, Np):
            nd += 1; print('DIFFERS from the text:', mine, (s, tot, E, S, III, IIIn, Np))
        if r['F0'] + r['E'] + r['Sprime'] + r['IIIout'] + r['Nprime'] != r['bad']:
            print('   pieces overlap by', r['F0'] + r['E'] + r['Sprime'] + r['IIIout'] + r['Nprime'] - r['bad'])
    print('named multisets of the text read and counted: %d; differing from the text in (split, total, E, S\', III, III outside N\', N\'): %d' % (nn, nd))
    # the families of Remark L996'
    B = [3, 9, 21, 27, 57, 75] + [32] * 9 + [67] * 9
    r = run('L996\' family on Z_105', B, 105)
    print('   |II| =', r['II'], '(text: 141120); all bad', r['bad'], '(text: 2845276)')
    B = [140, 385, 1715, 1855, 3006, 3009, 3430, 4005, 5005, 5005, 5005, 5390, 6860, 8010, 8013, 8435, 8470, 10010, 10010, 10010, 10150, 11725, 13017, 13475]
    r = run('L996\' family on Z_15015', B, 15015)
    print('   |II| =', r['II'], '(text: 141338); all bad', r['bad'], '(text: 2845494)')
    B = [1, 1, 1, 1, 2, 2, 48, 258, 279, 291, 339, 420, 420, 423, 480, 480, 501, 522, 582, 666, 669, 912, 945, 945]
    r = run('three times W18\'s class with 1,1,1,1,2,2 on Z_1215 (text, a-exact.out)', B, 1215)
    print('   III outside F0 and N\':', r['IIIoutN'], '(text: 101616); all bad', r['bad'], '(text: 3155836)')
elif which == 'os':
    # targeted: the rows (17,7), (15,9) with classes that have many bad signings at common divisors
    R17 = [241605, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615, 223650, 111825]
    R15 = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]
    cases = []
    # small moduli first: classes with the single structure at 3 (and 5), bad at common divisors
    for m in (3, 15, 45, 105):
        A = [0] * 15 + [m // 3, 2 * m // 3]
        for K in ([0] * 5 + [m // 3, 2 * m // 3], [0] * 7, [0] * 3 + [m // 3] * 2 + [2 * m // 3] * 2):
            cases.append(('(17,7) single structure at 3, m = %d' % m, [9 * x for x in A] + [(9 * x + 1) for x in K], 9 * m))
        A = [0] * 13 + [m // 3, 2 * m // 3]
        for K in ([0] * 7 + [m // 3, 2 * m // 3], [0] * 9, [0] * 3 + [m // 3] * 3 + [2 * m // 3] * 3):
            cases.append(('(15,9) single structure at 3, m = %d' % m, [9 * x for x in A] + [(9 * x + 1) for x in K], 9 * m))
    for m in (15, 105):
        A = [0] * 11 + [m // 3, 2 * m // 3] + [m // 5 * j for j in range(1, 5)]
        K = [0] * 1 + [m // 3, 2 * m // 3] + [m // 5 * j for j in range(1, 5)]
        cases.append(('(17,7) single at 3 and 5, m = %d' % m, [9 * x for x in A] + [(9 * x + 1) for x in K], 9 * m))
        A = [0] * 9 + [m // 3, 2 * m // 3] + [m // 5 * j for j in range(1, 5)]
        K = [0] * 3 + [m // 3, 2 * m // 3] + [m // 5 * j for j in range(1, 5)]
        cases.append(('(15,9) single at 3 and 5, m = %d' % m, [9 * x for x in A] + [(9 * x + 1) for x in K], 9 * m))
    # classes not (15,1,1) / (13,1,1): (9,4,4) and the like with equal elements
    for m in (9, 45):
        A = [0] * 9 + [m // 3] * 4 + [2 * m // 3] * 4
        K = [0] * 3 + [m // 3] * 2 + [2 * m // 3] * 2
        cases.append(('(17,7) classes (9,4,4) and (3,2,2), m = %d' % m, [9 * x for x in A] + [(9 * x + 1) for x in K], 9 * m))
        A = [0] * 7 + [m // 3] * 4 + [2 * m // 3] * 4
        K = [0] * 5 + [m // 3] * 2 + [2 * m // 3] * 2
        cases.append(('(15,9) classes (7,4,4) and (5,2,2), m = %d' % m, [9 * x for x in A] + [(9 * x + 1) for x in K], 9 * m))
    # the records of seventeen and fifteen (T17, T15) with a class of seven / nine of the single structure on the same primes
    K7 = [(a * 85085) % 255255 for a in (0, 0, 0, 0, 0, 1, 2)]
    cases.append(('(17,7): nine times T17\'s record with a class (5,1,1) at 3', [9 * x for x in R17] + [9 * x + 1 for x in K7], 9 * 255255))
    K9 = [(a * 5005) % 15015 for a in (0, 0, 0, 0, 0, 0, 0, 1, 2)]
    cases.append(('(15,9): nine times T15\'s record with a class (7,1,1) at 3', [9 * x for x in R15] + [9 * x + 1 for x in K9], 9 * 15015))
    for nm_, B, n in cases:
        if time.time() - T0 > budget: print('budget reached; not run:', nm_); continue
        B = [b % n for b in B]
        r = run(nm_, B, n)
    for key in ((17, 7), (15, 9)):
        print(mt.nm(key), 'classes met (3-split of the larger, T, o, 3-split of the smaller, T\', o\', |III \\ F0|, f(T,o,T\',o\')):')
        for c in STAT.get(key, {}).get('cls', []): print('    ', c)
else:
    rnd = random.Random(seed)
    S = mt.splits()
    fam = fam_III if which == 'III' else fam_II
    mods = (15, 45, 105, 35, 5, 21) if which == 'III' else (5, 7, 35, 25, 55, 385, 175)
    if which == 'pairs':
        S = [s for s in S if len(s) >= 2 and all(q % 2 == 0 for q in s)]
    nrun = 0
    while time.time() - T0 < budget:
        for s in S:
            if time.time() - T0 > budget: break
            if len(s) < 2 and which == 'III': continue
            m = rnd.choice(mods)
            if which == 'pairs':
                B, n = fam_pairs(s, rnd)
            else:
                B, n = fam(s, m, rnd)
            r = run('%s %s' % (which, mt.nm(s)), B, n, quiet=True)
            nrun += 1
    print('family %s, seed %d: %d multisets of twenty-four elements counted in %.0f s' % (which, seed, nrun, time.time() - T0))
    met = [k for k in STAT]
    print('first splits met (as counted):', len(met))
    print('rows with a signing of III outside F0:', sum(1 for k in STAT if STAT[k]['III'] > 0), '; rows of three even classes with a signing of S\':', sum(1 for k in STAT if STAT[k]['S'] > 0),
          '; rows with a class of odd size and three classes with a signing of II:', sum(1 for k in STAT if STAT[k]['II'] > 0))
    for k in sorted(STAT, key=lambda k: (len(k), [-q for q in k])):
        st = STAT[k]; row = ROWS[k]
        II = row['II2'] if row['II2'] is not None else row['II']; III = row['III2'] if row['III2'] is not None else row['III']
        print('   %s: %d multisets; largest II (mixed parity) %d of %s; largest S\' %d; largest III outside F0 %d of %s; largest outside F0 %d of %s'
              % (mt.nm(k), st['n'], st['II'], mt.fmt(II), st['S'], st['III'], mt.fmt(III), st['out'], mt.fmt(row['row'])))
if R6INFO:
    n6 = sum(len(v) for v in R6INFO.values()); nz = sum(1 for v in R6INFO.values() for i in v if i[0][0] > 0)
    print('(R6) single terms ASSERTED on %d multisets of %d first splits (%d of them with II not empty); largest number of parts on X u Y met, largest number of parts on Z for one part on X u Y met:'
          % (n6, len(R6INFO), nz), max(i[k][0] for v in R6INFO.values() for i in v for k in (0, 1)), max(i[k][1] for v in R6INFO.values() for i in v for k in (0, 1)))
print('FAILURES:', len(FAILS), FAILS[:20])
