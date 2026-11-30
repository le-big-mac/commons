# runrow.py MODE SEED SECONDS -- builds multisets of eighteen elements with first split (14,2,2) and checks every
# statement of the referee's part on each (rowt.analyze).  MODE build: structured random multisets; MODE walk:
# neighbours of the named multisets and of the best met, by a random walk that climbs one of several objectives.
import sys, time, random
import numpy as np
from rc import *
from rowt import analyze, T14

mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
t0 = time.time()

PARTS14 = [p for p in T14 if len(p) >= 2]


def randpart(size):
    if size <= 1:
        return (size,)
    k = rng.choice([2, 3, 3]) if size >= 3 else 2
    while True:
        cuts = sorted(rng.sample(range(1, size), k - 1))
        p = [b - a for a, b in zip([0] + cuts, cuts + [size])]
        return tuple(sorted(p, reverse=True))


def choose_part(size):
    r = rng.random()
    if size == 14:
        return (10, 2, 2) if r < 0.3 else rng.choice(PARTS14 + [(9, 5), (6, 6, 2), (6, 4, 4), (8, 4, 2), (7, 7), (11, 3), (8, 3, 3), (7, 4, 3), (5, 5, 4)] * 3)
    if size != 10 and size >= 3 and rng.random() < 0.6:
        # three parts of one parity (a class can be bad at a power of 3 only with equal sums of its subclasses)
        lo = 1 if size % 2 else 2
        if size >= 3 * lo:
            while True:
                a = rng.randrange(lo, size, 2)
                b = rng.randrange(lo, size, 2)
                c = size - a - b
                if c >= lo:
                    return tuple(sorted((a, b, c), reverse=True))
    if size == 10 and r < 0.55:
        return (6, 2, 2)
    if size == 10 and r < 0.7:
        return rng.choice([(4, 4, 2), (7, 3), (4, 3, 3), (8, 2), (5, 5), (8, 1, 1), (6, 4)])
    if size == 6 and r < 0.5:
        return (2, 2, 2)
    if size == 6 and r < 0.75:
        return rng.choice([(4, 2), (3, 3), (4, 1, 1)])
    if size == 4 and r < 0.6:
        return (2, 2)
    return randpart(size)


def sub3(size, depth, pstay):
    """residues modulo 3^depth of `size` elements, a random 3-tree."""
    if size == 0:
        return []
    if depth == 0:
        return [0] * size
    if size == 1:
        return [rng.randrange(3 ** depth)]
    if size == 2:
        if rng.random() < 0.85:
            x = rng.randrange(3 ** depth)
            return [x, x]
        return [rng.randrange(3 ** depth) for _ in range(2)]
    if rng.random() < pstay:
        t = rng.randrange(3)
        return [t + 3 * y for y in sub3(size, depth - 1, pstay)]
    part = choose_part(size)
    digs = rng.sample(range(3), len(part))
    out = []
    for dg, s in zip(digs, part):
        out += [dg + 3 * y for y in sub3(s, depth - 1, pstay)]
    return out


def build3(k, j0):
    u = rng.randrange(3 ** (j0 - 1))
    a, b, c = rng.sample(range(3), 3)
    up = 3 ** (k - j0)
    res = []
    pst = rng.choice([0.0, 0.0, 0.25, 0.5])
    for dg, s in ((a, 14), (b, 2), (c, 2)):
        for y in sub3(s, k - j0, pst if s == 14 else 0.0):
            res.append(u + 3 ** (j0 - 1) * (dg + 3 * y))
    return res


