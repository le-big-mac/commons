"""one-off: u16f.py from u16.py: asserts the six forms of the least divisor (Lemma U16+), Fact E16 with 8 and the exclusion of its two kinds;
more signings bad at divisors with three primes (an extra prime with all residues equal, or lifted to its square)"""
s = open('u16.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
rep("    qs = qs + extra\n", """    qs = qs + extra
    for q in (5, 7, 11, 13):                                  # u16f: an extra prime at which all sixteen are congruent, so that d*q is bad whenever d is
        if all(x % q for x in qs) and rng.random() < 0.3: qs.append(q); res.append([0] * 16)
    for i, q in enumerate(list(qs)):                          # u16f: lift a prime to its square: the structure at level 2, or random second digits
        if q in (5, 7, 11) and rng.random() < 0.2:
            if rng.random() < 0.6: res[i] = [q * x + 1 for x in res[i]]
            else: res[i] = [x + q * rng.randrange(q) for x in res[i]]
            qs[i] = q * q
""")
rep("        u = rng.choice([x for x in range(1, q) if all(x % p for p in (5, 7, 11, 13) if q % p == 0)]); a = rng.randrange(q)", "        u = rng.choice([x for x in range(1, q) if all(x % p for p in (5, 7, 11, 13) if q % p == 0)]); a = rng.randrange(q)\n        if q in (25, 49, 121, 169) and rng.random() < 0.5: u = 1")
rep("        kinds[least[0]] += 1\n", """        kinds[least[0]] += 1
        L = least[0]; pr = tuple(p for p in (5, 7, 11, 13) if L % p == 0)
        assert pr in ((5,), (7,), (5, 7), (5, 11), (7, 11), (5, 13)), ('Lemma U16+: the form of the least divisor', A, n, int(s), D)
        forms[pr] += 1
        np3 = [d for d in D if sum(1 for p in (5, 7, 11, 13) if d % p == 0) >= 3]
        if np3:
            three += 1
            for d in np3: three_at[d] += 1
        if pr == (7,): kind7 = True
        if pr == (7, 11): kind11 = True
""")
rep("    e15 = 0; e7 = 0\n", "    e15 = 0; e7 = 0; kind7 = False; kind11 = False\n")
rep("    assert 2 * e15 <= 10 and 2 * e7 <= 8 and 2 * (e15 - e7) <= 2, ('Fact E16 count', A, n, 2 * e15, 2 * e7)", "    assert 2 * e15 <= 8 and 2 * e7 <= 8 and 2 * (e15 - e7) <= 2, ('Fact E16 count', A, n, 2 * e15, 2 * e7)\n    assert not (kind7 and kind11), ('Fact E16: the two kinds together', A, n)\n    both += int(e7 > 0 and e15 - e7 > 0)")
rep("t0 = time.time(); cnt = 0; stats = Counter(); big = Counter(); maxE = 0; maxN = 0; multi = 0; kinds = Counter()", "t0 = time.time(); cnt = 0; stats = Counter(); big = Counter(); maxE = 0; maxN = 0; multi = 0; kinds = Counter(); forms = Counter(); three = 0; three_at = Counter(); both = 0")
rep("print('moduli: %s' % sorted(stats.items()))", "print('forms of the least divisor, by its primes (half counts of signings): %s' % sorted(forms.items()))\nprint('signings of N\\' bad at some divisor with three or four primes (half count): %d; by such a divisor: %s' % (three, sorted(three_at.items())))\nprint('multisets with signings of both kinds of Fact E16 (asserted: none with least divisors 7^l and 11^a 7^m together; counted by bad at 7 or 49 and others): %d' % both)\nprint('moduli: %s' % sorted(stats.items()))")
rep("ASSERT |N'| <= 136.", "ASSERT |N'| <= 136.\n u16f.py (after the referees' reports): ASSERT also that the least divisor has one of the six forms of Lemma U16+ (its primes are 5; 7; 5, 7;\n 5, 11; 7, 11; or 5, 13), that at most 8 signings outside F0 are bad at some d prime to 5 (Fact E16 as changed), and that no multiset has\n signings with least divisor a power of 7 and signings with least divisor 11^a 7^m together.")
open('u16f.py', 'w').write(s)
print('written')
