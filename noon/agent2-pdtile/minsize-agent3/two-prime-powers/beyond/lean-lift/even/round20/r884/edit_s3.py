s = open('test_s884.py').read()
old = """    s, np_ = c(S), c(Np)
"""
new = old + """    # added after the report (Statement E2, the referee's): a signing of S' is bad only at d = 3e with 5 | e
    assert not (S & U([d for d in ds if d % 3 == 0 and d % 5 != 0])).any(), ('E2', B, n)
    if n % 5: assert s == 0, ('E2: S\\' empty if 5 does not divide the modulus', B, n)
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = """def gen(fam):
    n = rng.choice(MODS); q5 = 25 if n % 25 == 0 else 5
"""
new = """def gen(fam):
    if fam == 'no5':   # added after the report: moduli that 5 does not divide (S' must be empty there)
        n = rng.choice([21, 147, 231, 273]); qs = [q for p, q in lib20.ppfac(n) if p != 3]
        lab5 = [rng.randrange(3) for _ in range(20)]; ro = {q: res_other(q, lab5) for q in qs}
        return [crt([(3, R3[t])] + [(q, ro[q][t]) for q in qs]) for t in range(20)], n
    n = rng.choice(MODS); q5 = 25 if n % 25 == 0 else 5
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = "ASSERTED if X u Y is one full group"
new = """ASSERTED for every multiset (added after the report; Statement E2, the referee's): no signing of S' is bad at a d with 3 || d and
  5 not dividing d; S' is empty on a modulus that 5 does not divide (family no5: Z_21, Z_147, Z_231, Z_273).
ASSERTED if X u Y is one full group"""
assert s.count(old) == 1; s = s.replace(old, new)
open('test_s884.py', 'w').write(s); print('edited test_s884.py')