PAT = {5: [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2), (5, 5, 2, 2, 2, 2),
           (4, 4, 4, 4, 2), (4, 4, 4, 3, 3), (5, 5, 4, 2, 2), (6, 5, 3, 2, 2), (4, 4, 4, 4, 1, 1), (18,), (16, 2), (14, 4)],
       7: [(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (3, 3, 3, 3, 2, 2, 2), (4, 3, 3, 2, 2, 2, 2), (18,), (16, 2),
           (4, 2, 2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 2, 4), (12, 1, 1, 1, 1, 1, 1)],
       11: [(8, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (6, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1), (18,), (16, 2), (4, 4, 2, 1, 1, 1, 1, 1, 1, 1, 1),
            (2, 2, 2, 2, 2, 2, 2, 2, 2)],
       13: [(6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (4, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (18,), (16, 2),
            (2, 2, 2, 2, 2, 2, 2, 2, 2)]}


def crt_all(res, mods):
    n = 1
    for q in mods:
        n *= q
    out = []
    for i in range(len(res[0])):
        x = 0
        for r, q in zip(res, mods):
            M = n // q
            x = (x + r[i] * M * pow(M, -1, q)) % n
        out.append(x)
    return n, out


def build():
    k = rng.choice([2, 3, 3, 4, 4, 5])
    j0 = rng.choice([1, 1, 2, 3])
    if j0 > k:
        j0 = k
    if j0 == k and rng.random() < 0.9:
        j0 = max(1, k - rng.choice([1, 1, 2]))
    qs = rng.choice([[5], [5, 7], [5, 7], [5, 7], [25], [25, 7], [5, 49], [5, 11], [5, 13], [7], [5, 7, 11], [5, 7, 13],
                     [7, 11], [5, 7], [5]])
    if k >= 5 and len(qs) > 2:
        qs = qs[:2]
    r3 = build3(k, j0)
    # atoms
    grp = {}
    for i, r in enumerate(r3):
        grp.setdefault(r, []).append(i)
    atoms = []
    pairs = rng.random() < 0.7
    for g in grp.values():
        if pairs:
            for a in range(0, len(g), 2):
                atoms.append(g[a:a + 2])
        else:
            atoms += [[i] for i in g]
    res = [r3]
    for q in qs:
        p = min(factor(q))
        rr = [0] * 18
        if rng.random() < 0.8:
            pat = list(rng.choice(PAT[p]))
        else:
            pat = None
        rng.shuffle(atoms)
        classes = rng.sample(range(p), min(p, len(pat))) if pat else None
        fill = [0] * (len(classes) if pat else 0)
        hi = {}
        for at in atoms:
            if pat:
                # the first class with room; if none, a random class
                c = None
                for t in range(len(classes)):
                    if fill[t] + len(at) <= pat[t]:
                        c = t
                        break
                if c is None:
                    c = rng.randrange(len(classes))
                fill[c] += len(at)
                d0 = classes[c]
            else:
                d0 = rng.randrange(p)
            if q > p:
                if d0 not in hi:
                    hi[d0] = (rng.random() < 0.6, rng.randrange(q // p))
                same, h = hi[d0]
                x = d0 + p * (h if same else rng.randrange(q // p))
            else:
                x = d0
            for i in at:
                rr[i] = x
        if rng.random() < 0.15:
            at = rng.choice(atoms)
            x = rng.randrange(q)
            for i in at:
                rr[i] = x
        res.append(rr)
    n, B = crt_all(res, [3 ** k] + qs)
    return n, B


def mutate(n, B):
    f = factor(n)
    B = list(B)
    p = rng.choice(list(f))
    q = p ** f[p]
    i = rng.randrange(18)
    who = [t for t in range(18) if B[t] == B[i]] if rng.random() < 0.7 else [i]
    M = n // q
    if p == 3 and rng.random() < 0.8:
        # change a high 3-digit only
        lev = rng.randrange(1, f[p])
        delta = rng.randrange(1, 3) * 3 ** lev
    else:
        delta = rng.randrange(1, q)
    for t in who:
        r = (B[t] % q + delta) % q
        B[t] = (B[t] + (r - B[t] % q) * M * pow(M, -1, q)) % n
    return B


NAMED = [(2835, [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]),
         (8505, [7, 7, 77, 77, 171, 171, 3285, 3285, 3546, 3546, 4185, 4185, 5922, 5922, 6273, 6273, 7299, 7299]),
         (945, [54, 54, 168, 168, 219, 219, 381, 381, 465, 465, 482, 482, 585, 585, 603, 603, 622, 622]),
         (2835, [27, 27, 297, 297, 568, 568, 576, 576, 1134, 1134, 1800, 1800, 1866, 1866, 2513, 2513, 2679, 2679]),
         (405, [49, 49, 108, 108, 117, 117, 134, 134, 147, 147, 306, 306, 333, 333, 375, 375, 396, 396]),
         (2835, [7, 7, 77, 77, 291, 291, 381, 381, 894, 894, 1407, 1407, 1443, 1443, 1500, 1500, 2610, 2610])]

count = 0
bykind = {}
maxima = {}
maxXW = {}
maxIIC = {}
maxIIIC = {}
failures = []
best = {}
eqW = 0
eqWm = {}
s1noninj = 0
casemax = {'Y1': 0, 'Y2': 0, 'Y3': 0, 'Y2=mQ>0': 0}


def note(n, B, out):
    global count, eqW, s1noninj
    rec, fails = out
    count += 1
    key = (rec['splitC'], rec['j0'], rec['j1'])
    bykind[key] = bykind.get(key, 0) + 1
    for kx, v in rec.items():
        if isinstance(v, int) and (kx not in maxima or v > maxima[kx]):
            maxima[kx] = v
    sc = rec['splitC']
    maxXW[sc] = max(maxXW.get(sc, 0), rec['XW'])
    maxIIC[sc] = max(maxIIC.get(sc, 0), rec['IIC'])
    maxIIIC[sc] = max(maxIIIC.get(sc, 0), rec['IIIC'])
    if not (rec['S1injA'] and rec['S1injA2']):
        s1noninj += 1
    if sc == (10, 2, 2):
        if rec['W'] == 4 * (572 + rec['mQ']):
            eqW += 1
            eqWm[rec['mQ']] = eqWm.get(rec['mQ'], 0) + 1
        for kx in ('Y1', 'Y2', 'Y3'):
            casemax[kx] = max(casemax[kx], rec[kx])
        if rec['Y2'] == rec['mQ'] > 0:
            casemax['Y2=mQ>0'] += 1
    for kx in ('BAD', 'W', 'S', 'XW', 'W1', 'S1', 'NP'):
        if kx not in best or rec[kx] > best[kx][0]:
            best[kx] = (rec[kx], n, list(B), {a: b for a, b in rec.items()})
    if fails:
        failures.append((n, list(B), fails, rec))
        print('FAILURE', n, B, fails, rec, flush=True)


if mode == 'build':
    while time.time() - t0 < secs:
        n, B = build()
        out = analyze(B, n)
        if out is None:
            continue
        note(n, B, out)
elif mode == 'tmpl':
    # templates with 11 and 13: A = C u P is one full group (4,1^12) of 13 with (12,1,1,1,1) of 5, or (6,1^10) of 11 with
    # (1^7) of 7 for the six and a single element; P = one single element and one element of the large subclass;
    # P' congruent to P element by element modulo the part prime to 3 (so that signings of S exist); then perturbed.
    nS = {}
    while time.time() - t0 < secs:
        kind = rng.choice([13, 11, 11])
        k = rng.choice([1, 2, 2, 3])
        j0 = rng.choice([1, 1, 2])
        if j0 > k:
            j0 = k
        r3 = build3(k, j0)
        C = list(range(14))
        rng.shuffle(C)
        if kind == 13:
            Tc, sing = C[:3] + [15], C[3:] + [14]
            cl = rng.sample(range(13), 13)
            ra = [0] * 18
            for i in Tc:
                ra[i] = cl[0]
            for t, i in enumerate(sing):
                ra[i] = cl[1 + t]
            z = rng.randrange(5)
            oth = [c for c in range(5) if c != z]
            rb = [z] * 18
            for t, i in enumerate(Tc):
                rb[i] = oth[t]
            mods = [13, 5]
        else:
            Tc, sing = C[:5] + [15], C[5:] + [14]
            cl = rng.sample(range(11), 11)
            ra = [0] * 18
            for i in Tc:
                ra[i] = cl[0]
            for t, i in enumerate(sing):
                ra[i] = cl[1 + t]
            z = rng.randrange(7)
            oth = [c for c in range(7) if c != z]
            rb = [z] * 18
            for t, i in enumerate(Tc):
                rb[i] = oth[t]
            mods = [11, 7]
        res = [ra, rb]
        if rng.random() < 0.3:
            q = 5 if kind == 11 else 7
            y = rng.randrange(q)
            res.append([y if rng.random() < 0.85 else rng.randrange(q) for _ in range(18)])
            mods.append(q)
        for r in res:
            r[16], r[17] = (r[14], r[15]) if rng.random() < 0.85 else (r[15], r[14])
        if rng.random() < 0.3:
            t = rng.randrange(len(res))
            res[t][rng.randrange(18)] = rng.randrange(mods[t])
        n, B = crt_all([r3] + res, [3 ** k] + mods)
        out = analyze(B, n)
        if out is None:
            continue
        note(n, B, out)
        key = (kind, out[0]['S'] > 0, out[0]['S1'] > out[0]['S'])
        nS[key] = nS.get(key, 0) + 1
    print('templates: (prime, S not empty, S\' larger than S): multisets', sorted(nS.items()))
elif mode == 'v3':
    # second look: moduli with 27 exactly dividing them (and 81 for comparison): climb Bad \ F_0 from the named
    # multisets taken modulo 945 and from built ones; the largest count by the 3-part of the modulus and by the 3-tree
    best3 = {}
    walk = 0
    starts = [(945, NAMED[2][1]), (945, [b % 945 for b in NAMED[0][1]]), (945, [b % 945 for b in NAMED[3][1]]), (2835, NAMED[0][1])]
    while time.time() - t0 < secs:
        if walk % 3 == 2:
            n, B = build()
            if v3(n) != 3:
                continue
        else:
            n, B = starts[(walk // 3) % len(starts)] if walk % 3 == 0 else starts[rng.randrange(3)]
        walk += 1
        out = analyze(B, n)
        if out is None:
            continue
        cur = -1
        stall = 0
        while stall < 40 and time.time() - t0 < secs:
            if out is not None:
                note(n, B, out)
                r = out[0]
                tree = (r['splitC'], r.get('split10'))
                key = (v3(n), 'tree (14,2,2),(10,2,2),(6,2,2)' if tree == ((10, 2, 2), (6, 2, 2)) else 'another 3-tree')
                best3[key] = max(best3.get(key, 0), r['BAD'])
                if r['BAD'] > cur:
                    cur, keepB, stall = r['BAD'], list(B), 0
                elif r['BAD'] == cur and rng.random() < 0.5:
                    keepB = list(B)
                    stall += 1
                else:
                    stall += 1
            else:
                stall += 1
            B = mutate(n, keepB)
            out = analyze(B, n)
    print('largest Bad \\ F_0 met by (exponent of 3 in the modulus, 3-tree):', sorted(best3.items()))
elif mode == 'climb':
    # for the 3-splits of C other than (10,2,2): build until W is not empty, then climb |W| by neighbours
    while time.time() - t0 < secs:
        n, B = build()
        out = analyze(B, n)
        if out is None:
            continue
        note(n, B, out)
        if out[0]['splitC'] == (10, 2, 2) or out[0]['W'] == 0:
            continue
        sc = out[0]['splitC']
        cur = out[0]['W']
        stall = 0
        while stall < 30 and time.time() - t0 < secs:
            B2 = mutate(n, B)
            out2 = analyze(B2, n)
            if out2 is None or out2[0]['splitC'] != sc:
                stall += 1
                if out2 is not None:
                    note(n, B2, out2)
                continue
            note(n, B2, out2)
            v = out2[0]['W']
            if v > cur:
                B, cur, stall = B2, v, 0
            elif v == cur and rng.random() < 0.5:
                B = B2
                stall += 1
            else:
                stall += 1
else:
    objs = ['BAD', 'W', 'S', 'XW', 'W1', 'S1', 'BAD']
    walk = 0
    while time.time() - t0 < secs:
        n, B = NAMED[walk % len(NAMED)]
        if walk % 5 == 4:
            # the named multiset on a larger modulus: one more prime factor (every element keeps its residue modulo n)
            extra = rng.choice([11, 13, 3, 5, 7])
            if n * extra <= 45000:
                if n % extra:
                    r = rng.randrange(extra)
                    B = [(b * extra * pow(extra, -1, n) + r * n * pow(n, -1, extra)) % (n * extra) for b in B]
                n = n * extra
        obj = objs[walk % len(objs)]
        walk += 1
        out = analyze(B, n)
        if out is None:
            continue
        note(n, B, out)
        cur = out[0][obj]
        stall = 0
        while stall < 40 and time.time() - t0 < secs:
            B2 = mutate(n, B)
            if rng.random() < 0.3:
                B2 = mutate(n, B2)
            out2 = analyze(B2, n)
            if out2 is None:
                stall += 1
                continue
            note(n, B2, out2)
            v = out2[0][obj]
            if v > cur or (v == cur and rng.random() < 0.5) or (v >= cur - 8 and rng.random() < 0.05):
                if v > cur:
                    stall = 0
                else:
                    stall += 1
                B, cur = B2, v
            else:
                stall += 1

print('mode %s seed %d: %d multisets with first split (14,2,2), %d seconds; failures: %d; false positives of the screen: %d'
      % (mode, seed, count, time.time() - t0, len(failures), FALSEPOS[0]))
print('by (3-split of C, j0, j1):', sorted(bykind.items(), key=lambda t: str(t)))
print('largest values met:', maxima)
print('largest X_W by 3-split of C:', sorted(maxXW.items(), key=lambda t: -t[1]))
print('largest |II(C) \\ F0| by 3-split of C:', sorted(maxIIC.items(), key=lambda t: -t[1]))
print('largest |III(C) \\ F0| by 3-split of C:', sorted(maxIIIC.items(), key=lambda t: -t[1]))
print('C of 3-split (10,2,2): |W| = 4(572 + mQ) met in %d multisets, by mQ: %s; largest case sets: %s' % (eqW, eqWm, casemax))
print('multisets where eta or eta\' is NOT injective on S\' (it need not be):', s1noninj)
for kx, v in best.items():
    print('best', kx, v[0], v[1], v[2], v[3])
