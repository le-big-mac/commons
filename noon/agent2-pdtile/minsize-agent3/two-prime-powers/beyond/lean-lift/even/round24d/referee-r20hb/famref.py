"""Referee's random family: every heavy list and every placement of the two small pairs, on Z_93555 and on
Z_467775 (a second level of 5), the record's residues modulo 243, 7, 11 kept (pairs of C in a random order),
the residues modulo 5 (and 25) mine.  Each multiset is counted exactly by cntref.count and held against the
numbers of Theorem 1 (the bound for |S| of its placement, N24's number, the placement's total) or of Theorem 2.
usage: famref.py SEED HOWMANY_ROUNDS SECONDS"""
import sys, time, random
from math import comb, prod
import cntref
CP = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]; PP, PP2 = 45826, 65846
REC = 501954; TT = 335920
seed = int(sys.argv[1]); rounds = int(sys.argv[2]); limit = float(sys.argv[3])
rng = random.Random(seed)

def C(r, w):
    if r < 0 or (r + w) % 2 or abs(w) > r: return 0
    return comb(r, (r + w) // 2)
def pfive(s): return sum(prod(C(t, w) for t in s) for w in range(-24, 25) if w != 0)
def Q(s, a): return sum(prod(C(s[t], w) for t in range(5) if t != a) * C(s[a] - 4, w + tau) for w in range(-24, 25) if w != 0 for tau in (2, -2))
U22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234,
       (8,8,2,2,2): 6786, (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7128}
N24 = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936,
       (12,4,4,2,2): 28552, (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984, (8,6,6,2,2): 27256,
       (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (10,8,2,2,2): 26696}
LISTS = list(N24)

def crt(res, mods):
    x, m = 0, 1
    for r, q in zip(res, mods):
        t = ((r - x) * pow(m, -1, q)) % q; x += m * t; m *= q
    return x % m

def variants(s):
    out = []
    idx = list(range(5))
    if 4 in s: a = s.index(4); out.append(('pi1', a, [a, a], [a, a]))
    for size in sorted(set(s)):
        if size >= 6: a = s.index(size); out.append(('pi2', a, [a, a], [a, a]))
    a, b = rng.sample(idx, 2); out.append(('pi3 two classes', None, [a, a], [b, b]))
    if 2 in s:
        a = s.index(2); b = rng.choice([c for c in idx if c != a]); out.append(('pi3 P a whole class of two', None, [a, a], [b, b]))
    fours = [c for c in idx if s[c] == 4]
    if fours:
        a = fours[0]; b = rng.choice([c for c in idx if c != a]); out.append(('pi3 P inside a class of four, P2 elsewhere', None, [a, a], [b, b]))
    a, b = rng.sample(idx, 2); c = rng.choice(idx)
    out.append(('pi3 P split, P2 inside a class', None, [a, b], [c, c]))
    a, b, c = rng.sample(idx, 3); out.append(('pi3 both split, one class in common', None, [a, b], [a, c]))
    a, b, c, d = rng.sample(idx, 4); out.append(('pi3 both split, four classes', None, [a, b], [c, d]))
    a, b = rng.sample(idx, 2); out.append(('pi4', None, [a, b], [a, b]))
    a, b = rng.sample(idx, 2); out.append(('pi4', None, [a, b], [b, a]))
    return out

def lift25(r5s, mode):
    """residues modulo 25 above the residues modulo 5: by class, 'even' spreads a class over the five lifts"""
    out = [None] * len(r5s)
    for c in range(5):
        ix = [k for k in range(len(r5s)) if r5s[k] == c]
        m = mode if mode != 'mix' else rng.choice(['same', 'even', 'pairs', 'rand'])
        if m == 'same': ts = [0] * len(ix)
        elif m == 'even': ts = [k % 5 for k in range(len(ix))]
        elif m == 'pairs': ts = [(k // 2) % 5 for k in range(len(ix))]
        else: ts = [rng.randrange(5) for _ in ix]
        for k, t in zip(ix, ts): out[k] = c + 5 * t
    return out

def build(s, pres, p2res, n, mode):
    counts = list(s)
    for c in pres + p2res: counts[c] -= 1
    if min(counts) < 0: return None
    odd = [c for c in range(5) if counts[c] % 2]
    cres = []
    for c in range(5): cres += [c] * (counts[c] - counts[c] % 2)
    cres += odd
    assert len(cres) == 20
    order = list(range(10)); rng.shuffle(order)
    r5 = cres + pres + p2res
    if n % 25 == 0: r = lift25(r5, mode); q = 25
    else: r = r5; q = 5
    base = [CP[order[k // 2]] for k in range(20)] + [PP, PP] + [PP2, PP2]
    B = [crt([b % 243, x, b % 7, b % 11], [243, q, 7, 11]) for b, x in zip(base, r)]
    return B[:20], B[20:22], B[22:]

done = 0; nf = 0; t0 = time.time(); big = {}; kinds = {}
for rnd in range(rounds):
    for n in (93555, 467775):
        for s in LISTS:
            for (pl, a, pres, p2res) in variants(s):
                if time.time() - t0 > limit: break
                mode = rng.choice(['same', 'even', 'pairs', 'rand', 'mix'])
                bb = build(s, list(pres), list(p2res), n, mode)
                if bb is None: continue
                Cl, P, P2 = bb
                key = pl[:3]
                if key == 'pi1': t = list(s); t[a] -= 2; S = U22[tuple(sorted(t, reverse=True))]
                elif key == 'pi2': t = list(s); t[a] -= 2; A = tuple(sorted(t, reverse=True)); S = Q(s, a) + U22[A] - pfive(A)
                elif key == 'pi3': S = 514
                else: S = 5174
                z = 32428
                if key == 'pi1' and s == (8,4,4,4,4): z = 31892
                if key == 'pi1' and s == (10,4,4,4,2): z = 32178
                if key == 'pi1' and s == (6,6,4,4,4): z = 31848      # case (alpha): not this text; held against 501954
                exp = {'list': list(s), 'S<=': S, 'N<=': N24[s], 'out<=': TT + 4 * z + S + N24[s]}
                assert exp['out<='] <= REC
                if key == 'pi4': exp['NA<='] = 4614
                name = '%s %s P %s P2 %s lifts %s' % (s, pl, pres, p2res, mode if n % 25 == 0 else '-')
                res, fails = cntref.count(name, n, Cl, P, P2, exp)
                done += 1; nf += len(fails) > 0
                kk = (s, key); kinds[kk] = kinds.get(kk, 0) + 1
                if res['S'] > big.get(kk, (-1,))[0]: big[kk] = (res['S'], S, res['out'], exp['out<='], res['W'], res['Np'], n)
# not heavy: a heavy build with elements of C moved to other classes modulo 5
nh = 0
for rnd in range(rounds * 12):
    if time.time() - t0 > limit: break
    n = rng.choice([93555, 467775]); s = rng.choice(LISTS)
    pl, a, pres, p2res = rng.choice(variants(s))
    bb = build(s, list(pres), list(p2res), n, rng.choice(['same', 'even', 'pairs', 'rand', 'mix']))
    if bb is None: continue
    Cl, P, P2 = bb
    q = 25 if n % 25 == 0 else 5
    for _ in range(rng.choice([1, 2, 2])):
        k = rng.randrange(20); x = Cl[k]; r = (x % 5 + rng.randrange(1, 5)) % 5
        Cl[k] = crt([x % 243, (r + 5 * rng.randrange(5)) % q if q == 25 else r, x % 7, x % 11], [243, q, 7, 11])
    i5, l5 = cntref.classes5(Cl + P + P2, n)
    if len(l5) == 5 and all(v % 2 == 0 for v in l5): continue
    res, fails = cntref.count('not heavy (from %s %s)' % (s, pl), n, Cl, P, P2, {'S<=': 8206, 'N<=': 17440, 'out<=': 493054})
    done += 1; nh += 1; nf += len(fails) > 0
print('SUMMARY multisets counted: %d (not heavy: %d); with a failed clause: %d; %d s' % (done, nh, nf, time.time() - t0))
for kk in sorted(big): print('SUMMARY %s %s: %d multisets; largest |S| %d (bound %d), there outside sum 0 %d (bound %d), W %d, N\' %d, Z_%d' % ((kk[0], kk[1], kinds[kk]) + big[kk]))
