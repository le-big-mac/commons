# rz1.py -- referee z20ba: Statements 1, 2, 3 of Z20b against exact counts (own counter zcore.py).
# usage: rz1.py FAMILY [seed] [count]
import sys, time, random
import numpy as np
from zcore import *

H18 = {(4,4,4,4,2), (6,4,4,2,2), (6,6,2,2,2), (8,4,2,2,2)}

def v5n(n):
    k = 0
    while n % 5 == 0: n //= 5; k += 1
    return k

def h18group(n, A):
    """is A one full group at a level i of 5 (5^i | n) with sizes in H18?"""
    for i in range(1, v5n(n) + 1):
        if len(set(b % 5**(i-1) for b in A)) != 1: continue
        cl = {}
        for b in A: cl[b % 5**i] = cl.get(b % 5**i, 0) + 1
        if tuple(sorted(cl.values(), reverse=True)) in H18: return True
    return False

def check(name, n, C, out):
    t0 = time.time()
    j1, classes = split(n, C)
    sizes = tuple(len(c) for c in classes)
    assert sizes == (16, 2, 2), (name, sizes)
    C = [C[t] for t in classes[0]] + [C[t] for t in classes[1]] + [C[t] for t in classes[2]]
    C16, Q, Qp = C[:16], C[16:18], C[18:20]
    R = zsets(n, C)
    assert R['j1'] == j1 and [len(c) for c in R['classes']] == [16, 2, 2]
    assert R['classes'][0] == list(range(16)) and R['classes'][1] == [16, 17] and R['classes'][2] == [18, 19]
    Z, ZII, ZIII, E, Y, Np = R['Z'], R['ZII'], R['ZIII'], R['E'], R['Y'], R['Np']
    cs = R['cs']
    fails = []
    def A(cond, what):
        if not cond: fails.append(what)
    A(not R['Zlow'].any(), 'a witness below the split level')
    A(not (Z & ~(E | Y | ZIII)).any(), 'Z not inside E + Y + Z_III')
    A(int(E.sum()) == 22880, '|E| = 22880')
    yi = np.flatnonzero(Y)
    # (i)
    A(bool(np.all(cs[1][yi] == cs[2][yi])) and bool(np.all(cs[1][yi] != cs[0][yi])), 'Statement 2 (i): sums')
    # eighteen elements
    NA, EA, DA = nprime_exc(n, C16 + Q)
    NB, EB, DB = nprime_exc(n, C16 + Qp)
    fib = {}; fibp = {}
    for c in yi:
        c = int(c)
        eta = (c & 0xFFFF) | (((~(c >> 16)) & 3) << 16)
        etap = (c & 0xFFFF) | (((~(c >> 18)) & 3) << 16)
        A(eta in NA, 'Statement 2 (i): eta in N\'(A)')
        A(etap in NB, 'Statement 2 (i): eta\' in N\'(A\')')
        for (j, e), w in R['wit'].items():
            if j == j1 and w[c]:
                A(eta in DA and e in DA[eta], 'Statement 2 (i): eta bad at the witness divisor')
                A(etap in DB and e in DB[etap], 'Statement 2 (i): eta\' bad at the witness divisor')
        fib.setdefault(eta, []).append(c); fibp.setdefault(etap, []).append(c)
    two = 0; twop = 0
    for eta, cc in fib.items():
        A(len(cc) <= 2, 'Statement 2 (ii): at most two over one eta')
        if len(cc) >= 2:
            two += 1; A(eta in EA, 'Statement 2 (ii): two over one eta only if eta in Exc(A)')
    for eta, cc in fibp.items():
        A(len(cc) <= 2, 'Statement 2 (ii): at most two over one eta\'')
        if len(cc) >= 2:
            twop += 1; A(eta in EB, 'Statement 2 (ii): two over one eta\' only if eta\' in Exc(A\')')
    nY = len(yi)
    A(nY <= len(NA) + len(EA) and nY <= len(NB) + len(EB), 'Statement 2 (iii): |Y| <= |N\'(A)| + |Exc(A)|')
    # Statement 1 for A and A'
    for (AA, NN, EE, tag) in ((C16 + Q, NA, EA, 'A'), (C16 + Qp, NB, EB, "A'")):
        A(len(NN) + len(EE) <= 544, 'Statement 1: |N\'| + |Exc| <= 544 for ' + tag)
        if h18group(n, AA):
            A(len(EE) == 0, 'Statement 1: Exc empty under H18 for ' + tag)
        else:
            A(len(NN) <= 484 and len(EE) <= 34, 'Statement 1: 484 and 34 for ' + tag)
    # the class of sixteen
    R16 = zsets(n, C16)
    z16 = int(R16['Z'].sum())
    s16 = tuple(len(c) for c in R16['classes'])
    y16 = int(R16['Y'].sum()) if 'Y' in R16 else 0
    A(z16 <= 2226, '|Z(C16)| <= 2226')
    if not (s16 == (6, 6, 4) and y16 > 0):
        A(z16 <= 2208, '|Z(C16)| <= 2208 outside (6,6,4) with Y(C16) not empty')
    if s16 == (6, 6, 4):
        A(z16 <= 1872 + 336 + y16, '|Z(C16)| <= 1872 + 336 + |Y(C16)| for (6,6,4)')
        A(y16 <= 18, '|Y(C16)| <= 18')
    nZ = int(Z.sum()); nIII = int(ZIII.sum())
    A(nIII <= 4 * z16, '|Z_III| <= 4 |Z(C16)|')
    A(nZ <= 22880 + nY + 4 * z16, 'Statement 3: first inequality')
    A(nZ <= 32328, 'Statement 3: 32328')
    if not (s16 == (6, 6, 4) and y16 > 0):
        A(nZ <= 32256, 'Statement 3: 32256 unless (6,6,4) with Y(C16) not empty')
    yN = int((Y & Np).sum())
    line = (f"{name} n={n} |Z|={nZ} E={int(E.sum())} |Y|={nY} (in N'(C): {yN}) |Z_III|={nIII} split16={s16} |Z(C16)|={z16} |Y(C16)|={y16} "
            f"|N'(A)|={len(NA)} |Exc(A)|={len(EA)} two-over-one: {two} ; |N'(A')|={len(NB)} |Exc(A')|={len(EB)} two-over-one: {twop} ; "
            f"FAILS: {sorted(set(fails)) if fails else 'none'} ; {time.time()-t0:.0f}s C={C}")
    print(line, file=out, flush=True)
    return dict(nZ=nZ, nY=nY, yN=yN, two=two + twop, z16=z16, y16=y16, nIII=nIII, sA=max(len(NA) + len(EA), len(NB) + len(EB)),
                exc=max(len(EA), len(EB)), fails=len(fails))

