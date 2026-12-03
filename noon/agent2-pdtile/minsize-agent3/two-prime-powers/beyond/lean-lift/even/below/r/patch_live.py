# adds to live_r.py a family of unions of signed "lines" (full sets of residues of one prime), which have a planted bad signing
s = open('live_r.py', encoding='utf-8').read()
old = """    else:
        # every residue of a prime, with repetitions"""
new = """    elif r < 0.75 or len(prime_factors(n)) < 2 or any(v > 1 for v in prime_factors(n).values()):
        # every residue of a prime, with repetitions
        p = rng.choice(list(prime_factors(n))); B = [(rng.randrange(n // p) * p + (t % p)) % n if rng.random() < 0.3 else (t % p) * (n // p) % n for t in range(m)]
    else:
        # lines: n squarefree with two primes or more; a union of signed lines {c + k*n/p}, cancelling pairs taken out at random
        pf = list(prime_factors(n)); signed = []
        for _ in range(rng.randint(2, 4)):
            p = rng.choice(pf); c = rng.randrange(n) if rng.random() < 0.5 else 0; sg = rng.choice([1, -1])
            signed += [((c + k * (n // p)) % n, sg) for k in range(p)]
        for b in set(x[0] for x in signed):
            while (b, 1) in signed and (b, -1) in signed and rng.random() < 0.7:
                signed.remove((b, 1)); signed.remove((b, -1))
        B = [x[0] for x in signed] + [rng.randrange(n) for _ in range(rng.randint(0, 1))]
        if not (lo <= len(B) <= hi): continue
    if False:"""
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "    elif r < 0.8:\n        # a heavy class"
assert s.count(old2) == 1
s = s.replace(old2, "    elif r < 0.6:\n        # a heavy class")
open('live_r.py', 'w', encoding='utf-8').write(s)
print('patched')
