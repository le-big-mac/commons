s = open('test_r14b.py').read()
a = "def gen(rng):\n"
b = '''FORCE_OPEN = False
def gen_open(rng):
    """kind 'open': the structures of the best multisets (T14's tree for the class of fourteen at level 2 or 3; modulo 5 and 7 the
    placements 'best', 'heavyC' or random pair by pair), and then ALWAYS one element of P or of Q (sometimes of both) redrawn modulo 5 or 7"""
    q3 = rng.choice([81, 243]); qs = [q3, 5, 7]; n, crt = crt_maker(qs)
    base = [3, 6, 9, 18, 0, 27, 54]
    if q3 == 243 and rng.random() < 0.5: base = [3 * x for x in base]
    comps = [[x] for x in base for _ in (0, 1)] + [[1 + 3 * rng.randrange(q3 // 3)]] * 2 + [[2 + 3 * rng.randrange(q3 // 3)]] * 2
    comps = [list(c) for c in comps]
    for p in (5, 7):
        mode = rng.choice(['best', 'heavyC', 'randslots'])
        if p == 5 and mode == 'best': c = [0, 0, 1, 1, 2, 2, 3]; rng.shuffle(c); slots = c + [4, 4]
        elif p == 5 and mode == 'heavyC': c = [1, 1, 2, 3, 4]; rng.shuffle(c); slots = [0, 0] + c + [rng.randrange(5), rng.randrange(5)]
        elif p == 7 and mode == 'best': c = [0, 0, 1, 2, 3, 4, 5]; rng.shuffle(c); slots = c + [6, 6]
        elif p == 7 and mode == 'heavyC': c = [0, 1, 2, 3, 4, 5, 6]; rng.shuffle(c); slots = c + [rng.randrange(7), rng.randrange(7)]
        else: slots = [rng.randrange(p) for _ in range(9)]
        for i in range(18): comps[i].append(slots[i // 2])
    i = rng.choice([15, 17]); j = rng.choice([1, 2]); comps[i][j] = (comps[i][j] + 1 + rng.randrange(qs[j] - 1)) % qs[j]
    if rng.random() < 0.4:
        j2 = rng.choice([1, 2]); comps[32 - i][j2] = (comps[32 - i][j2] + 1 + rng.randrange(qs[j2] - 1)) % qs[j2]
    L = [crt(c) for c in comps]
    return L[:14], L[14:16], L[16:18], n
def gen(rng):
    if FORCE_OPEN: return gen_open(rng)
'''
assert a in s; s = s.replace(a, b, 1)
a = "    if kind == 'fam':\n"
b = "    if kind == 'open': FORCE_OPEN = True; kind = 'fam'\n    if kind == 'fam':\n"
assert a in s; s = s.replace(a, b, 1)
a = "    print('seed %d kind %s: %d multisets"
b = "    if FORCE_OPEN: kind = 'open (both pairs of T14-tree multisets, one or two elements of P, Q redrawn modulo 5 or 7)'\n    print('seed %d kind %s: %d multisets"
assert a in s; s = s.replace(a, b, 1)
open('test_r14b.py', 'w').write(s); print('patched 6')