def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        M = n // q
        x += r * M * pow(M, -1, q)
    return x % n

FIXED = [
 ("record20 (Statement 11 (vi))", 2835, [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]),
 ("R16a's B_X", 15015, [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931]),
 ("R16a's B_Y", 15015, [10857, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 1716, 12441, 14157, 9867, 13299, 2926, 1573, 9581, 4928]),
 ("Z20's Fact 8 (c)", 14175, [261, 978, 978, 1677, 1677, 2115, 2430, 3027, 3027, 4375, 5931, 6076, 8346, 8750, 9078, 9078, 10451, 10620, 10935, 14016]),
]

def fam_ny(rng):
    """built so that one signing c lies in Y(C) and in N'(C): bad at 15 with the witness (1,5), and bad at 77.
    modulo 11: nine single elements (sign +, residue b0 modulo 7), a class T5 (five elements, net sign +, slice x^b0 modulo 7),
    a class T6 (six elements, sign -, the six other residues modulo 7).  modulo 5: Q and Q' in T6 (sign -), residues a, b;
    the class of sixteen has class sums 2 - [t=a] - [t=b].  One element is moved at random in a third of the cases."""
    b0 = rng.randrange(7)
    t = list(range(11)); rng.shuffle(t)
    others7 = [r for r in range(7) if r != b0]
    p1, p2 = rng.sample(others7, 2) if rng.random() < 0.7 else (rng.choice(others7),) * 2
    el = []   # (sign, res11, res7)
    for k in range(9): el.append((+1, t[k], b0))
    el += [(+1, t[9], b0), (+1, t[9], p1), (-1, t[9], p1), (+1, t[9], p2), (-1, t[9], p2)]
    six = others7[:]; rng.shuffle(six)
    for r in six: el.append((-1, t[10], r))
    # classes modulo 3: Q, Q' = four of the six of T6
    qs = rng.sample(range(14, 20), 4)
    Q, Qp = qs[:2], qs[2:]
    c16 = [k for k in range(20) if k not in qs]
    a = rng.randrange(5); b = a if rng.random() < 0.5 else rng.choice([x for x in range(5) if x != a])
    res5 = {}
    res5[Q[0]] = a; res5[Q[1]] = b; res5[Qp[0]] = a; res5[Qp[1]] = b
    plus = [k for k in c16 if el[k][0] > 0]; minus = [k for k in c16 if el[k][0] < 0]
    rng.shuffle(plus); rng.shuffle(minus)
    assert len(plus) == 12 and len(minus) == 4
    # class sums wanted: 2 - [t=a] - [t=b]; choose numbers of minus signs per class, then plus = sum + minus
    want = [2 - (x == a) - (x == b) for x in range(5)]
    for _ in range(1000):
        mm = [0] * 5
        for k in range(4): mm[rng.randrange(5)] += 1
        pp = [want[x] + mm[x] for x in range(5)]
        if min(pp) >= 0 and sum(pp) == 12: break
    else:
        return None
    ip = 0; im = 0
    for x in range(5):
        for _ in range(pp[x]): res5[plus[ip]] = x; ip += 1
        for _ in range(mm[x]): res5[minus[im]] = x; im += 1
    res3 = {k: 0 for k in c16}; res3[Q[0]] = res3[Q[1]] = 1; res3[Qp[0]] = res3[Qp[1]] = 2
    mods = [3, 5, 7, 11]
    C = [crt([res3[k], res5[k], el[k][2], el[k][1]], mods) for k in range(20)]
    if rng.random() < 0.33:
        k = rng.randrange(20)
        C[k] = crt([res3[k], rng.randrange(5), rng.randrange(7), rng.randrange(11)], mods)
    return 1155, C

