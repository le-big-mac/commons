"""Role R8: exact counts on structured families with the first split (8,6,4).
On Z_(3m), m prime to 3, with the classes X = 0, Y = 1, Z = 2 modulo 3: III is empty, E has 7056 signings, and
Bad outside F_0 = E + |S' u N'|; what the family varies is the residues modulo m of the three classes.  The count
|S' u N'| is what Lemma E864 bounds by 680 (as |S'| + |N'|).
mode 'heavy' : m = 5 or 35 or 175; the residues modulo 5 by one of the five heavy structures s, dealt to the classes
               by a vector triple (kX, kY, kZ) with kX + kY + kZ = s (random, or 'targeted': s - kY a permutation of
               (4,2,2,2,2) and s - kZ a permutation of (4,4,2,2,2) or (6,2,2,2,2)); the residues modulo 7 by a
               structure of 7 dealt at random or pair by pair, or none.
mode 'climb' : hill climbing / annealing on |S' u N'| from such starts, moves on one component of one element.
usage: fam864.py MODE SEED SECONDS [m]"""
import sys, random, time
import numpy as np
from collections import Counter
import lib18, r8lib

mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed); t0 = time.time()
HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]
P7 = [(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2), (8, 2, 2, 2, 2, 2), None]
SIZES = (8, 6, 4)

def deal(s, targeted):
    """a triple of vectors (kX, kY, kZ), kX + kY + kZ = s, with 8, 6, 4 elements"""
    for _ in range(2000):
        if targeted:
            perm = list(range(5)); rng.shuffle(perm)
            cands = [(4, 2, 2, 2, 2)]
            c = list(rng.choice(cands)); rng.shuffle(c); kY = tuple(s[t] - c[t] for t in range(5))
            c2 = list(rng.choice([(4, 4, 2, 2, 2), (6, 2, 2, 2, 2)])); rng.shuffle(c2); kZ = tuple(s[t] - c2[t] for t in range(5))
            kX = tuple(s[t] - kY[t] - kZ[t] for t in range(5))
            if min(kX + kY + kZ) >= 0 and sum(kY) == 6 and sum(kZ) == 4: return kX, kY, kZ
        else:
            pool = [t for t in range(5) for _ in range(s[t])]
            if rng.random() < 0.6:
                pairs = [pool[i:i + 2] for i in range(0, 18, 2)]; rng.shuffle(pairs); pool = [x for p in pairs for x in p]
            else: rng.shuffle(pool)
            ks = []
            pos = 0
            for sz in SIZES:
                c = Counter(pool[pos:pos + sz]); ks.append(tuple(c[t] for t in range(5))); pos += sz
            return tuple(ks)
    return None

def residues7(p7, bypairs):
    if p7 is None: return [0] * 18
    pool = [t for t in range(len(p7)) for _ in range(p7[t])]
    pool += [rng.randrange(7) for _ in range(18 - len(pool))]
    if bypairs:
        pairs = [pool[i:i + 2] for i in range(0, 18, 2)]; rng.shuffle(pairs); pool = [x for p in pairs for x in p]
    else: rng.shuffle(pool)
    return pool

def make(ks, r7, m, r25=None):
    """B on Z_(3m): class c (0, 1, 2) gets the residues modulo 5 of ks[c]; r7[k] the residue modulo 7 of element k"""
    B = []; k = 0
    for c in range(3):
        for t in range(5):
            for _ in range(ks[c][t]):
                mods = [3, 5]; parts = [c, t]
                if m % 25 == 0: mods = [3, 25]; parts = [c, t + 5 * (r25[k] if r25 else 0)]
                if m % 7 == 0: mods.append(7); parts.append(r7[k])
                B.append(r8lib.crt(parts, mods)); k += 1
    return B

best = {}; cnt = Counter(); vals = {}
def note(key, out, B, n, extra=''):
    cnt[key] += 1
    v = (out['SN'], out['S'], out['N'])
    vals.setdefault(key, Counter())[v] += 1
    if key not in best or v > best[key][0]:
        best[key] = (v, n, sorted(B), extra)

