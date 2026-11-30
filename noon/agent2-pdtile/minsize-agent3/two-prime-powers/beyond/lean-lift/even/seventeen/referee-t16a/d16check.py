# Referee, second look: the sentence of Remark D16' (1) that rests on Lemma N16: "N_11 beside N_5 needs a live level of 7".
# (1) the two reduced multisets that the remark names; (2) ALL multisets of sixteen elements of Z_55 with one of the three
# one-group structures of (a) at 5 and all eleven classes of 11 occupied (level 1 of 11 live; otherwise nothing is bad at 11
# or 55 that is not bad at 5 or 1), up to the order of the classes of 11: N_11 must be empty; (3) built multisets on Z_275,
# Z_605, Z_715 (no 7): the seventeen structures of (a) at the first or the second level of 5, level 1 of 11 live, exchanges.
import sys, time, random
import numpy as np
import rlib, rcheck

t0 = time.time()
B945 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]
for n in (135, 315):
    B = [b % n for b in B945]
    bad = rlib.badsets(B, n)
    allbad = np.zeros_like(bad[1]); N = np.zeros_like(bad[1])
    for d, mk in bad.items():
        allbad |= mk
        if d % 3: N |= mk
    print('the multiset of Z_945 reduced modulo %d: %d bad signings (beyond sum 0: %d; N\' = %d)' % (n, 2 * int(allbad.sum()), 2 * int((allbad & ~bad[1]).sum()), 2 * int((N & ~bad[1]).sum())))

res55 = [[rlib.crt((r, c), (5, 11)) for c in range(11)] for r in range(5)]
def columns(rem, left, mx):
    """multisets of `left` non-zero columns (non-increasing) with sum rem"""
    if left == 0:
        if not any(rem): yield []
        return
    tot = sum(rem)
    if tot < left: return
    cap = tot - (left - 1)
    def vecs(i, cur, s):
        if i == 5:
            if s: yield tuple(cur)
            return
        for x in range(min(rem[i], cap - s), -1, -1):
            yield from vecs(i + 1, cur + [x], s + x)
    for v in vecs(0, [], 0):
        if mx is not None and v > mx: continue
        yield from ([v] + rest for rest in columns(tuple(a - b for a, b in zip(rem, v)), left - 1, v))
total = hit = fails = 0
for rows in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)):
    cnt = n11 = 0
    for cols in columns(rows, 11, None):
        B = [res55[r][c] for c in range(11) for r in range(5) for _ in range(cols[c][r])]
        f, fo, fr, info = rcheck.analyse(B, 55)
        cnt += 1
        if info['N11'] or info['Np'] != info['N5']:
            n11 += 1
            print('N_11 or more beside N_5 on Z_55:', sorted(B), info['Np'], info['N5'], info['N11'], flush=True)
        if f or fo or fr:
            fails += 1; print('FAILURE', f, fo, fr, sorted(B), flush=True)
    total += cnt; hit += n11
    print('Z_55, classes %s of 5, all eleven classes of 11 occupied: %d multisets (up to the order of the classes of 11); with N\' other than N_5: %d' % (rows, cnt, n11), flush=True)
print('Z_55 together: %d multisets, %d with N\' other than N_5, %d with a failure of the checker; seconds %.0f' % (total, hit, fails, time.time() - t0))

secs = float(sys.argv[1]) if len(sys.argv) > 1 else 50
rng = random.Random(7)
t1 = time.time()
def comp11():
    sizes = [1] * 11
    for _ in range(5): sizes[rng.randrange(rng.choice([1, 2, 3, 11]))] += 1
    return sizes
A = list(rcheck.LIST_A)
count = with5 = n11with5 = n11any = fails = 0
seen = set()
while time.time() - t1 < secs:
    full, R = rng.choice(A)
    deep = not (len(full) == 1 and R == 0) or rng.random() < 0.4
    if deep:
        cls = list(range(5)); rng.shuffle(cls); r5 = []
        for t, sizes in enumerate(full):
            digs = list(range(5)); rng.shuffle(digs)
            for dg, s in zip(digs, sizes): r5 += [cls[t] + 5 * dg] * s
        if R: r5 += [cls[len(full)] + 5 * rng.randrange(5)] * R
        q5 = 25
    else:
        cls = list(range(5)); rng.shuffle(cls)
        r5 = [c for c, s in zip(cls, full[0]) for _ in range(s)]; q5 = 5
    r11 = [c for c, s in enumerate(comp11()) for _ in range(s)]
    mods = [q5, 11]
    comps = [r5, r11]
    if rng.random() < 0.3:
        mods.append(13); comps.append(rng.choice([[0] * 16, list(range(1, 13)) + [0] * 4, [rng.randrange(2) for _ in range(16)]]))
    for c in comps[1:]: rng.shuffle(c)
    n = 1
    for q in mods: n *= q
    for step in range(30):
        new = [list(c) for c in comps]
        if step:
            k = rng.randrange(len(mods)); i, j = rng.sample(range(16), 2)
            if new[k][i] == new[k][j]: continue
            new[k][i], new[k][j] = new[k][j], new[k][i]
        B = [rlib.crt([c[i] for c in new], mods) for i in range(16)]
        key = (n, tuple(sorted(B)))
        if key in seen: continue
        seen.add(key)
        f, fo, fr, info = rcheck.analyse(B, n)
        count += 1
        n11any += bool(info['N11'])
        if info['N5']:
            with5 += 1
            if info['N11']:
                n11with5 += 1; print('N_11 beside N_5 without 7: Z_%d %s' % (n, sorted(B)), flush=True)
        if f or fo or fr:
            fails += 1; print('FAILURE', f, fo, fr, 'Z_%d' % n, sorted(B), flush=True)
        if rng.random() < 0.5: comps = new
print('built, moduli 55, 275, 715, 3575 (prime to 7): %d different multisets, %d with N_5 not empty, of them with N_11 not empty: %d; with N_11 not empty at all: %d; with a failure of the checker: %d; seconds %.0f'
      % (count, with5, n11with5, n11any, fails, time.time() - t1))
print('false positives of the modular filter:', rlib.FALSEPOS[0])
