# Second look (referee ja): Remark J7 by counts of my own; the two examples; evenness of |N'|; N24's printed multiset;
# the sums of the author's tally; where the mark "read by nobody but its referee and me" stands.
import random, re, itertools
from math import comb, gcd
import numpy as np
from jalib import divisors, vecs, signs, bad_at

E = '/home/agent3/lean/lift-check/even/'

print("== 1. Remark J7 as a statement about decorations: for EVERY multiset D of r <= 3 elements of Z_n (every one, not a sample),")
print("      every signing eta and every d | n: is Q_eta(zeta_d) an integer v of the parity of r other than v_1(eta)?")
def decoration_scan(n, r):
    # all multisets a_1 <= ... <= a_r of Z_n; returns (number of multisets, number with a value v = r mod 2 other than v_1,
    # number with a value of the other parity)
    combos = np.array(list(itertools.combinations_with_replacement(range(n), r)), dtype=np.int64)
    N = len(combos)
    same = np.zeros(N, dtype=bool)
    other = np.zeros(N, dtype=bool)
    for d in divisors(n):
        if d == 1:
            continue
        V = vecs(d)
        for eta in itertools.product((1, -1), repeat=r):
            Q = np.zeros((N, V.shape[1]), dtype=np.int64)
            for i in range(r):
                Q += eta[i] * V[combos[:, i] % d]
            isint = ~Q[:, 1:].any(axis=1) if Q.shape[1] > 1 else np.ones(N, dtype=bool)
            v = -Q[:, 0]
            v1 = -sum(eta)
            par = ((v - r) % 2 == 0)
            same |= isint & par & (v != v1)
            other |= isint & ~par
    return N, int(same.sum()), int(other.sum())

mods = [3, 5, 7, 9, 11, 13, 15, 21, 25, 27, 33, 35, 39, 45, 49, 55, 63, 65, 75, 77, 81, 91, 99, 105, 117, 135, 147, 165, 175]
tot = {1: 0, 2: 0, 3: 0}
for n in mods:
    row = []
    for r in (1, 2, 3):
        N, s, o = decoration_scan(n, r)
        tot[r] += N
        assert s == 0, ("a decoration of at most three elements with a value of the parity of r other than v_1", n, r)
        row.append((N, s, o))
    print("  n=%d: (multisets, with a new value of the parity of r, with a value of the other parity) for r = 1, 2, 3: %s" % (n, row))
print("  asserted: none with a value of the parity of r other than v_1; multisets scanned for r = 1, 2, 3:", tot, "on", len(mods), "moduli")
N4, s4, o4 = decoration_scan(15, 4)
print("  for contrast r = 4 on Z_15: %d multisets, %d with a value of the parity of r other than v_1" % (N4, s4))
assert s4 > 0

