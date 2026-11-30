"""Role K21.  Named multisets of twenty-one elements in the setting M, each counted exactly (lib21, every divisor of
the modulus) and by the description (setm21.predict, which reads the multiset), with the conditions of Theorem 2
read from the multiset:
 1. the brief's multiset: the sets S_3, S_5, S_7, T_11, T_13, T_17, T_19, the numbers c and c', the conditions;
 2. the brief's multiset reduced modulo 105 * prod(Pi) for the sixteen sets Pi of the primes 11, 13, 17, 19;
 3. systems with (iv) to (viii) and every pair (c, c'), 0 <= c, c' <= 3: count = 248462 - c(c+1) - 2c';
 4. the families B and C of Proposition T3, and neighbours of them;
 5. two live levels of 11; one single element in the full group of 11;
 6. S_3, S_5, S_7 not pairwise disjoint: a short random search for a large count (a lower bound for that case).
usage: named21.py SEED TRIALS"""
import sys, random
import numpy as np
import lib21, setm21
TOPV = {11: 994, 13: 272, 17: 20, 19: 6}; MAXC = 248462
M = 21
def single(p, S):
    S = sorted(S); assert len(S) == p - 1
    return (p, [1 + S.index(t) if t in S else 0 for t in range(M)])
def pieces(q, Ts, a=1):
    res = [None] * M; j = 0
    for T in Ts:
        for t in T: res[t] = j
        j += 1
    for t in range(M):
        if res[t] is None: res[t] = j; j += 1
    assert j == q, (q, j)
    return (q, res)
def u19(U):
    """19^2: nineteen elements in the class 0 modulo 19 with nineteen second digits, the two of U in one other class"""
    res = [None] * M; j = 0
    for t in range(M):
        if t in U: res[t] = 1
        else: res[t] = 19 * j; j += 1
    assert j == 19
    return (361, res)
def deep11(T):
    """11^2: T (eleven elements) in the class 0 modulo 11 with eleven second digits, the ten others alone modulo 11"""
    res = [None] * M; j = 1; k = 0
    for t in range(M):
        if t in T: res[t] = 11 * k; k += 1
        else: res[t] = j; j += 1
    assert k == 11 and j == 11
    return (121, res)
def make(cols):
    mods = [c[0] for c in cols]; n = 1
    for x in mods: n *= x
    return [lib21.crt([c[1][t] for c in cols], mods) for t in range(M)], n
def read(B, n):
    pr = setm21.predict(B, n); assert pr is not None
    L = pr['live']; S3, S5, S7 = pr['S'][3], pr['S'][5], pr['S'][7]
    def shape(q): return (sorted((len(t) for t in L[q][2]), reverse=True), sorted((len(u) for u in L[q][3]), reverse=True)) if q in L else None
    c4 = pr['disjoint']
    c5 = shape(11) == ([11], []) and (S3 | S5) <= set(L[11][2][0])
    c6 = shape(13) == ([9], []) and (S3 | S5) <= set(L[13][2][0])
    c7 = shape(17) == ([5], []); c8 = shape(19) == ([3], [])
    cc = cp = None
    if c5 and c6:
        T11 = set(L[11][2][0]); T13 = set(L[13][2][0]); cc = len(T11 & T13) - 6
        if c8: cp = len(set(L[19][2][0]) & (T11 - S3 - S5))
        elif shape(19) == ([], [2]): cp = len(set(L[19][3][0]) & (T11 - S3 - S5))
    desc = 2 * int(pr['all'].sum())
    return dict(pr=pr, c4=c4, c5=c5, c6=c6, c7=c7, c8=c8, c=cc, cp=cp, shapes={q: shape(q) for q in (11, 13, 17, 19)}, desc=desc, z={q: 2 * int(pr['Z'][q].sum()) for q in pr['Z']}, nlive={q: L[q][4] for q in L}, k={q: len(L[q][1]) for q in L})
FULL = []
def line(name, B, n, want=None):
    """one short line to the output (the count from the definition, ASSERTED equal to the count by the description
    and, where a count is stated in the call, to that), and the long line with the structures and the least divisors
    to named21.full.out"""
    tot, byd = lib21.count(B, n, detail=True); r = read(B, n)
    assert tot == r['desc'], (name, tot, r['desc'])
    if want is not None: assert tot == want, (name, tot, want)
    yn = lambda b: 'yes' if b else 'no'
    print('%s: Z_%d: %d%s; disjoint, (v), (vi), (vii), (viii): %s; c, c\': %s, %s; |Z_11|, |Z_13|, |Z_17|, |Z_19|: %s' % (name, n, tot, '' if want is None else ' = stated', ' '.join(yn(b) for b in (r['c4'], r['c5'], r['c6'], r['c7'], r['c8'])), r['c'], r['cp'], ', '.join(str(r['z'][q]) for q in (11, 13, 17, 19))))
    FULL.append('%s: modulus %d: %d bad signings from the definition = %d by the description (ASSERTED)%s; structures (sizes of the T-pieces, of the U-pieces) %s; by least divisor %s' % (name, n, tot, r['desc'], '' if want is None else ' = %d as stated (ASSERTED)' % want, r['shapes'], byd))
    return tot, r
