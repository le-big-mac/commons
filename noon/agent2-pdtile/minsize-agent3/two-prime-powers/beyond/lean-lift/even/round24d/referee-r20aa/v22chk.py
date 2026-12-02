# Referee r20aa: Lemma V22 against exact counts.  Twenty-two elements in one class modulo 5^(i-1) with the sizes
# (5,5,4,4,4), (6,5,4,4,3) or (6,6,4,3,3) modulo 5^i.  All 2^22 signings, every divisor prime to 3 (cnt24.py).
import sys, random, time
import numpy as np
from cnt24 import *

def crt(res, mods):
    x, M = 0, 1
    for r, m in zip(res, mods):
        inv = pow(M, -1, m)
        x = x + M * (((r - x) * inv) % m)
        M *= m
    return x % M

LIM = {(5, 5, 4, 4, 4): (610, 1124), (6, 5, 4, 4, 3): (60, 574), (6, 6, 4, 3, 3): (72, 586)}
FAILS = []
STAT = {}

def analyse(label, n, A, i):
    Q = 5 ** i
    assert len(A) == 22 and len(classes_mod(A, 5 ** (i - 1))) == 1
    cl = classes_mod(A, Q)
    lst = tuple(sorted([len(c) for c in cl.values()], reverse=True))
    if lst not in LIM:
        return None
    d = nprime_data(A, n)
    Np = d['Np']
    outA = Np[~d['inA']]
    # class sums of the signings of N'(A) outside A(A)
    pos = {}
    for k, b in enumerate(A):
        pos.setdefault(b % Q, []).append(k)
    sums = {}
    for r, kk in pos.items():
        sg = np.zeros(len(outA), dtype=np.int64)
        for k in kk:
            sg += 1 - 2 * ((outA >> (21 - k)) & 1)
        sums[r] = sg
    odd = [r for r in pos if len(pos[r]) % 2 == 1]
    even = [r for r in pos if len(pos[r]) % 2 == 0]
    nA, nB, nC, other = 0, 0, 0, 0
    for j in range(len(outA)):
        u = [int(sums[r][j]) for r in odd]
        v = [int(sums[r][j]) for r in even]
        kind = None
        if u[0] == u[1] and v[0] == v[1] == v[2]:
            t = 1 if u[0] > 0 else -1
            if u[0] == 3 * t and v[0] == -4 * t:
                kind = 'k=i (3t,-4t)'; nA += 1
            elif lst == (5, 5, 4, 4, 4) and u[0] == 5 * t and v[0] == -2 * t:
                kind = 'k=i (5t,-2t)'; nB += 1
        if kind is None and lst == (5, 5, 4, 4, 4) and abs(u[0]) == 5 and u[0] == u[1] and v == [0, 0, 0]:
            kind = 'k>i'; nC += 1
        if kind is None:
            other += 1
    ok = True
    def chk(c, what):
        nonlocal ok
        if not c:
            ok = False
            FAILS.append((label, what, n, A))
            print('  FAIL', label, what, n, A, flush=True)
    chk(other == 0, 'a signing of N\' outside A(A) of neither kind (%d of them)' % other)
    chk(len(outA) <= LIM[lst][0], '|N\' \\ A(A)| = %d above %d' % (len(outA), LIM[lst][0]))
    chk(len(Np) <= LIM[lst][1], '|N\'| = %d above %d' % (len(Np), LIM[lst][1]))
    chk(int(d['inA'].sum()) <= 514, '|A(A)| above 514')
    if lst == (5, 5, 4, 4, 4):
        chk(nA + nB <= 178, 'kind k=i above 178'); chk(nC <= 432, 'kind k>i above 432')
    s = STAT.setdefault(lst, dict(count=0, maxout=0, maxNp=0, maxA=0, maxB=0, maxC=0, withA=0, withB=0, withC=0, maxAA=0))
    s['count'] += 1
    s['maxout'] = max(s['maxout'], len(outA)); s['maxNp'] = max(s['maxNp'], len(Np))
    s['maxA'] = max(s['maxA'], nA); s['maxB'] = max(s['maxB'], nB); s['maxC'] = max(s['maxC'], nC)
    s['withA'] += nA > 0; s['withB'] += nB > 0; s['withC'] += nC > 0
    s['maxAA'] = max(s['maxAA'], int(d['inA'].sum()))
    return (lst, len(Np), len(outA), nA, nB, nC, other)

