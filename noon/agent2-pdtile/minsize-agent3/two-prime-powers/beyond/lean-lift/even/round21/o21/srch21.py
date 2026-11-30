"""Role O21.  A short search OUTSIDE the setting M for twenty-one elements: annealing with EXACT counts (lib19, a copy
of T19's counter by slices), in which every multiset that has the single structure at 3, at 5 and at 7 is refused.
Moves: the residue of one element modulo one prime power is copied from another element, drawn at random, or
exchanged with another element's.  Families of starts:
  seven   : the brief's multiset on Z_4849845 with its structure at 7 spoiled (two single elements of 7 put into
            one class: (13,3,1^5), or other small changes at 7)
  five    : the same with the structure at 5 spoiled
  split   : the same with the first split at 3 changed ((17,3,1), (15,3,3), (17,2,2), (18,2,1), ...)
  powers  : random trees on moduli with 9, 27, 25, 49 (ref17.random_tree_multiset, heavy), then annealed
usage: srch21.py FAMILY SEED SECONDS TEMP"""
import sys, time, math, random
import lib19, ref17, setm19
FAM, SEED, SECS, TEMP = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
rng = random.Random(SEED); t0 = time.time()
PIC = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
L = 4849845
def inM(B, n): return all(n % p == 0 and setm19.single_structure(B, n, p) is not None for p in (3, 5, 7))
def setres(B, n, i, q, r):
    m2 = n // q
    B[i] = lib19.crt([r % q, B[i] % m2], [q, m2]) if m2 > 1 else r % q
def shape(B, n):
    out = []
    for p, a in sorted(lib19.factor(n).items()):
        out.append('%d: %s' % (p, ' / '.join(str(lib19.sizes(B, p ** j)).replace(' ', '') for j in range(1, a + 1))))
    return '; '.join(out)
def start():
    if FAM == 'powers':
        n = rng.choice([9 * 5 * 7 * 11 * 13, 27 * 5 * 7 * 11, 3 * 25 * 7 * 11 * 13, 3 * 5 * 49 * 11 * 13, 9 * 25 * 49, 9 * 25 * 7 * 11, 3 * 25 * 49 * 11])
        while True:
            B = ref17.random_tree_multiset(rng, 21, n, heavy_bias=0.9)
            if not inM(B, n): return B, n
    B = PIC[:]; n = L
    while True:
        B = PIC[:]
        if FAM == 'seven':
            S = sorted(setm19.single_structure(B, n, 7)); k = rng.choice([1, 2, 2, 2])
            tgt = rng.choice(S); src = rng.sample([s for s in S if s != tgt], k) if rng.random() < 0.8 else rng.sample([t for t in range(21) if t not in S], k)
            for s in src: setres(B, n, s, 7, B[tgt] % 7)
        elif FAM == 'five':
            S = sorted(setm19.single_structure(B, n, 5)); k = rng.choice([1, 2, 2])
            tgt = rng.choice(S); src = rng.sample([t for t in range(21) if t not in S], k)
            for s in src: setres(B, n, s, 5, B[tgt] % 5)
        else:
            S = sorted(setm19.single_structure(B, n, 3)); k = rng.choice([1, 2, 2, 3, 4])
            src = rng.sample([t for t in range(21) if t not in S], k)
            for s in src: setres(B, n, s, 3, B[rng.choice(S)] % 3)
        if not inM(B, n): return B, n
record = (0, None, None); evals = 0; starts = 0; runs = []
while time.time() - t0 < SECS:
    B, n = start(); starts += 1; cur = lib19.count(B, n); evals += 1; best = (cur, B[:]); first = cur
    pps = [p ** a for p, a in lib19.factor(n).items()]; stall = 0
    while time.time() - t0 < SECS and stall < 60:
        C = B[:]; q = rng.choice(pps); i = rng.randrange(21); r = rng.random()
        if r < 0.5: setres(C, n, i, q, C[rng.randrange(21)] % q)
        elif r < 0.75: setres(C, n, i, q, rng.randrange(q))
        else:
            j = rng.randrange(21); a, b = C[i] % q, C[j] % q; setres(C, n, i, q, b); setres(C, n, j, q, a)
        if sorted(C) == sorted(B) or inM(C, n): continue
        c = lib19.count(C, n); evals += 1
        if c > cur: stall = 0
        else: stall += 1
        if c >= cur or rng.random() < math.exp((c - cur) / TEMP):
            B, cur = C, c
            if cur > best[0]: best = (cur, B[:])
    runs.append((best[0], first, n)); assert not inM(best[1], n)
    if best[0] > record[0]:
        record = (best[0], best[1], n)
        print('%d s: family %s, record outside the setting M: %d on Z_%d (start %d): %s; classes: %s' % (time.time() - t0, FAM, best[0], n, first, sorted(best[1]), shape(best[1], n)), flush=True)
print('family %s seed %d: starts %d, exact counts %d, seconds %d; best (count, count of its start, modulus) of each start: %s' % (FAM, SEED, starts, evals, time.time() - t0, sorted(runs, reverse=True)))
print('the largest count met outside the setting M: %d' % record[0])
