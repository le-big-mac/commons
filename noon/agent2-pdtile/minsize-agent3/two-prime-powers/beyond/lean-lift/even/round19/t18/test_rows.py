"""T18: test of the table (Theorem A18) on multisets of eighteen elements with a prescribed 3-split.
Exact (lib18.bad_at).  For a multiset B on Z_n with split level j0 and classes modulo 3^j0, and every signing:
  F0 = sum 0;  N = bad at some e | n prime to 3;  II = bad at some d with v_3(d) = j0;  III = bad at some d with v_3(d) > j0;
  LOW = bad at some d with 0 < v_3(d) < j0.
ASSERTED for every multiset: LOW lies in N (Lemma T, first case); for two classes II lies in N; for three even classes
the signings of II outside F0 with three equal class sums number at most the column "equal sums" and the others (S')
at most the column "II other"; for a class of one element and for classes of mixed parity all of II is at most the
column "II other"; III outside F0 is at most the column III; N outside F0 is at most 544; Bad outside F0 is at most the row;
for the 3-split (6,6,6): E is exactly 7184, and under one full group of one of the five structures at a level of 5:
S' <= 8, 32, 66, 66, 66, N outside F0 <= 544, 512, 482, 480, 484, Bad outside F0 <= 8984 (Lemma E666).
usage: test_rows.py SEED PER_SPLIT [n1 n2 ...]      extra multisets: lines 'n:b1,...,b18' in the file extra_rows.txt"""
import sys, random, os
import numpy as np
import lib18, tables18
from collections import Counter
seed, PER = int(sys.argv[1]), int(sys.argv[2]); MODS = [int(x) for x in sys.argv[3:]] or [405, 945, 135, 315]
rng = random.Random(seed)
A = lib18.signs(18); SUM = A.sum(axis=1, dtype=np.int64)
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def split_level(B, n):
    j = 1
    while n % 3 ** j == 0:
        c = Counter(b % 3 ** j for b in B)
        if len(c) > 1: return j, c
        j += 1
    return None, None
def analyse(B, n):
    j0, cl = split_level(B, n)
    Nv = np.zeros(len(A), dtype=bool); II = Nv.copy(); III = Nv.copy(); LOW = Nv.copy()
    for d in lib18.divisors(n):
        b = lib18.bad_at(B, d, A); v = v3(d)
        if v == 0: Nv |= b
        elif j0 is None or v < j0: LOW |= b
        elif v == j0: II |= b
        else: III |= b
    return j0, cl, Nv, II, III, LOW
def check(B, n, want=None):
    j0, cl, Nv, II, III, LOW = analyse(B, n)
    assert not (LOW & ~Nv).any(), ('LOW not in N', B, n)
    F0 = SUM == 0
    if j0 is None: s = (18,)
    else: s = tuple(sorted(cl.values(), reverse=True))
    if want is not None: assert s == tuple(x for x in want if x), (s, want)
    e, ii, iii = tables18.row(s); row = tables18.ROW[s]
    out = dict(N=2 * int((Nv & ~F0).sum()), III=2 * int((III & ~F0).sum()), BAD=2 * int(((Nv | II | III | LOW) & ~F0).sum()))
    assert out['N'] <= tables18.NSTAR and out['III'] <= iii and out['BAD'] <= row, (B, n, s, out)
    if s == (15, 3): assert out['III'] <= tables18.L153B, (B, n, out)        # Lemma L153 (b): 5592 by the level
    if len(s) == 2: assert not (II & ~Nv).any(), ('II not in N for two classes', B, n)
    if len(s) == 3:
        if all(r % 2 == 0 for r in s):
            sums = [A[:, [k for k in range(18) if B[k] % 3 ** j0 == c]].sum(axis=1, dtype=np.int64) for c in cl]
            eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
            out['E'] = 2 * int((II & ~F0 & eq).sum()); out['S'] = 2 * int((II & ~F0 & ~eq).sum())
            assert out['E'] <= e and out['S'] <= ii, (B, n, s, out)
            if s == (6, 6, 6):
                assert out['E'] == 7184, (B, n, out)
                for i in (1, 2):                      # Lemma E666 (2) to (6): one full group of one of the five structures at a level of 5
                    if n % 5 ** i == 0 and len(set(b % 5 ** (i - 1) for b in B)) == 1:
                        g = tuple(sorted(Counter(b % 5 ** i for b in B).values(), reverse=True))
                        if g in tables18.E666S:
                            out['E666'] = g; assert out['S'] <= tables18.E666S[g] and out['N'] <= tables18.N18BIG[g] and out['BAD'] <= 8984, (B, n, out)
        else:
            out['IIall'] = 2 * int(II.sum()); assert out['IIall'] <= ii, (B, n, s, out)
    return s, out
def gen_class(size, n3, depth):
    """size residues modulo n3 (a power of 3), all in one class modulo 3^depth... built as a random 3-tree"""
    if size == 0: return []
    if 3 ** depth >= n3 or size == 1 or rng.random() < 0.25: return [0] * size
    parts = rng.choice(list(tables18.partitions(size, min(3, size))) + list(tables18.partitions(size, min(2, size))) + [(size,)])
    if rng.random() < 0.5 and size % 2 == 0 and size >= 4: parts = rng.choice([p for p in tables18.allparts(size) if len(p) <= 3 and all(x % 2 == 0 for x in p)])
    digs = rng.sample(range(3), len(parts)); out = []
    for p, dg in zip(parts, digs):
        out += [dg * 3 ** depth + x for x in gen_class(p, n3, depth + 1)]
    return out