if mode == 'heavy':
    m = int(sys.argv[4]) if len(sys.argv) > 4 else 35
    it = 0
    while time.time() - t0 < secs:
        s = HEAVY[it % 5]; it += 1
        targeted = rng.random() < 0.6
        ks = deal(s, targeted)
        if ks is None: continue
        p7 = rng.choice(P7) if m % 7 == 0 else None
        r7 = residues7(p7, rng.random() < 0.6)
        r25 = [rng.randrange(5) if rng.random() < 0.5 else 0 for _ in range(18)] if m % 25 == 0 else None
        B = make(ks, r7, m, r25); n = 3 * m
        out = r8lib.pieces(B, n)
        assert out['split'] == (8, 6, 4) and out['E'] == 7056 and out['III'] == 0 and out['LOWBAD'] == 0, (B, n, out)
        assert out['BAD'] == 7056 + out['SN'], (B, n, out)
        note(s, out, B, n, 'k = %s, 7: %s' % (ks, p7))
    print('mode heavy, seed %d, m = %d, %d seconds: multisets by structure of 5, with the largest |S\' u N\'| met (as |S\' u N\'|, |S\'|, |N\'|):' % (seed, m, secs))
    for s in HEAVY:
        if s in best:
            v, n, B, extra = best[s]
            top = sorted(vals[s].items(), reverse=True)[:6]
            print('  %s: %d multisets; best %s on Z_%d %s; %s' % (s, cnt[s], v, n, B, extra))
            print('      largest values with their numbers of multisets:', top)
    alls = max(v[0] for v, *_ in best.values())
    print('largest |S\' u N\'| met: %d (Lemma E864 claims |S\'| + |N\'| <= 680)' % alls)

if mode == 'climb':
    m = int(sys.argv[4]) if len(sys.argv) > 4 else 35
    n = 3 * m
    pp = [q for p, q in lib18.ppfac(m)]
    def val(R):
        B = [r8lib.crt([c] + list(r), [3] + pp) for c, r in R]
        out = r8lib.pieces(B, n); return out, B
    starts = 0; allbest = (-1,)
    while time.time() - t0 < secs:
        starts += 1
        # start: random residues, or a heavy structure
        cls = [0] * 8 + [1] * 6 + [2] * 4
        if rng.random() < 0.5:
            R = [(c, tuple(rng.randrange(q) for q in pp)) for c in cls]
        else:
            s = rng.choice(HEAVY); ks = deal(s, rng.random() < 0.5)
            r5 = [t for c in range(3) for t in range(5) for _ in range(ks[c][t])]
            R = [(c, tuple((r5[k] if q % 5 == 0 else rng.randrange(q)) for q in pp)) for k, c in enumerate(cls)]
        out, B = val(R); cur = out['SN']; T = 6.0
        stall = 0
        while time.time() - t0 < secs and stall < 400:
            k = rng.randrange(18); j = rng.randrange(len(pp)); R2 = list(R)
            r = list(R[k][1])
            if rng.random() < 0.5: r[j] = rng.randrange(pp[j])
            else: r[j] = R[rng.randrange(18)][1][j]
            if tuple(r) == R[k][1]: continue
            R2[k] = (R[k][0], tuple(r))
            if rng.random() < 0.3:          # a second element gets the same component (pairs)
                k2 = rng.randrange(18); r2 = list(R2[k2][1]); r2[j] = r[j]; R2[k2] = (R2[k2][0], tuple(r2))
            o2, B2 = val(R2)
            if o2['SN'] >= cur or rng.random() < np.exp((o2['SN'] - cur) / T):
                if o2['SN'] > cur: stall = 0
                R, cur, out, B = R2, o2['SN'], o2, B2
            stall += 1; T = max(0.5, T * 0.995)
            v = (out['SN'], out['S'], out['N'])
            if v > allbest[:3]:
                allbest = v + (sorted(B),)
                print('%d s: start %d: |S\' u N\'| %d (|S\'| %d, |N\'| %d) on Z_%d %s  classes modulo 5: %s' % (time.time() - t0, starts, v[0], v[1], v[2], n, sorted(B), lib18.classes(B, 5) if m % 5 == 0 else ''), flush=True)
            assert out['E'] == 7056 and out['III'] == 0 and out['BAD'] == 7056 + out['SN']
    print('mode climb, seed %d, Z_%d, %d seconds, %d starts: largest |S\' u N\'| met %d (|S\'| %d, |N\'| %d): %s' % (seed, n, secs, starts, allbest[0], allbest[1], allbest[2], allbest[3]))
