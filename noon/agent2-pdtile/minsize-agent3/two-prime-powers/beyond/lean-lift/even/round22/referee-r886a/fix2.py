s = open('reftrip.py').read()
old = """def gen_class(m, k, qs, rng):
    mods = [3 ** k] + list(qs)
    r3 = gen3(m, k, rng, pairs=(rng.random() < 0.4))
    rq = [genq(m, q, rng) for q in qs]
"""
new = """def rainbow(r3, k, q, rng):
    \"\"\"residues modulo q by the 3-classes at the split level: the largest class takes the members of a coset
    of order p in turn, every other class starts at 0, at the first member that the largest class leaves free,
    or at random, and either goes on in turn or stays on one member.\"\"\"
    m = len(r3)
    p = 5 if q % 5 == 0 else 7
    step = q // p
    start = rng.randrange(q)
    cos = [(start + i * step) % q for i in range(p)]
    j = None
    for jj in range(1, k + 1):
        if len(set(x % 3 ** jj for x in r3)) > 1:
            j = jj
            break
    if j is None:
        return [cos[i % p] for i in range(m)]
    cl = {}
    for i, x in enumerate(r3):
        cl.setdefault(x % 3 ** j, []).append(i)
    groups = sorted(cl.values(), key=len, reverse=True)
    out = [0] * m
    big = len(groups[0])
    for g, ids in enumerate(groups):
        if g == 0:
            off, inc = 0, 1
            if rng.random() < 0.15:
                inc = 0
        else:
            off = rng.choice([0, big % p, big % p, rng.randrange(p)])
            inc = rng.choice([0, 1])
        for t, i in enumerate(ids):
            out[i] = cos[(off + inc * t) % p]
    return out


def gen_class(m, k, qs, rng):
    mods = [3 ** k] + list(qs)
    r3 = gen3(m, k, rng, pairs=(rng.random() < 0.4))
    rq = [genq(m, q, rng) for q in qs]
    if qs and rng.random() < 0.45:
        t = rng.randrange(len(qs))
        rq[t] = rainbow(r3, k, qs[t], rng)
        if rng.random() < 0.7:
            for u in range(len(qs)):
                if u != t:
                    rq[u] = [rng.randrange(qs[u])] * m
        return sorted(crt([r3[i]] + [rq[u][i] for u in range(len(qs))], mods) for i in range(m))
"""
assert s.count(old) == 1
s = s.replace(old, new)
open('reftrip.py', 'w').write(s)
print("fixed 2")
