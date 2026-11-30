"""R14a: tests of Fact E16 and Lemma U16 on multisets A of sixteen elements on moduli prime to 3 (exact, lib18.bad_at).
For every signing eta outside F0 (first sign +) and D(eta) = {d | n : eta bad at d}:
 ASSERT (Lemma U16): if D(eta) is not empty, one member of D(eta) divides all the others;
 ASSERT (Fact E16): the signings outside F0 bad at some d prime to 5 number at most 10 (all 2^16 signings), at most 8 of
   them at powers of 7 and at most 2 at no power of 7, and each has sum +-14 or +-4;
 ASSERT (Lemma U16 (I)): a signing outside F0 bad at a power of 5 is bad at no d prime to 5, and has sum +-10;
 ASSERT |N'| <= 136.
 u16f.py (after the referees' reports): ASSERT also that the least divisor has one of the six forms of Lemma U16+ (its primes are 5; 7; 5, 7;
 5, 11; 7, 11; or 5, 13), that at most 8 signings outside F0 are bad at some d prime to 5 (Fact E16 as changed), and that no multiset has
 signings with least divisor a power of 7 and signings with least divisor 11^a 7^m together.
mode 'tmpl': the multisets are made from the templates of tmpl16.py (structures of N_7x, N_11, N_13, E_5, N_5, N_7c), combined prime
by prime (the residues at each prime power from a template that has it, or from the block builder), with one or two
residues redrawn in a third of the cases.
usage: u16.py SEED SECONDS [blocks|tmpl]"""
import sys, time, random
import numpy as np
from collections import Counter
import lib18, tmpl16
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); MODE = sys.argv[3] if len(sys.argv) > 3 else 'blocks'
A16 = lib18.signs(16); SUM = A16.sum(axis=1, dtype=np.int64)
MODS = [5005, 385, 1925, 455, 715, 175, 35, 55, 65, 77, 91, 245, 875, 2275, 3575, 25025, 2695, 1225, 5, 25, 125, 7, 49]
def pp(n): return lib18.ppfac(n)
def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        m = n // q; x += r * m * pow(m, -1, q)
    return x % n
SIZES = [(16,), (10, 6), (10, 1, 1, 1, 1, 1, 1), (12, 4), (12, 1, 1, 1, 1), (11, 5), (9, 7), (8, 8), (10, 4, 2), (6, 10), (4, 12), (5, 5, 2, 2, 2), (4, 4, 4, 2, 2),
         (6, 4, 2, 2, 2), (8, 2, 2, 2, 2), (4, 2, 2, 2, 2, 2, 2), (2,) * 8, (4, 4, 2, 2, 2, 2), (7, 4, 5), (9, 4, 3), (6, 5, 5), (8, 3, 5), (6, 3, 3, 4), (7, 9), (5, 11), (3, 3, 10),
         (6, 1, 1, 1, 1, 1, 1, 4), (8, 1, 1, 1, 1, 1, 1, 2), (4, 3, 9), (6, 6, 4), (10, 2, 2, 2), (14, 2), (13, 3), (1,) * 16, (2, 2, 2, 2, 2, 6), (3, 3, 3, 3, 4), (5, 5, 6), (7, 7, 2)]