def build(rng):
    lst = rng.choice(list(LIM))
    b5 = rng.choice([1, 1, 2, 2, 3])
    extra = rng.choice([[7], [7], [7, 11], [7, 13], [49], [11], [7, 3]])
    mods = [5 ** b5] + extra
    n = 1
    for m in mods: n *= m
    lab = list(range(5)); rng.shuffle(lab)
    r5 = []
    sizes = list(lst)
    for c, s in zip(lab, sizes):
        r5 += [c] * s
    # digits above the first level of 5
    dig = [0] * 22
    if b5 >= 2:
        mode = rng.choice(['flat', 'deep', 'deep', 'rand'])
        k0 = 0
        for s in sizes:
            idx = list(range(k0, k0 + s)); k0 += s
            if mode == 'deep':
                if s == 5:
                    ds = [0, 1, 2, 3, 4]
                elif s == 6:
                    ds = rng.choice([[0, 1, 2, 3, 4, 0], [0, 0, 1, 1, 2, 2], [0] * 6])
                elif s == 4:
                    ds = rng.choice([[0, 0, 0, 0], [0, 0, 1, 1], [0, 0, 0, 0]])
                else:
                    ds = rng.choice([[0, 0, 0], [0, 1, 2]])
                for a, dd in zip(idx, ds):
                    dig[a] = dd * (rng.choice([1, 5]) if b5 == 3 else 1)
            elif mode == 'rand':
                for a in idx:
                    dig[a] = rng.randrange(5 ** (b5 - 1)) if rng.random() < 0.3 else 0
    r5 = [c + 5 * d0 for c, d0 in zip(r5, dig)]
    cols = [r5]
    for m in extra:
        if m in (7, 49):
            mode = rng.choice(['34', '52', 'one', 'rand', '34', '52'])
            col = []
            c = rng.randrange(7)
            for s in sizes:
                if mode == '34':
                    base = {5: [4, 5, 6, c, c], 3: [4, 5, 6], 4: [0, 1, 2, 3], 6: [0, 1, 2, 3, c, c]}[s]
                elif mode == '52':
                    base = {5: [0, 1, 2, 3, 4], 4: [5, 6, c, c], 3: [0, 1, 2], 6: [3, 4, 5, 6, c, c]}[s]
                elif mode == 'one':
                    base = [0] * s
                else:
                    base = [rng.randrange(7) for _ in range(s)]
                base = list(base); rng.shuffle(base)
                col += base
            if m == 49:
                col = [x + 7 * rng.choice([0, 0, 1]) for x in col]
        elif m == 3:
            col = [rng.randrange(3) for _ in range(22)]
        else:
            mode = rng.choice(['one', 'one', 'rand2', 'two'])
            if mode == 'one':
                col = [0] * 22
            elif mode == 'rand2':
                col = [rng.choice([0, 1]) for _ in range(22)]
            else:
                lab2 = list(range(m)); rng.shuffle(lab2)
                col = [lab2[k // 2] for k in range(22)]; rng.shuffle(col)
        cols.append(col)
    # perturb: move the residue of up to two elements at one prime
    for _ in range(rng.choice([0, 0, 1, 2])):
        j = rng.randrange(1, len(cols))
        cols[j][rng.randrange(22)] = rng.randrange(mods[j])
    A = [crt([col[k] for col in cols], mods) for k in range(22)]
    return n, A

def main():
    rng = random.Random(int(sys.argv[1]))
    tmax = float(sys.argv[2])
    t0 = time.time()
    cnt = 0
    while time.time() - t0 < tmax:
        n, A = build(rng)
        r = analyse('V%d' % cnt, n, A, 1)
        if r is not None:
            cnt += 1
            if r[2] > 0 and cnt % 1 == 0 and (r[3] or r[4]) and r[5]:
                print('both kinds:', n, A, r, flush=True)
    for lst, s in STAT.items():
        print(lst, s)
    print('RESULT: %d multisets of twenty-two elements, %d failures' % (cnt, len(FAILS)))

main()
