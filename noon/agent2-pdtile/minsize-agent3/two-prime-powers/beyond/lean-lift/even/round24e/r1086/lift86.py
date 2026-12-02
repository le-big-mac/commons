# The row's best structure (the coordinator's twelve pairs on Z_8505, first split (10,8,6), list (14,4,2,2,2) at 5 and
# (4,4,4,4,4,2,2) at 7) with a second level of 5 (Z_42525), with single elements, with a second level of 7 (Z_59535)
# and with 11.  Totals by twenty-four/exactmulti.py (exact; the coordinator's program); pieces by pieces86.py.
# usage: lift86.py pairs25 | walk25 SEED STEPS START|random [SECONDS] | pairs49 SEED COUNT | eleven START N
import sys, itertools, random, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import exactmulti
BASE = [20, 1460, 1701, 1704, 2997, 3430, 3890, 4293, 4915, 6815, 7296, 8020]     # each twice, on Z_8505 = 3^5 * 5 * 7
N0 = 8505
def crt2(pairs):
    x, mod = 0, 1
    for r, m in pairs:
        t = ((r - x) * pow(mod, -1, m)) % m
        x += mod * t; mod *= m
    return x
def lift25(b, dig):
    """the residue modulo 42525 = 1701 * 25 that is b modulo 8505 with the second digit of 5 equal to dig"""
    return crt2([(b % 1701, 1701), (b % 5 + 5 * dig, 25)])
def lift49(b, dig):
    return crt2([(b % 1215, 1215), (b % 7 + 7 * dig, 49)])
def total(B, n):
    items = {}
    for b in B: items[b] = items.get(b, 0) + 1
    tot, first = exactmulti.count_multi(sorted(items.items()), n)
    return tot, first
mode = sys.argv[1]
C14 = [b for b in BASE if b % 5 == 0]            # the seven pairs of the class of fourteen at 5
REST = [b for b in BASE if b % 5 != 0]
assert len(C14) == 7
if mode == 'pairs25':
    t0 = time.time()
    B0 = [b for b in BASE for _ in range(2)]
    tot0, f0 = total(B0, N0); print('the pairs on Z_8505: %d bad signings' % tot0, flush=True); assert tot0 == 3190964
    best = (0, None); seen = {}; byshape = {}
    for shape in ((2, 2, 1, 1, 1), (3, 1, 1, 1, 1)):
        for digs in itertools.product(range(5), repeat=7):
            cnt = tuple(sorted((digs.count(d) for d in range(5)), reverse=True))
            if cnt != shape: continue
            part = frozenset(frozenset(i for i in range(7) if digs[i] == d) for d in range(5))
            if part in seen: continue
            B = [lift25(b, 0) for b in REST for _ in range(2)] + [lift25(C14[i], digs[i]) for i in range(7) for _ in range(2)]
            tot, first = total(B, 42525)
            seen[part] = tot; byshape.setdefault(shape, []).append(tot)
            if tot > best[0]: best = (tot, digs, shape); print('  %s digits %s: %d' % (shape, digs, tot), flush=True)
    vals = sorted(set(seen.values()), reverse=True)
    print('partitions of the seven pairs counted: %d; the totals met: %s' % (len(seen), vals[:12]))
    for sh in byshape: print('  numbers of pairs in the five subclasses %s: %d ways, their totals: %s' % (sh, len(byshape[sh]), sorted(set(byshape[sh]))))
    print('best: %d (%d above the pairs on Z_8505) with the digits %s of the pairs %s; %d s' % (best[0], best[0] - tot0, best[1], C14, time.time() - t0))
    B = [lift25(b, 0) for b in REST for _ in range(2)] + [lift25(C14[i], best[1][i]) for i in range(7) for _ in range(2)]
    print('BEST25 ' + ','.join(str(b) for b in B))
elif mode == 'walk25':
    seed = int(sys.argv[2]); steps = int(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
    LIMIT = int(sys.argv[5]) if len(sys.argv) > 5 else 780
    if sys.argv[4] == 'random': B = [lift25(b, rng.randrange(5)) for b in BASE for _ in range(2)]      # every element its own second digit of 5
    else: B = [int(x) for x in sys.argv[4].split(',')]
    cur, _ = total(B, 42525); start = cur; best = cur; bestB = list(B); tried = 0; up = 0
    print('start %d' % cur, flush=True)
    while tried < steps and time.time() - t0 < LIMIT:
        C = list(B)
        k = rng.choice([1, 1, 1, 2])
        for _ in range(k):
            i = rng.randrange(24); b = C[i]
            C[i] = crt2([(b % 1701, 1701), (b % 5 + 5 * rng.randrange(5), 25)])
        if C == B: continue
        tried += 1
        tot, _ = total(C, 42525)
        if tot >= cur:
            if tot > cur: up += 1
            B, cur = C, tot
            if cur > best: best = cur; bestB = list(B); print('  step %d: %d' % (tried, cur), flush=True)
    print('walk25 seed %d: %d multisets counted, start %d, largest %d (%d above the start), %d s' % (seed, tried, start, best, best - start, time.time() - t0))
    print('single elements in the largest: %d residues with one element' % sum(1 for b in set(bestB) if bestB.count(b) == 1))
    print('BESTWALK ' + ','.join(str(b) for b in bestB))
elif mode == 'pairs49':
    seed = int(sys.argv[2]); cnt = int(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
    B0 = [b for b in BASE for _ in range(2)]
    base = [lift49(b, 0) for b in B0]; tot0, _ = total(base, 59535); print('all second digits of 7 equal: %d' % tot0, flush=True); assert tot0 == 3190964
    best = tot0; k = 0
    while k < cnt and time.time() - t0 < 600:
        if k % 2 == 0: C = [lift49(b, rng.randrange(7)) for b in B0]                                  # single elements
        else:
            dg = {b: rng.randrange(7) for b in BASE}; C = [lift49(b, dg[b]) for b in B0]            # pairs
        k += 1
        tot, _ = total(C, 59535)
        if tot > best: best = tot; print('  %d' % tot, flush=True)
    print('pairs49 seed %d: %d multisets on Z_59535 (half pairs, half single elements at 49), the largest %d (%d above); %d s' % (seed, k, best, best - tot0, time.time() - t0))
elif mode == 'eleven':
    B = [int(x) for x in sys.argv[2].split(',')]; n = int(sys.argv[3])
    # the twelve residues modulo n (pairs) into eleven classes modulo 11: one class of four, ten of two
    res = sorted(set(B)); assert len(res) == 12
    t0 = time.time(); best = (0, None)
    for dbl in range(12):
        order = [r for i, r in enumerate(res) if i != dbl]
        cl = {res[dbl]: 0}
        for j, r in enumerate(order): cl[r] = j if j < 11 else 0
        C = [crt2([(b, n), (cl[b], 11)]) for b in B]
        tot, first = total(C, 11 * n)
        print('  the pair %d with the pair %d in one class of 11: %d' % (res[dbl], order[0], tot), flush=True)
        if tot > best[0]: best = (tot, C)
    print('eleven: the largest %d on Z_%d; %d s' % (best[0], 11 * n, time.time() - t0))
    print('BEST11 ' + ','.join(str(b) for b in best[1]))