def fam_bx(rng):
    """R16a's B_X or B_Y with a new pair Q' whose residues modulo 5, 7, 11, 13 are those of the elements of Q, each prime in
    the same or the swapped order, or (one prime) at random"""
    name, n, C = FIXED[1] if rng.random() < 0.5 else FIXED[2]
    j1, classes = split(n, C)
    C16 = [C[t] for t in classes[0]]; Q = [C[t] for t in classes[1]]; Qp = [C[t] for t in classes[2]]
    r3 = Qp[0] % 3
    new = [[r3], [r3]]
    for p in (5, 7, 11, 13):
        u = rng.random()
        if u < 0.45: new[0].append(Q[0] % p); new[1].append(Q[1] % p)
        elif u < 0.9: new[0].append(Q[1] % p); new[1].append(Q[0] % p)
        else: new[0].append(rng.randrange(p)); new[1].append(rng.randrange(p))
    Qn = [crt(x, [3, 5, 7, 11, 13]) for x in new]
    return n, C16 + Q + Qn

LISTS5 = [(4,4,4,4,2), (6,4,4,2,2), (6,6,2,2,2), (8,4,2,2,2), (10,2,2,2,2), (4,4,4,3,3), (6,4,4,4,0), (5,5,4,2,2), (18,0,0,0,0), (9,9,0,0,0)]
LISTS7 = [(4,4,2,2,2,2,2), (4,2,2,2,2,2,4), (6,2,2,2,2,2,2), (3,3,3,3,2,2,2), (18,0,0,0,0,0,0), (9,9,0,0,0,0,0), (12,1,1,1,1,1,1), (6,6,6,0,0,0,0)]
LISTS11 = [(8,) + (1,)*10, (6,) + (1,)*10 + (2,), (18,), (9, 9), (12, 6), (2,)*9, (4,4,2,2,2,2,1,1)]

def lay(rng, sizes, p, m):
    """residues modulo p for m elements following a list of sizes (trimmed or padded at random), shuffled"""
    cls = list(range(p)); rng.shuffle(cls)
    r = []
    for s, c in zip(sizes, cls): r += [c] * s
    while len(r) < m: r.append(rng.randrange(p))
    r = r[:m]; rng.shuffle(r)
    return r

