# second look, Proposition C22' (a): for twenty-two elements at most one level l of 7 has a signing outside "sum 0"
# that is bad at 7^l.  Random multisets of twenty-two elements of Z_2401 built by digits, with full groups of one
# parity made often; for each level 1..4 the exact number of signings outside sum 0 bad at 7^level (rf_exact.py).
# Also Remark D23': B of twenty-three elements with 3-split (21,1,1), heavy at 5, S_3 meeting S_5, random digits at 7
# (not heavy at 7): D = B less a common element u: |N'(D)| <= 944 (so <= 1968) and |Bad(B)| <= 934640 (so <= 935664).
import sys, random, time
import numpy as np
from rf_exact import Counter, forms_for, factorize, divisors, crt

rnd = random.Random(int(sys.argv[1]))
budget = float(sys.argv[2])
C22 = Counter(22)
C23 = Counter(23)
POP = np.array([bin(i).count('1') for i in range(1 << 12)], dtype=np.int64)


def sums_of(C, idx):
    lo = idx & ((1 << C.LO) - 1)
    hi = idx >> C.LO
    return 2 * (POP[lo] + POP[hi] + 1) - C.m


def nonzero_bad(C, B, fac):
    forms = forms_for(B, fac)
    if forms is None:
        return 0
    idx = C.solve(forms)
    if len(idx) == 0:
        return 0
    return 2 * int((sums_of(C, idx) != 0).sum())


def split_sizes(n, parts, parity):
    """n into `parts` positive sizes, all of the given parity if parity is 0 or 1 and that is possible, else None."""
    if parity is None:
        cuts = sorted(rnd.sample(range(1, n), parts - 1))
        return [b - a for a, b in zip([0] + cuts, cuts + [n])]
    base = 2 if parity == 0 else 1
    if n < base * parts or (n - base * parts) % 2:
        return None
    sizes = [base] * parts
    for _ in range((n - base * parts) // 2):
        sizes[rnd.randrange(parts) if rnd.random() < 0.5 else 0] += 2
    rnd.shuffle(sizes)
    return sizes


def digits(elements, depth, out):
    """assign 7-adic digits from level `depth` on to the elements (a list), recursively."""
    if depth >= 4 or len(elements) == 0:
        return
    n = len(elements)
    u = rnd.random()
    sizes = None
    if n >= 7 and u < 0.6:
        sizes = split_sizes(n, 7, n % 2) or split_sizes(n, 7, None)
        if rnd.random() < 0.15:
            sizes = split_sizes(n, 7, None)
    elif n >= 4 and u < 0.8:
        k = rnd.choice([2, 2, 3])
        sizes = split_sizes(n, k, 0) or split_sizes(n, k, None)
    if sizes is None:
        sizes = [n]
    els = list(elements)
    rnd.shuffle(els)
    ds = rnd.sample(range(7), len(sizes))
    pos = 0
    for d, s in zip(ds, sizes):
        part = els[pos:pos + s]
        pos += s
        for e in part:
            out[e] += d * 7 ** depth
        digits(part, depth + 1, out)


t0 = time.time()
n_ms = 0
with_level = 0
best = 0
by_levels = {}
while time.time() - t0 < budget * 0.6:
    out = [0] * 22
    # sometimes two groups at the first level (two classes modulo 7^0 is impossible; so: a first digit with 2 classes, then full groups inside)
    digits(list(range(22)), 0, out)
    cnt = [nonzero_bad(C22, out, ((7, j),)) for j in (1, 2, 3, 4)]
    live = [j + 1 for j, c in enumerate(cnt) if c]
    assert len(live) <= 1, ('TWO LEVELS', out, cnt)
    n_ms += 1
    if live:
        with_level += 1
        best = max(best, max(cnt))
        by_levels[live[0]] = by_levels.get(live[0], 0) + 1
    assert max(cnt) <= 512, ('above 512', out, cnt)
print('Proposition C22-prime (a): %d multisets of twenty-two elements of Z_2401; %d have signings outside sum 0 bad at a power of 7, by level %s; ASSERTED: never at two levels, never more than 512 at a level; the largest number met: %d; seconds %.0f'
      % (n_ms, with_level, sorted(by_levels.items()), best, time.time() - t0))

# Remark D23'
t1 = time.time()
n_d = 0
bestN = 0
bestB = 0
while time.time() - t1 < budget * 0.4:
    S3 = [0, 1]
    k = rnd.choice([1, 2])
    S5 = S3[:k] + rnd.sample(range(2, 23), 4 - k)
    r3 = [1 if i == 0 else 2 if i == 1 else 0 for i in range(23)]
    r5 = [0] * 23
    for j, e in enumerate(S5):
        r5[e] = j + 1
    out = [0] * 23
    mod7 = rnd.choice([7, 49, 343])
    while True:
        out = [0] * 23
        digits(list(range(23)), 0, out)
        out = [x % mod7 for x in out]
        cl = sorted(sum(1 for x in out if x % 7 == r) for r in range(7))
        if not (cl[:6] == [1] * 6):      # not heavy at 7 at level 1 (a heavy level deeper is rare; checked below by the count only)
            break
    mods = {3: r3, 5: r5, mod7: out}
    for q in (11, 13):
        if rnd.random() < 0.5:
            mods[q] = [rnd.randrange(q) for _ in range(23)] if rnd.random() < 0.5 else rnd.sample(range(q), q) + [rnd.randrange(q) for _ in range(23 - q)]
    ms = sorted(mods)
    n = 1
    for q in ms:
        n *= q
    B = [crt([mods[q][i] for q in ms], ms) for i in range(23)]
    # heavy at 7 at some level? then it is not case (C): skip
    heavy7 = False
    e = 1
    while mod7 % 7 ** e == 0:
        cls = {}
        for x in out:
            cls[x % 7 ** e] = cls.get(x % 7 ** e, 0) + 1
        if len(cls) > 1:
            heavy7 = (len(cls) == 7 and sorted(cls.values())[:6] == [1] * 6)
            break
        e += 1
    if heavy7:
        continue
    u = S3[0]
    D = [b for i, b in enumerate(B) if i != u]
    # N'(D): signings of D outside sum 0 bad at some divisor prime to 3
    bm = np.zeros(1 << 21, dtype=bool)
    for d, fac in divisors(factorize(n // 3)):
        forms = forms_for(D, fac)
        if forms is None:
            continue
        idx = C22.solve(forms)
        if len(idx):
            idx = idx[sums_of(C22, idx) != 0]
            bm[idx] = True
    nprime = 2 * int(bm.sum())
    total = C23.count(B, n)
    assert nprime <= 944, ("N'(D) above 944", nprime, B, n)
    assert total <= 934640, ('count above 934640', total, B, n)
    bestN = max(bestN, nprime)
    bestB = max(bestB, total)
    n_d += 1
print("Remark D23-prime: %d multisets of case (C) with S_3 meeting S_5 (moduli 3*5*7^j [*11] [*13]); ASSERTED: |N'(D)| <= 944 for D = B less a common element, and |Bad(B)| <= 934640; the largest met: %d and %d; seconds %.0f"
      % (n_d, bestN, bestB, time.time() - t1))