P5 = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]; P5ALL = list(P5); P7 = [(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2)]
def build(split, n):
    n3 = 1
    while n % (3 * n3) == 0: n3 *= 3
    rest = n // n3; B3 = []
    for c, size in enumerate(split):
        if size: B3 += [c + 3 * x for x in gen_class(size, n3 // 3, 0)]
    mode = rng.random(); other = [rng.randrange(rest) for _ in range(18)]
    if mode < 0.6:
        # residues at 5 and 7 by good patterns, placed pair by pair when the elements come in pairs
        comp = {}
        for p, pats in ((5, P5), (7, P7)):
            if rest % p == 0:
                pat = rng.choice(pats); r = [k for k, sz in enumerate(pat) for _ in range(sz)]
                if rng.random() < 0.5:
                    pairs = [r[i:i + 2] for i in range(0, 18, 2)]; rng.shuffle(pairs); r = [x for pr in pairs for x in pr]
                else: rng.shuffle(r)
                comp[p] = r
        other = []
        for k in range(18):
            x = 0
            for p in comp:
                u = (rest // p) * pow(rest // p, -1, p) % rest; x = (x + u * comp[p][k]) % rest
            other.append(x)
    if mode > 0.85: other = [0] * 18
    order = sorted(range(18), key=lambda k: B3[k]) if rng.random() < 0.7 else list(range(18))
    B = [0] * 18; u3 = rest * pow(rest, -1, n3) % n if n3 > 1 else 0; ur = n3 * pow(n3, -1, rest) % n if rest > 1 else 0
    for pos, k in enumerate(order): B[k] = (u3 * B3[k] + ur * other[pos]) % n
    return B
best = {}; cnt = Counter(); more = Counter()
for s in tables18.SPLITS:
    for it in range(PER):
        n = rng.choice(MODS); B = build(s + (0,) * (3 - len(s)), n)
        j0, cl = split_level(B, n)
        if j0 != 1 or tuple(sorted(cl.values(), reverse=True)) != s: continue
        got, out = check(B, n, s); cnt[s] += 1
        if out['BAD'] > best.get(s, (-1,))[0]: best[s] = (out['BAD'], out, n, B)
for s in ((15, 3), (10, 6, 2), (8, 8, 2)):      # added after the reports: more multisets for the three rows of the third referee's lemmas
    for it in range(8 * PER):
        n = rng.choice(MODS + [1215, 2835]); B = build(s + (0,) * (3 - len(s)), n)
        j0, cl = split_level(B, n)
        if j0 != 1 or tuple(sorted(cl.values(), reverse=True)) != s: continue
        got, out = check(B, n, s); cnt[s] += 1; more[s] = max(more[s], out['III'])
        if out['BAD'] > best.get(s, (-1,))[0]: best[s] = (out['BAD'], out, n, B)
n666 = 0; s666 = Counter(); c666 = Counter()
for it in range(10 * PER):                # more multisets with the 3-split (6,6,6), the five structures of 5 in turn
    n = rng.choice(MODS); s = (6, 6, 6)
    P5[:] = [P5ALL[it % 5]]
    B = build(s, n); P5[:] = P5ALL
    j0, cl = split_level(B, n)
    if j0 != 1 or tuple(sorted(cl.values(), reverse=True)) != s: continue
    got, out = check(B, n, s); cnt[s] += 1
    if 'E666' in out: n666 += 1; s666[out['E666']] = max(s666[out['E666']], out['S']); c666[out['E666']] += 1
    if out['BAD'] > best.get(s, (-1,))[0]: best[s] = (out['BAD'], out, n, B)
extra = 0
if os.path.exists('extra_rows.txt'):
    for line in open('extra_rows.txt'):
        line = line.split('#')[0].strip()
        if not line: continue
        n, bs = line.split(':'); n = int(n); B = [int(x) for x in bs.split(',')]
        s, out = check(B, n); extra += 1; cnt[s] += 1
        if out['BAD'] > best.get(s, (-1,))[0]: best[s] = (out['BAD'], out, n, B)
print('seed %d, moduli %s: %d built multisets and %d from extra_rows.txt; every assertion passed' % (seed, MODS, sum(cnt.values()) - extra, extra))
print('| 3-split | multisets | largest Bad outside F_0 met | its parts | row |'); print('|---|---|---|---|---|')
for s in tables18.SPLITS:
    if s in best:
        b, out, n, B = best[s]
        print('|', str(s).replace(' ', '').replace(',)', ')'), '|', cnt[s], '|', b, '|', ', '.join('%s %s' % (k, str(out[k]).replace(' ', '')) for k in sorted(out) if k != 'BAD'), '|', tables18.ROW[s], '|')
    else: print('|', str(s).replace(' ', '').replace(',)', ')'), '| 0 | | | %d |' % tables18.ROW[s])
print('Lemma E666 (2) to (6): %d multisets of the loop for (6,6,6) are one full group of one of the five structures at a level of 5; asserted for every such multiset (of the loop, of the rows and of the named ones): |S′| at most 8, 32, 66, 66, 66, |N′| at most 544, 512, 482, 480, 484, Bad outside F_0 at most 8984; in the loop, by structure (number of multisets, largest |S′| met): %s' % (n666, '; '.join('%s: %d, %d' % (g, c666[g], s666[g]) for g in sorted(c666, reverse=True))))
print('the rows (15,3), (10,6,2), (8,8,2): largest III outside F_0 met in the added loop: %s (asserted bounds: %d and, by the level, %d; %d; %d)' % (', '.join('%s: %d' % (str(k).replace(' ', ''), v) for k, v in more.items()), tables18.L153, tables18.L153B, 2 * tables18.P106, 2 * tables18.P88))
for s in ((6, 6, 6), (14, 2, 2), (10, 4, 4), (8, 6, 4)):
    if s in best: print('best met for %s: on Z_%d %s' % (s, best[s][2], sorted(best[s][3])))
