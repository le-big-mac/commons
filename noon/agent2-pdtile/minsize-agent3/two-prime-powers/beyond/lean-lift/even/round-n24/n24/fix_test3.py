"""one-off: makes test24b.py from test24.py (test24.py is left as it ran): a family 'aligned'.  In the family 'eleven' the
lists were laid largest classes first at 7 and at 11, so the single elements of 11 fell into the SMALL classes of 7 (result.md
says so).  Here: 7: one of the seven lists from the top, largest class first; 11 (and 13): k single elements FIRST (k = 6, 7 or
8 for 11: the least numbers that a signing of the form (E5) needs; 9 to 12 for 13), so that they lie in the largest class of 7
when it has room, and the other elements in random classes of at least two elements.  One more assertion for this family."""
s = open('test24.py').read()
old = "    raise SystemExit('family?')"
new = """    if FAM == 'aligned':
        if p == 5: return few(5)
        if p == 7: return by_sizes(rng.choice(TOP7L[:7]), 7, False)
        if p in (11, 13):
            k = rng.choice((6, 6, 7, 8)) if p == 11 else rng.choice((9, 10, 11, 12)); parts = [2] * (p - k)
            for _ in range(24 - k - 2 * (p - k)): parts[rng.randrange(p - k)] += 1
            cls = rng.sample(range(p), p); rest = []
            for c, u in zip(cls[k:], parts): rest += [c] * u
            rng.shuffle(rest); return cls[:k] + rest
        return few(p)
    raise SystemExit('family?')"""
assert s.count(old) == 1; s = s.replace(old, new)
old = "    if n % 7: assert a <= 8, ('prime to 7', B)"
new = """    if FAM == 'aligned' and s7 in TOP7L[:4] and n % 11 == 0:
        st11 = cnt24.structure(B, 11, 1); assert len(st11[0]) == 1 and 1 in st11[0][0]
        assert g('a11') == 0 and g('a13') <= 6 and a <= res['pure7'] + 6, ('(E5) under the four full groups', B)
    if n % 7: assert a <= 8, ('prime to 7', B)"""
assert s.count(old) == 1; s = s.replace(old, new)
old = "print('largest values met:'"
new = """if FAM == 'aligned': print('   in this family 11 is one full group with k = 6, 7 or 8 single elements, which lie in the largest class of 7 when it has room (13: 9 to 12 single elements); asserted in addition: under the four full groups of (A7) no signing of the kind 11, at most 6 of the kind 13, and (a) <= pure7 + 6')
print('largest values met:'"""
assert s.count(old) == 1; s = s.replace(old, new)
open('test24b.py', 'w').write(s)
print('ok')
