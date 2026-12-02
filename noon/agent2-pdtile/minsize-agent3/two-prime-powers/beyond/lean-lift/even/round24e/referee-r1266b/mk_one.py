# makes s24one.py from s24ref.py: a fourth argument forces the kind; the new kind 'one' has exactly one union forced large
# and B one full group (6,6,4,4,4) or (8,4,4,4,4) where that is possible ('oneany': any list)
s = open('s24ref.py').read()
a = "TRten = [t for t in TR if"
assert s.count(a) == 1
b = '''FORCE = sys.argv[4] if len(sys.argv) > 4 else None
ONE = []; ONEany = []
for kX in C12:
    ok = [kY for kY in C6 if tuple(sorted((a + b for a, b in zip(kX, kY)), reverse=True)) in LIST5]
    for kY in ok:
        for kZ in C6:
            if tuple(sorted((a + b for a, b in zip(kX, kZ)), reverse=True)) in LIST5: continue
            t = (kX, kY, kZ)
            s_ = tuple(sorted((a + b + c for a, b, c in zip(*t)), reverse=True))
            if s_ in ((6,6,4,4,4), (8,4,4,4,4)): ONE.append(t)
            elif s_ in NB and kX <= tuple(reversed(kX)) : ONEany.append(t)
ONEeven = [t for t in ONE if all(v % 2 == 0 for k in t for v in k)]
ONEanyeven = [t for t in ONEany if all(v % 2 == 0 for k in t for v in k)]
print("triples with exactly one union large: under the two top lists %d (all even: %d); under other heavy lists (a part) %d (all even: %d)" % (len(ONE), len(ONEeven), len(ONEany), len(ONEanyeven)), flush=True)
'''
s = s.replace(a, b + a)
a = "    perm = list(range(5)); rng.shuffle(perm)\n    if kind == 'both':"
assert s.count(a) == 1
b = '''    if FORCE: kind = FORCE
    perm = list(range(5)); rng.shuffle(perm)
    if kind in ('one', 'oneany'):
        if kind == 'one': t = rng.choice(ONEeven if pairs else ONE)
        else: t = rng.choice(ONEanyeven if pairs else ONEany)
        k = [[t[w][perm[c]] for c in range(5)] for w in range(3)]
        if rng.random() < 0.5: k = [k[0], k[2], k[1]]
    elif kind == 'both':'''
s = s.replace(a, b)
open('s24one.py', 'w').write(s)