print("== 2. Remark J7 by listing every signing: m even, all but r <= 3 elements equal: bad = sum 0")
rng = random.Random(2202)
cnt = 0
kinds = {0: 0, 1: 0, 2: 0, 3: 0}
neg_ok = 0
for n in [9, 15, 21, 25, 27, 35, 45, 49, 55, 63, 75, 105, 175, 225, 385]:
    for m in (6, 8, 10, 12):
        for r in (0, 1, 2, 3):
            for rep in range(6 if m < 12 else 3):
                x = rng.randrange(n)
                style = rng.randrange(3)
                if style == 0:
                    others = [rng.randrange(n) for _ in range(r)]
                elif style == 1:
                    p = rng.choice([q for q in (3, 5, 7, 11) if n % q == 0])
                    others = [(x + (n // p) * rng.randrange(p)) % n for _ in range(r)]
                else:
                    dd = rng.choice([d for d in divisors(n) if d > 1])
                    others = [(x + (n // dd) * rng.randrange(dd)) % n for _ in range(r)]
                B = [x] * (m - r) + others
                tot_s = signs(m).sum(axis=1)
                F0 = (tot_s == 0)
                bad = np.zeros(2 ** m, dtype=bool)
                for d in divisors(n):
                    bad |= bad_at(B, d)
                assert np.array_equal(bad, F0), ("J7", B, n)
                assert int(bad.sum()) == comb(m, m // 2)
                cnt += 1
                kinds[r] += 1
print("  %d multisets of 6, 8, 10, 12 elements on fifteen moduli, by the number of other elements %s: bad = sum 0, C(m, m/2) (asserted)" % (cnt, kinds))

def count_bad(B, n):
    m = len(B)
    tot_s = signs(m).sum(axis=1)
    bad = np.zeros(2 ** m, dtype=bool)
    for d in divisors(n):
        bad |= bad_at(B, d)
    return int(bad.sum()), int((bad & (tot_s == 0)).sum())
b, z = count_bad([0] * 6 + [5, 5, 10, 10], 15)
print("  six copies of 0 beside 5, 5, 10, 10 on Z_15: bad %d, of sum 0 %d, C(10,5) = %d" % (b, z, comb(10, 5)))
assert (b, z) == (282, 252)
b, z = count_bad([0, 0, 0, 5, 10], 15)
print("  0, 0, 0, 5, 10 on Z_15: bad %d, of sum 0 %d" % (b, z))
assert (b, z) == (6, 0)
B55 = list(range(4, 55, 5))
L = 55
tot_s = signs(11).sum(axis=1)
bl = np.zeros(2 ** 11, dtype=bool)
for d in divisors(L):
    bl |= bad_at(B55, d)
print("  the eleven elements %s of Z_55: |N'| = %d" % (B55, int((bl & (tot_s != 0)).sum())))
assert int((bl & (tot_s != 0)).sum()) == 2

print("== 3. evenness: N'(B) closed under negating all signs")
chk = 0
for n in [15, 35, 45, 55, 105, 175]:
    for m in (7, 8, 10, 11, 12):
        for rep in range(8):
            if rep % 2:
                B = [rng.randrange(n) for _ in range(m)]
            else:
                p = 5
                B = [(t % p) + p * rng.randrange(n // p) for t in range(m)]
            Lp = n
            while Lp % 3 == 0:
                Lp //= 3
            tot_s = signs(m).sum(axis=1)
            bl = np.zeros(2 ** m, dtype=bool)
            for d in divisors(Lp):
                bl |= bad_at(B, d)
            Np = bl & (tot_s != 0)
            assert np.array_equal(Np, Np[::-1])     # index e and its complement 2^m - 1 - e are negatives of each other
            assert int(Np.sum()) % 2 == 0
            chk += 1
print("  %d multisets: N' equal to its image under negation, |N'| even (asserted)" % chk)

print("== 4. N24's printed multiset E385-0 (read from N24's text)")
n24 = ' '.join(open(E + 'round-n24/n24/result.final.md', encoding='utf-8').read().split())
mm = re.search(r"E385-0 n = 385 B = \[([0-9, ]+)\]", n24)
B = [int(t) for t in mm.group(1).split(',')]
print("  elements:", len(B), "different:", len(set(B)))
for p in (5, 7, 11):
    cl = {}
    for b in B:
        cl[b % p] = cl.get(b % p, 0) + 1
    print("  class sizes modulo %d:" % p, sorted(cl.values(), reverse=True))
assert len(B) == 24 and len(set(B)) == 24
i = n24.find("on Z_385, one full group")
print("  N24, the passage before the printed multiset:", n24[max(0, i - 700): i + 420])

print("== 5. the author's tally (jtally.out): sums formed again")
tl = open(E + 'below/j/jtally.out', encoding='utf-8').read().split('\n')
head = [l for l in tl if l.startswith('multisets:')][0]
bysize = [l for l in tl if re.match(r"m = \d+: ", l)]
byfam = [l for l in tl if re.search(r": \d+ multisets, \d+ with N' not empty", l) and not l.startswith('m = ')]
def three(l):
    a = re.search(r"(\d+) multisets, (\d+) with N' not empty, (\d+) with a bad signing outside sum 0", l)
    return tuple(int(t) for t in a.groups())
s1 = [sum(three(l)[k] for l in bysize) for k in range(3)]
s2 = [sum(three(l)[k] for l in byfam) for k in range(3)]
print("  head line:", head)
print("  sums over the %d sizes: %s ; over the %d families: %s" % (len(bysize), s1, len(byfam), s2))
assert s1 == s2 == [21600, 6811, 9277]

print("== 6. the revised text: the lines that carry the mark, and three stale phrases")
T = open(E + 'below/j/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
for k, l in enumerate(T):
    for s in ("read by nobody but its referee and me", "read by nobody but their referee and me"):
        for a in re.finditer(re.escape(s), l):
            print("  line %d: ...%s[MARK]" % (k + 1, l[max(0, a.start() - 110): a.start()]))
q3 = ' '.join(open(E + 'quarter/three/result.md', encoding='utf-8').read().split())
for s in ("at most three", "at most 3", "three elements"):
    for a in list(re.finditer(re.escape(s), q3))[:6]:
        print("  quarter/three '%s': ...%s..." % (s, q3[max(0, a.start() - 90): a.start() + 110]))
print("DONE")
