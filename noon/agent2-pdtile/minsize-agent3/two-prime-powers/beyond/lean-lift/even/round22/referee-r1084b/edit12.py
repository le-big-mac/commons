import re
s = open('t12.py').read()
old = "    n, B = G.multiset(m, pp, rng, specials)\n"
new = '''    n, B = G.multiset(m, pp, rng, specials)
    if rng.random() < 0.25:
        n, B = built_n7(rng)
'''
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "t0 = time.time()\n"
new2 = '''def built_n7(rng):
    """the structures (i), (ii) of the case 'largest prime 7' of T12's proof of Lemma N12, laid as the proof says"""
    kind = rng.choice(['i', 'iia', 'iib'])
    r7 = rng.sample(range(7), 7)
    r5 = rng.sample(range(5), 5)
    a = r5[0]
    others = r5[1:]
    res7, res5 = [0] * 12, [0] * 12
    if kind == 'i':
        for i in range(6):
            res7[i] = r7[0]
        for t in range(6):
            res7[6 + t] = r7[1 + t]
            res5[6 + t] = a
        res5[0] = res5[1] = a
        for t in range(4):
            res5[2 + t] = others[t]
    else:
        for i in range(4):
            res7[i] = r7[0]
            res5[i] = others[i]
        for i in range(4, 7):
            res7[i] = r7[1]
        for t in range(5):
            res7[7 + t] = r7[2 + t]
            res5[7 + t] = a
        if kind == 'iia':
            res5[4] = res5[5] = res5[6] = a
        else:
            res5[4] = a
            res5[5] = res5[6] = others[rng.randrange(4)]
    mods = [5, 7]
    res = [res5, res7]
    extra = rng.choice([None, None, (5, 2), (7, 2), 11, 13])
    if extra == (5, 2):
        dig = rng.randrange(5)
        res[0] = [dig + 5 * x for x in res5]      # the structure at level 2 of 5, one class modulo 5
        mods[0] = 25
    elif extra == (7, 2):
        dig = rng.randrange(7)
        res[1] = [dig + 7 * x for x in res7]
        mods[1] = 49
    elif extra in (11, 13):
        c = rng.randrange(extra)
        res.append([c] * 12 if rng.random() < 0.6 else G.residues_prime_power(12, extra, 1, rng))
        mods.append(extra)
    n, B = G.crt(res, mods)
    if rng.random() < 0.3:
        B[rng.randrange(12)] = rng.randrange(n)
    return n, B

t0 = time.time()
'''
assert s.count(old2) == 1
s = s.replace(old2, new2)
open('t12.py', 'w').write(s)
