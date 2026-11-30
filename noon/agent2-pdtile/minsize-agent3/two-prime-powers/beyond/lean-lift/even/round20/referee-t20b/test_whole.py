# Referee's test of the rows of the row lemmas on WHOLE multisets of twenty elements, exact counts from the definition
# (all 2^20 signings, every divisor).  usage: test_whole.py KIND SEED SECONDS
import sys, time, random
import exactlib as X
import buildcls as G

KINDS = {  # first split: (number of the lemma for |III \ F_0|, number of the row)
    '17-3': ((17, 3), 30688, 32866),
    '15-5': ((15, 5), 24428, 26606),
    '10-8-2': ((10, 8, 2), 7008, 33786),
    '12-6-2': ((12, 6, 2), 7408, 34026),
    '8-6-6': ((8, 6, 6), 5120, 35380),
    '10-6-4': ((10, 6, 4), 5856, 35558),
    '8-8-4': ((8, 8, 4), 4896, 34850),
}
kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
sizes, bIII, brow = KINDS[kind]
rng = random.Random(seed)
t0 = time.time()
MODS = [(1, True, True), (2, False, False), (2, True, False), (2, True, True), (3, True, True), (3, True, False), (3, False, False),
        (4, True, True), (4, False, True), (2, False, True)]   # depth of the classes; the modulus is 3^(depth+1) (*5) (*7)

LV = [0]
def special(size, depth, rng):
    lv = LV[0] % depth if rng.random() < 0.75 else rng.randrange(depth)
    r5, r7 = rng.randrange(5), rng.randrange(7)
    if size == 3:
        return [(0, r5, r7), (3 ** lv, r5, r7), (2 * 3 ** lv, r5, r7)]
    if size == 5:
        if rng.random() < 0.6:
            return [(0, r5, r7)] * 3 + [(3 ** lv, r5, r7), (2 * 3 ** lv, r5, r7)]
        return [(0, r5, r7)] * 3 + [(3 ** lv, r5, r7)] * 2
    if size in (15, 17):
        # (size-2, 1, 1) at level lv, the large part from a tree above lv or flat; or (size-2, 2); or a tree
        r = rng.random()
        pal5 = rng.sample(range(5), rng.choice([1, 2, 5])); pal7 = rng.sample(range(7), rng.choice([1, 2, 7]))
        if r < 0.5:
            big = [((x * 3 ** (lv + 1)) % 3 ** depth, rng.choice(pal5), rng.choice(pal7)) for x, _, _ in G.gen_class(size - 2, depth, rng, paired=False)]
            if rng.random() < 0.5:
                big = [(0, a, c) for _, a, c in big]
            return big + [(3 ** lv, rng.choice(pal5), rng.choice(pal7)), (2 * 3 ** lv, rng.choice(pal5), rng.choice(pal7))]
        if r < 0.7:
            big = [(0, rng.choice(pal5), rng.choice(pal7)) for _ in range(size - 2)]
            return big + [(3 ** lv, 0, 0)] * 2
        return G.gen_class(size, depth, rng, paired=False)
    return G.gen_class(size, depth, rng)

def build(cls, depth, u5, u7):
    B = []
    for c, els in enumerate(cls):
        B += G.to_mod(els, depth, u5, u7, shift=c)
    n = 3 ** (depth + 1) * (5 if u5 else 1) * (7 if u7 else 1)
    return B, n

best = {'III': (-1, None), 'out': (-1, None)}
ncount = nstart = nIII = 0
record_total = (-1, None)
while time.time() - t0 < secs:
    depth, u5, u7 = rng.choice(MODS)
    LV[0] = rng.randrange(depth)
    cls = [special(s, depth, rng) if (s in (3, 5, 15, 17) or rng.random() < 0.0) else G.gen_class(s, depth, rng) for s in sizes]
    B, n = build(cls, depth, u5, u7)
    a = X.analyse(B, n)
    ncount += 1; nstart += 1
    assert a['split'] == sizes and a['j0'] == 1, (a, B, n)
    target = 'III' if rng.random() < 0.6 else 'out'
    def val(a):
        return a['IIIout'] if target == 'III' else a['out']
    def check(a, B, n):
        assert a['IIIout'] <= bIII, ('LEMMA FAILS', kind, a, n, B)
        assert a['out'] <= brow, ('ROW FAILS', kind, a, n, B)
        if a['bad'] > 219190:
            print('ABOVE 219190:', a, n, B, flush=True)
    check(a, B, n)
    cur = a
    for step in range(12):
        if time.time() - t0 > secs:
            break
        k = rng.randrange(len(cls))
        new = list(cls)
        new[k] = G.mutate(cls[k], depth, rng)
        B2, n2 = build(new, depth, u5, u7)
        a2 = X.analyse(B2, n2)
        ncount += 1
        if a2['split'] != sizes or a2['j0'] != 1:
            continue
        check(a2, B2, n2)
        if val(a2) >= val(cur):
            cls, cur, B, n = new, a2, B2, n2
    if cur['IIIout'] > 0:
        nIII += 1
    if cur['IIIout'] > best['III'][0]:
        best['III'] = (cur['IIIout'], (n, B, cur))
        print('%s seed %d: new largest |III \\ F_0| %d (lemma %d) on Z_%d %s %s' % (kind, seed, cur['IIIout'], bIII, n, B, cur), flush=True)
    if cur['out'] > best['out'][0]:
        best['out'] = (cur['out'], (n, B, cur))
print('%s first split %s seed %d: %d starts (%d ended with a signing of III outside F_0), %d exact counts of 2^20 signings in %d seconds; '
      'NO ASSERTION FAILED; |III \\ F_0|: largest met %d against the lemma\'s %d; bad outside F_0: largest met %d against the row\'s %d'
      % (kind, sizes, seed, nstart, nIII, ncount, time.time() - t0, best['III'][0], bIII, best['out'][0], brow))
print('   largest III at', best['III'][1])
print('   largest out at', best['out'][1])