def fam_rand(rng):
    """structured: lists of sizes at 5, 7, 11 for A = C16 + Q (eighteen elements), the pair Q' copies the residues of Q at each
    prime in the same order, swapped, equal, or at random; modulus 3*5*7*11 or 9*5*7*11 or 3*25*7*11 (second digit of 5 at random
    from a small palette) or 3*5*7*13"""
    kind = rng.choice(['1155', '3465', '5775', '1365'])
    r5 = lay(rng, rng.choice(LISTS5), 5, 18); r7 = lay(rng, rng.choice(LISTS7), 7, 18)
    big = 13 if kind == '1365' else 11
    r11 = lay(rng, rng.choice(LISTS11), big, 18)
    def pair(r, p):
        u = rng.random()
        if u < 0.4: return [r[16], r[17]]
        if u < 0.8: return [r[17], r[16]]
        if u < 0.9: x = rng.choice([r[16], r[17]]); return [x, x]
        return [rng.randrange(p), rng.randrange(p)]
    r5 += pair(r5, 5); r7 += pair(r7, 7); r11 += pair(r11, big)
    r3 = [0] * 16 + [1, 1, 2, 2]
    if kind == '3465':
        r3 = [3 * rng.randrange(3) for _ in range(16)] + [1 + 3 * rng.randrange(3)] * 2 + [2 + 3 * rng.randrange(3)] * 2
        if rng.random() < 0.6:
            sp = rng.choice([(6, 6, 4), (10, 4, 2), (12, 2, 2), (8, 4, 4), (8, 6, 2)])
            x = [0] * sp[0] + [3] * sp[1] + [6] * sp[2]; rng.shuffle(x); r3[:16] = x
        mods = [9, 5, 7, 11]
    elif kind == '5775':
        pal = rng.sample(range(5), rng.choice([1, 2, 5]))
        r5 = [x + 5 * rng.choice(pal) for x in r5]
        mods = [3, 25, 7, 11]
    elif kind == '1365': mods = [3, 5, 7, 13]
    else: mods = [3, 5, 7, 11]
    n = 1
    for q in mods: n *= q
    return n, [crt([r3[k], r5[k], r7[k], r11[k]], mods) for k in range(20)]

def fam_e664(rng):
    """the class of sixteen is T16's Remark E664' multiset (Z_15: |Z| = 1872 + 10, as Z20 quotes it) lifted to the class 0 modulo 3
    of Z_45 or Z_315, so that Y(C16) is not empty; the two pairs copy residues of the sixteen or are random"""
    base = [0, 0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 10, 11, 12, 13, 14]
    kind = rng.choice(['45', '315'])
    if kind == '45':
        mods = [9, 5]; n = 45
        C16 = [crt([3 * (b % 3), b % 5], mods) for b in base]
    else:
        mods = [9, 5, 7]; n = 315
        pal = rng.sample(range(7), rng.choice([1, 1, 2]))
        C16 = [crt([3 * (b % 3), b % 5, rng.choice(pal)], mods) for b in base]
    def pr(c):
        x = rng.choice(C16) if rng.random() < 0.7 else rng.randrange(n)
        y = x if rng.random() < 0.5 else (rng.choice(C16) if rng.random() < 0.7 else rng.randrange(n))
        out = []
        for z in (x, y):
            r = [c + 3 * rng.randrange(3)] + [z % q for q in mods[1:]]
            out.append(crt(r, mods))
        return out
    return n, C16 + pr(1) + pr(2)

def main():
    fam = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1; cnt = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    tmax = float(sys.argv[4]) if len(sys.argv) > 4 else 600.0
    rng = random.Random(seed)
    out = sys.stdout
    t0 = time.time()
    tot = []
    if fam == 'fixed':
        for name, n, C in FIXED:
            tot.append(check(name, n, C, out))
    else:
        gen = {'ny': fam_ny, 'bx': fam_bx, 'rand': fam_rand, 'e664': fam_e664}[fam]
        k = 0; tries = 0
        while k < cnt and time.time() - t0 < tmax:
            tries += 1
            g = gen(rng)
            if g is None: continue
            n, C = g
            j1, classes = split(n, C)
            if tuple(len(c) for c in classes) != (16, 2, 2): continue
            k += 1
            tot.append(check(f"{fam}-{seed}-{k}", n, C, out))
    print(f"SUMMARY {fam} seed {seed}: multisets {len(tot)}; with Y not empty {sum(1 for r in tot if r['nY'])}; largest |Y| {max(r['nY'] for r in tot)}; "
          f"largest |Z| {max(r['nZ'] for r in tot)}; multisets with a signing of Y in N'(C) {sum(1 for r in tot if r['yN'])}, such signings in all {sum(r['yN'] for r in tot)}; "
          f"multisets with two signings over one eta {sum(1 for r in tot if r['two'])}; largest |N'(A)|+|Exc(A)| {max(r['sA'] for r in tot)}; largest |Exc| {max(r['exc'] for r in tot)}; "
          f"largest |Z(C16)| {max(r['z16'] for r in tot)}; multisets with Y(C16) not empty {sum(1 for r in tot if r['y16'])}; largest |Z_III| {max(r['nIII'] for r in tot)}; "
          f"multisets with a failed assertion {sum(1 for r in tot if r['fails'])}; {time.time()-t0:.0f}s", flush=True)

if __name__ == '__main__':
    main()
