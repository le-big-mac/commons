# rs1.py -- referee z20ba: Statement 1 of Z20b (eighteen elements: |N'(A)| + |Exc(A)| <= 544, and the two cases) against
# exact counts on multisets A of eighteen elements alone (own counter zcore.py; Exc from R16a's definition).
# usage: rs1.py seed count tmax
import sys, time, random
from zcore import *
from rz1 import h18group, crt, lay

AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]   # R16a's A_X, Z_5005

L5 = [(4,4,4,4,2), (6,4,4,2,2), (6,6,2,2,2), (8,4,2,2,2), (10,2,2,2,2), (10,2,2,2,2), (4,4,4,3,3), (5,5,4,2,2), (18,), (9, 9), (12,2,2,2), (10,4,2,2), (7,5,2,2,2)]
L7 = [(4,4,2,2,2,2,2), (6,2,2,2,2,2,2), (3,3,3,3,2,2,2), (18,), (9, 9), (12,1,1,1,1,1,1), (6,6,6), (4,4,4,2,2,1,1), (2,2,2,2,2,2,2)]
L11 = [(8,) + (1,)*10, (6,) + (1,)*10, (18,), (9, 9), (12, 6), (2,)*9, (4,4,2,2,2,2,1,1), (6,6,6)]
L13 = [(6,) + (1,)*12, (18,), (9, 9), (2,)*9, (5,) + (1,)*12 + (1,), (12, 6)]

def gen(rng):
    u = rng.random()
    if u < 0.12:
        A = AX[:]
        for _ in range(rng.choice([0, 1, 1, 2])):
            k = rng.randrange(18)
            A[k] = crt([rng.choice([A[k] % p, rng.randrange(p)]) for p in (5, 7, 11, 13)], [5, 7, 11, 13])
        return 5005, A
    kind = rng.choice(['5005', '1925', '175', '385', '455', '1225', '875', '9625'])
    r5 = lay(rng, rng.choice(L5), 5, 18); r7 = lay(rng, rng.choice(L7), 7, 18)
    if kind in ('1925', '175', '1225', '875', '9625'):
        # a second (and third) digit of 5: the largest class gets a list, the others a palette
        cnt = {}
        for x in r5: cnt[x] = cnt.get(x, 0) + 1
        big = max(cnt, key=cnt.get)
        lev3 = kind in ('875', '9625')
        st = rng.choice(['b', 'c', 'a', 'rand', 'flat'])
        d2 = {}; d3 = {}
        idx = [t for t in range(18) if r5[t] == big]
        if st == 'b': seq = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
        elif st == 'c': seq = [0, 0, 0, 0, 0, 0, 1, 2, 3, 4]
        elif st == 'a': seq = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]
        elif st == 'flat': seq = [0] * 10
        else: seq = [rng.randrange(5) for _ in range(10)]
        for z, t in enumerate(idx):
            d2[t] = seq[z % 10]; d3[t] = (z % 5) if st == 'a' else rng.choice([0, 0, 1])
        pal = rng.sample(range(5), rng.choice([1, 1, 2]))
        for t in range(18):
            if t not in d2: d2[t] = rng.choice(pal); d3[t] = 0
        r5 = [r5[t] + 5 * d2[t] + (25 * d3[t] if lev3 else 0) for t in range(18)]
        if st == 'c' and rng.random() < 0.7:
            # the six in six classes modulo 7, the rest in the seventh
            fr = list(range(7)); rng.shuffle(fr); zz = 0
            for z, t in enumerate(idx):
                if seq[z % 10] == 0 and zz < 6: r7[t] = fr[1 + zz]; zz += 1
                else: r7[t] = fr[0]
            for t in range(18):
                if t not in idx: r7[t] = fr[0] if rng.random() < 0.8 else r7[t]
    q5 = {'5005': 5, '385': 5, '455': 5, '1925': 25, '175': 25, '1225': 25, '875': 125, '9625': 125}[kind]
    mods = [q5, 49 if kind == '1225' else 7]
    res = [r5, [x + (7 * rng.choice([0, 0, 1]) if kind == '1225' else 0) for x in r7]]
    if kind in ('5005', '1925', '385', '9625'): mods.append(11); res.append(lay(rng, rng.choice(L11), 11, 18))
    if kind in ('5005', '455'): mods.append(13); res.append(lay(rng, rng.choice(L13), 13, 18))
    n = 1
    for q in mods: n *= q
    return n, [crt([res[z][t] for z in range(len(mods))], mods) for t in range(18)]

def main():
    seed = int(sys.argv[1]); count = int(sys.argv[2]); tmax = float(sys.argv[3])
    rng = random.Random(seed); t0 = time.time()
    k = 0; best = (0, None); bestnh = (0, None); bestexc = (0, None); fails = 0; nexc = 0; nh18 = 0; hist = {}
    first = True
    while k < count and time.time() - t0 < tmax:
        if first: n, A = 5005, AX[:]; first = False
        else: n, A = gen(rng)
        k += 1
        NA, EA, DA = nprime_exc(n, A)
        h = h18group(n, A); nh18 += h
        ok = len(NA) + len(EA) <= 544 and ((len(EA) == 0) if h else (len(NA) <= 484 and len(EA) <= 34))
        # R16a's Lemma U18 (II): a signing of Exc has a minimal divisor with the prime 11 or 13
        for eta in EA:
            D = DA[eta]; M = [d for d in D if not any(e != d and d % e == 0 for e in D)]
            if not any(d % 11 == 0 or d % 13 == 0 for d in M): ok = False
        if not ok:
            fails += 1; print('FAILURE', n, A, len(NA), len(EA), h, flush=True)
        if len(EA): nexc += 1
        tot = len(NA) + len(EA)
        if tot > best[0]: best = (tot, (n, A, len(NA), len(EA)))
        if not h and tot > bestnh[0]: bestnh = (tot, (n, A, len(NA), len(EA)))
        if len(EA) > bestexc[0]: bestexc = (len(EA), (n, A, len(NA), len(EA)))
        hist[n] = hist.get(n, 0) + 1
        if k == 1: print(f"R16a's A_X on Z_5005: |N'(A)| = {len(NA)}, |Exc(A)| = {len(EA)}", flush=True)
    print(f"seed {seed}: {k} multisets of eighteen elements (by modulus: {sorted(hist.items())}); one full group with sizes in H18: {nh18}; with Exc not empty: {nexc}; "
          f"largest |N'|+|Exc|: {best}; largest outside H18: {bestnh}; largest |Exc|: {bestexc}; failures: {fails}; {time.time()-t0:.0f}s", flush=True)

if __name__ == '__main__':
    main()