def build(n):
    """sixteen elements: random set partitions into blocks, one for each prime; a block is 'same' (one residue) or 'spread'
    (distinct residues, the first digit) at each prime; second digits (for p^2) spread inside a block or equal"""
    qs = [q for p, q in pp(n)]; ps = [p for p, q in pp(n)]
    base = list(range(16)); res = []
    blocks0 = None
    for p, q in zip(ps, qs):
        if blocks0 is None or rng.random() < 0.5:
            sz = rng.choice(SIZES); perm = base[:]; rng.shuffle(perm); blocks = []; k = 0
            for s in sz: blocks.append(perm[k:k + s]); k += s
            blocks0 = blocks
        else: blocks = blocks0
        r = [0] * 16; free = list(range(p)); rng.shuffle(free)
        mode = rng.random()
        for bi, bl in enumerate(blocks):
            how = rng.random()
            if how < 0.45 or len(bl) == 1: 
                d1 = free[bi % p]
                for b in bl: r[b] = d1
            elif how < 0.8:
                st = rng.randrange(p)
                for t, b in enumerate(bl): r[b] = (st + t) % p
            else:
                st = rng.randrange(p)
                for t, b in enumerate(bl): r[b] = (st + t // 2) % p
            if q > p:
                how2 = rng.random()
                for t, b in enumerate(bl):
                    if how2 < 0.4: d2 = 0
                    elif how2 < 0.8: d2 = t % p
                    else: d2 = (t // 2) % p
                    r[b] += p * d2 * (q // (p * p)) if q == p ** 3 and rng.random() < 0.5 else p * d2
                    r[b] %= q
        if rng.random() < 0.3:
            for _ in range(rng.randrange(1, 3)): r[rng.randrange(16)] = rng.randrange(q)
        res.append(r)
    return [crt([res[i][b] for i in range(len(qs))], qs) for b in range(16)]
def build_tmpl():
    t = tmpl16.draw(rng); qs = sorted(t)
    extra = [q for q in (5, 7, 11, 13) if all(x % q for x in qs) and rng.random() < 0.35]
    perm = list(range(16))
    res = [list(t[q]) for q in qs]
    for q in extra:
        t2 = tmpl16.draw(rng)
        if q in t2 and rng.random() < 0.7:
            if rng.random() < 0.3: rng.shuffle(perm)
            res.append([t2[q][perm[b]] for b in range(16)])
        else:
            sz = rng.choice(SIZES); pm = list(range(16)); rng.shuffle(pm); r = [0] * 16; k = 0
            for c, s_ in enumerate(sz):
                for b in pm[k:k + s_]: r[b] = c % q
                k += s_
            res.append(r)
    qs = qs + extra
    for q in (5, 7, 11, 13):                                  # u16f: an extra prime at which all sixteen are congruent, so that d*q is bad whenever d is
        if all(x % q for x in qs) and rng.random() < 0.3: qs.append(q); res.append([0] * 16)
    for i, q in enumerate(list(qs)):                          # u16f: lift a prime to its square: the structure at level 2, or random second digits
        if q in (5, 7, 11) and rng.random() < 0.2:
            if rng.random() < 0.6: res[i] = [q * x + 1 for x in res[i]]
            else: res[i] = [x + q * rng.randrange(q) for x in res[i]]
            qs[i] = q * q
    for i, q in enumerate(qs):
        u = rng.choice([x for x in range(1, q) if all(x % p for p in (5, 7, 11, 13) if q % p == 0)]); a = rng.randrange(q)
        if q in (25, 49, 121, 169) and rng.random() < 0.5: u = 1
        res[i] = [(u * x + a) % q for x in res[i]]
        if rng.random() < 0.3:
            for _ in range(rng.randrange(1, 3)): res[i][rng.randrange(16)] = rng.randrange(q)
    n = 1
    for q in qs: n *= q
    return n, [crt([res[i][b] for i in range(len(qs))], qs) for b in range(16)]
t0 = time.time(); cnt = 0; stats = Counter(); big = Counter(); maxE = 0; maxN = 0; multi = 0; kinds = Counter(); forms = Counter(); three = 0; three_at = Counter(); both = 0
while time.time() - t0 < secs:
    if MODE == 'tmpl': n, A = build_tmpl()
    else: n = rng.choice(MODS); A = build(n)
    divs = [d for d in lib18.divisors(n) if d > 1]
    bad = {d: lib18.bad_at(A, d, A16) for d in divs}
    F0 = SUM == 0
    anyb = np.zeros(len(A16), dtype=bool)
    for d in divs: anyb |= bad[d]
    idx = np.nonzero(anyb & ~F0)[0]; cnt += 1
    npr = 2 * len(idx); assert npr <= 136, (A, n, npr); maxN = max(maxN, npr)
    e15 = 0; e7 = 0; kind7 = False; kind11 = False
    for s in idx:
        D = [d for d in divs if bad[d][s]]
        least = [d for d in D if all(x % d == 0 for x in D)]
        assert len(least) == 1, ('no least divisor', A, n, int(s), D)
        if len(D) > 1: multi += 1
        kinds[least[0]] += 1
        L = least[0]; pr = tuple(p for p in (5, 7, 11, 13) if L % p == 0)
        assert pr in ((5,), (7,), (5, 7), (5, 11), (7, 11), (5, 13)), ('Lemma U16+: the form of the least divisor', A, n, int(s), D)
        forms[pr] += 1
        np3 = [d for d in D if sum(1 for p in (5, 7, 11, 13) if d % p == 0) >= 3]
        if np3:
            three += 1
            for d in np3: three_at[d] += 1
        if pr == (7,): kind7 = True
        if pr == (7, 11): kind11 = True
        p5 = [d for d in D if d % 5 != 0]
        pw5 = [d for d in D if d in (5, 25, 125)]
        if p5:
            e15 += 1; assert abs(int(SUM[s])) in (14, 4), ('sum', A, n, int(s), D, int(SUM[s]))
            if any(d in (7, 49) for d in D): e7 += 1
        if pw5:
            assert not p5, ('power of 5 and prime to 5', A, n, int(s), D); assert abs(int(SUM[s])) == 10, (A, n, int(s))
    assert 2 * e15 <= 8 and 2 * e7 <= 8 and 2 * (e15 - e7) <= 2, ('Fact E16 count', A, n, 2 * e15, 2 * e7)
    assert not (kind7 and kind11), ('Fact E16: the two kinds together', A, n)
    both += int(e7 > 0 and e15 - e7 > 0)
    maxE = max(maxE, 2 * e15); stats[n] += 1
    if npr: big[(n, npr)] += 1
print('seed %d mode %s: %d multisets of sixteen elements on moduli prime to 3, %.0f seconds; all assertions passed' % (seed, MODE, cnt, time.time() - t0))
print('largest |N\'| met: %d; largest number of signings outside F0 bad at some d prime to 5 met: %d; signings outside F0 with more than one bad divisor: %d' % (maxN, maxE, multi))
print('multisets with N\' not empty: %d; by modulus: %s' % (sum(big.values()), sorted(Counter(k[0] for k in big.elements()).items())))
print('least divisors of the signings of N\' (divisor: number of signings, half count): %s' % sorted(kinds.items()))
print('forms of the least divisor, by its primes (half counts of signings): %s' % sorted(forms.items()))
print('signings of N\' bad at some divisor with three or four primes (half count): %d; by such a divisor: %s' % (three, sorted(three_at.items())))
print('multisets with signings of both kinds of Fact E16 (asserted: none with least divisors 7^l and 11^a 7^m together; counted by bad at 7 or 49 and others): %d' % both)
print('moduli: %s' % sorted(stats.items()))
