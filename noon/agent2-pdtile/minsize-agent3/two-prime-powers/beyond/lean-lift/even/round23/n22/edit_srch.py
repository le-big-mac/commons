"""N22: adds three START values to srch22.py after the runs A, B, C (which ran the program as it was): fix10, fix8, fix4
hold the residues modulo 7 fixed at one full group (10,2^6), (8,4,2^5), (4,4,4,4,2,2,2) and move the other primes only."""
s = open('srch22.py').read()
a = """    return [[rng.randrange(q) for _ in range(22)] for q in MODS]
"""
b = """    if START in FIX7:
        return [build22.from_sizes(FIX7[START], 7, rng) if q == 7 else [rng.randrange(q) for _ in range(22)] for q in MODS]
    return [[rng.randrange(q) for _ in range(22)] for q in MODS]
"""
assert s.count(a) == 1; s = s.replace(a, b)
a = """def start():
"""
b = """FIX7 = {'fix10': (10, 2, 2, 2, 2, 2, 2), 'fix8': (8, 4, 2, 2, 2, 2, 2), 'fix4': (4, 4, 4, 4, 2, 2, 2)}      # added after the runs A, B, C
MOVABLE = [k for k in range(len(MODS)) if not (START in FIX7 and MODS[k] == 7)]
def start():
"""
assert s.count(a) == 1; s = s.replace(a, b)
a = """            k = rng.randrange(len(MODS)); t = rng.randrange(22)
"""
b = """            k = rng.choice(MOVABLE); t = rng.randrange(22)
"""
assert s.count(a) == 1; s = s.replace(a, b)
a = "usage: srch22.py SECONDS SEED START q1,q2,...     START = random | paired | best (the structures of the text, then moves)\"\"\""
b = "usage: srch22.py SECONDS SEED START q1,q2,...     START = random | paired | few | best (the structures of the text, then moves)\n| fix10 | fix8 | fix4 (the residues modulo 7 held at (10,2^6), (8,4,2^5), (4,4,4,4,2,2,2); added after the runs A, B, C)\"\"\""
assert s.count(a) == 1; s = s.replace(a, b)
open('srch22.py', 'w').write(s)
print('srch22.py changed')
