"""N22: adds two START values to srch22.py (after the runs A to C and the option fix*): nh (random start) and nhbest (start
from ((4,4,4,4,4); 2) at the second level of 5 with (4,4,4,4,2,2,2) at 7 and (2^11) at 11, as far as the modulus has
them); in both the value of a HEAVY multiset is taken as 0, so that the search stays among the multisets that are not heavy."""
s = open('srch22.py').read()
a = """def value(lists):
    B, _n = build22.build(lists, MODS); return cnt22.nprime(B, n), B
"""
b = """def heavy(B):
    i = 1
    while 5 ** i <= n and n % 5 ** i == 0:
        c = {}
        for x in B: c[x % 5 ** i] = c.get(x % 5 ** i, 0) + 1
        if len(c) > 1: return len(c) == 5 and all(v % 2 == 0 for v in c.values())
        i += 1
    return False
def value(lists):
    B, _n = build22.build(lists, MODS)
    if START in ('nh', 'nhbest') and heavy(B): return 0, B
    return cnt22.nprime(B, n), B
"""
assert s.count(a) == 1; s = s.replace(a, b)
a = """    if START in FIX7:
"""
b = """    if START == 'nhbest':
        lists = []
        for q in MODS:
            if q == 25: lists.append([0 + 5 * t for t in range(5) for _ in range(4)] + [1 + 5 * 2] * 2)
            elif q == 7: lists.append(build22.from_sizes((4, 4, 4, 4, 2, 2, 2), 7, rng))
            elif q == 11: lists.append(build22.from_sizes((2,) * 11, 11, rng))
            else: lists.append([rng.randrange(q) for _ in range(22)])
        return lists
    if START in FIX7:
"""
assert s.count(a) == 1; s = s.replace(a, b)
a = "added after the runs A, B, C)\"\"\""
b = "added after the runs A, B, C)\n| nh | nhbest (the value of a heavy multiset is taken as 0; nhbest starts from ((4,4,4,4,4); 2) at 25; added later still)\"\"\""
assert s.count(a) == 1; s = s.replace(a, b)
open('srch22.py', 'w').write(s); print('srch22.py changed again')