print('1. the brief\'s multiset')
B, n = lib21.BRIEF21, lib21.NBRIEF
tot, r = line('brief', B, n, MAXC)
pr = r['pr']; L = pr['live']
S3, S5, S7 = pr['S'][3], pr['S'][5], pr['S'][7]
print('   positions (0 to 20 in the brief\'s order): S_3 = %s, S_5 = %s, S_7 = %s, T_11 = %s, T_13 = %s, T_17 = %s, T_19 = %s' % (sorted(S3), sorted(S5), sorted(S7), sorted(L[11][2][0]), sorted(L[13][2][0]), sorted(L[17][2][0]), sorted(L[19][2][0])))
assert r['c4'] and r['c5'] and r['c6'] and r['c7'] and r['c8'] and r['c'] == 0 and r['cp'] == 0
print('   conditions (iv) to (x) of Theorem 2 hold (ASSERTED): T_11 and T_13 meet in S_3 u S_5 only, T_19 meets T_11 inside S_3 u S_5 only: T_11 n T_13 = %s, T_19 n T_11 = %s' % (sorted(set(L[11][2][0]) & set(L[13][2][0])), sorted(set(L[19][2][0]) & set(L[11][2][0]))))
print('2. the brief\'s multiset reduced modulo 105 * prod(Pi)')
for mask in range(16):
    Pi = [q for j, q in enumerate((11, 13, 17, 19)) if mask >> j & 1]
    nn = 105
    for q in Pi: nn *= q
    Bn = [b % nn for b in B]; t2 = lib21.count(Bn, nn); want = 247170 + sum(TOPV[q] for q in Pi)
    assert t2 == want and setm21.predict(Bn, nn) is not None
    print('   Pi = %s: modulus %d: %d = 247170 + %s (ASSERTED; in the setting M: ASSERTED)' % (Pi, nn, t2, ' + '.join(str(TOPV[q]) for q in Pi) or '0'))
print('3. systems with (iv) to (viii), by (c, c\')')
S3 = {0, 1}; S5 = {2, 3, 4, 5}; S7 = {6, 7, 8, 9, 10, 11}
F11 = {12, 13, 14, 15, 16}; T11 = S3 | S5 | F11
F13s = {0: {17, 18, 19}, 1: {16, 17, 18}, 2: {15, 16, 17}, 3: {14, 15, 16}}
T19s = {0: {18, 19, 20}, 1: {16, 19, 20}, 2: {15, 16, 20}, 3: {14, 15, 16}}
T17 = {0, 6, 12, 17, 20}
base = [single(3, S3), single(5, S5), single(7, S7)]
for c in range(4):
    for cp in range(4):
        Bc, nc = make(base + [pieces(11, [T11]), pieces(13, [S3 | S5 | F13s[c]]), pieces(17, [T17]), pieces(19, [T19s[cp]])])
        tot, r = line('   (c, c\') = (%d, %d)' % (c, cp), Bc, nc, MAXC - c * (c + 1) - 2 * cp); assert (r['c'], r['cp']) == (c, cp)
print('4. the families B and C of Proposition T3 and neighbours')
T13 = S3 | S5 | F13s[0]
std = base + [pieces(11, [T11]), pieces(13, [T13])]
Bc, nc = make(std + [pieces(17, [{0, 6, 12}, {17, 20, 7}]), pieces(19, [T19s[0]])]); line('   family B: 17 at ((3,3,1^15); 0), c = c\' = 0', Bc, nc, MAXC - 2)
Bc, nc = make(std + [pieces(17, [{0, 6, 12}, {17, 20, 7}]), pieces(19, [T19s[1]])]); line('   17 at ((3,3,1^15); 0), c\' = 1', Bc, nc, MAXC - 4)
Bc, nc = make(std + [pieces(17, [T17]), u19({19, 20})]); line('   family C: 19 at ((1^19); 2), outside class {19, 20} not in T_11', Bc, nc, MAXC - 2)
Bc, nc = make(std + [pieces(17, [T17]), u19({0, 1})]); line('   family C: 19 at ((1^19); 2), outside class S_3', Bc, nc, MAXC - 2)
Bc, nc = make(std + [pieces(17, [T17]), u19({16, 20})]); line('   19 at ((1^19); 2), outside class {16, 20}, one free element of T_11', Bc, nc, MAXC - 4)
Bc, nc = make(std + [pieces(17, [T17])]); line('   no 19 in the modulus', Bc, nc, MAXC - 6)
Bc, nc = make(std + [pieces(17, [{0, 6, 12}, {17, 20, 7}]), u19({19, 20})]); line('   17 at ((3,3,1^15); 0) and 19 at ((1^19); 2), c = c\' = 0', Bc, nc, MAXC - 4)
Bc, nc = make(base + [pieces(11, [T11]), pieces(13, [S3 | S5 | F13s[1]]), pieces(17, [{0, 6, 12}, {17, 20, 7}]), u19({16, 20})]); line('   17 at ((3,3,1^15); 0) and 19 at ((1^19); 2), c = 1, c\' = 1', Bc, nc, MAXC - 8)
Bc, nc = make(base + [pieces(11, [T11]), pieces(13, [S3 | S5 | F13s[3]]), pieces(17, [T17]), u19({15, 16})]); line('   19 at ((1^19); 2), c = 3, c\' = 2', Bc, nc, MAXC - 2 - 12 - 4)
Bc, nc = make(std + [pieces(17, [{2, 3, 4, 5}, {0, 1}]), pieces(19, [T19s[0]])]); line('   17 at ((4,2,1^15); 0) with S_5 and S_3 its two classes (|Z_17| = 2, the pair (3,5))', Bc, nc, MAXC - 18)
print('5. two live levels of 11; one single element in the full group of 11')
Bc, nc = make(base + [deep11(T11), pieces(13, [T13]), pieces(17, [T17]), pieces(19, [T19s[0]])]); tot, r = line('   11^2: T_11 with eleven second digits (two live levels of 11)', Bc, nc, MAXC); assert r['nlive'][11] == 2
Bc, nc = make(base + [pieces(11, [{0, 1}, {2, 3}, {4, 5}, {6, 7}, {8, 9}, {10, 11}, {12, 13}, {14, 15}, {16, 17}, {18, 19}]), pieces(13, [T13]), pieces(17, [T17]), pieces(19, [T19s[0]])]); tot, r = line('   11 at ((2^10,1); 0), S_3 one of its classes', Bc, nc); assert r['k'][11] == 1 and r['z'][11] == 0
Bc, nc = make(base + [pieces(11, [{0, 20}, {2, 3}, {4, 5}, {6, 7}, {8, 9}, {10, 11}, {12, 13}, {14, 15}, {16, 17}, {18, 19}]), pieces(13, [T13]), pieces(17, [T17]), pieces(19, [T19s[0]])]); tot, r = line('   11 at ((2^10,1); 0), its single element in S_3', Bc, nc); assert r['k'][11] == 1 and r['z'][11] == 0
print('6. not pairwise disjoint: a random search')
rng = random.Random(int(sys.argv[1])); TR = int(sys.argv[2]); best = (0, None); hist = {}
for trial in range(TR):
    els = list(range(M)); rng.shuffle(els)
    s = rng.choice([1, 1, 2, 3, 3, 4]); kind = rng.choice(['57', '57', '57', '37'])
    if kind == '57': A3 = set(els[0:2]); A5 = set(els[2:6]); A7 = set(els[6 - s:12 - s])
    else: A7 = set(els[0:6]); A3 = set(els[0:1] + els[6:7]) if rng.random() < 0.5 else set(els[0:2]); A5 = set(els[7:11])
    V = A3 | A5 | A7
    def fill(core, size):
        core = set(core)
        if len(core) > size: core = set(A3 | A5)
        rest = [t for t in range(M) if t not in core]; rng.shuffle(rest)
        return core | set(rest[:size - len(core)])
    t11 = fill(V if rng.random() < 0.9 else A3 | A5, 11); t13 = fill(V if rng.random() < 0.7 else A3 | A5, 9)
    Bc, nc = make([single(3, A3), single(5, A5), single(7, A7), pieces(11, [t11]), pieces(13, [t13]), pieces(17, [fill(set(), 5)]), pieces(19, [fill(set(), 3)])])
    pr = setm21.predict(Bc, nc); assert pr is not None and not pr['disjoint']
    tot = lib21.count(Bc, nc); assert tot == 2 * int(pr['all'].sum()) and tot <= 247570
    hist[tot] = hist.get(tot, 0) + 1
    if tot > best[0]: best = (tot, (Bc, nc, sorted(A3), sorted(A5), sorted(A7), sorted(t11), sorted(t13)))
print('   %d systems with S_3, S_5, S_7 not pairwise disjoint, each counted from the definition = by the description, each <= 247570 (ASSERTED); the largest count: %d, at S_3 = %s, S_5 = %s, S_7 = %s, T_11 = %s, T_13 = %s; the multiset %s on Z_%d; the five largest counts met: %s' % (TR, best[0], best[1][2], best[1][3], best[1][4], best[1][5], best[1][6], best[1][0], best[1][1], sorted(hist, reverse=True)[:5]))
open('named21.full.out', 'w').write('\n'.join(FULL) + '\n')
print('(in every line above: the count from the definition = the count by the description, ASSERTED; "= stated": = the count that the program states for the system, ASSERTED; the structures and the counts by least divisor of every system: named21.full.out)')
