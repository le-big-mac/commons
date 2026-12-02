s = open('tabh24.py').read()
a = """        else:
            c = 'C'                                   # crude: Tool 1's number + 14572
            if not single:                            # no class of one element: every class has even size, at most six
                assert nf == 2 and all(t[4] >= 2 and t[0] % 2 == 0 for t in full) and all(u <= 4 for u in lam) and max(t[0] for t in full) <= 6
            else: assert ng >= 5
            bound = P + OTHERS
"""
b = """        elif not single:
            c = 'V'                                   # Lemma V of this text: no class of one element: two even full groups, every class of two, four or six elements
            assert nf == 2 and all(t[4] >= 2 and t[0] % 2 == 0 for t in full) and all(u <= 4 for u in lam) and max(t[0] for t in full) <= 6
            assert all(t[0] + t[4] <= 8 for t in full)
            bound = P + A24
        else:
            c = 'C'; assert ng >= 5                   # crude: Tool 1's number + 14572
            bound = P + OTHERS
"""
assert s.count(a) == 1; s = s.replace(a, b)
a = "for c in ('E24', 'O24', 'E+', 'M', 'C'):"
b = "for c in ('E24', 'O24', 'E+', 'M', 'V', 'C'):"
assert s.count(a) == 1; s = s.replace(a, b)
a = "maxPC2 = max(p for (full, lam, g), cc in case.items() if cc == 'C' and not any(1 in t for t in full) for p in [tool1(full, lam)])\n"
b = "maxPC2 = max(p for b, p, nm in best['V']); assert maxPC2 == 1632 and top['V'] == 1632 + 2056 == 3688\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "say('case C: the largest Tool 1 number: %d (with a class of one element), %d (two even full groups)' % (maxPC, maxPC2))"
b = "say('the largest Tool 1 number: case C %d ; case V (two even full groups) %d' % (maxPC, maxPC2))"
assert s.count(a) == 1; s = s.replace(a, b)
a = "assert dict(kinds) == {'M': 331, 'C': 98, 'O24': 1, 'E+': 157, 'E24': 61, 'heavy': 13}\n"
b = "assert kinds['M'] == 331 and kinds['C'] + kinds['V'] == 98 and kinds['O24'] == 1 and kinds['E+'] == 157 and kinds['E24'] == 61 and kinds['heavy'] == 13 and len(kinds) == 7\nKV = kinds['V']; KC = kinds['C']\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "assert [nm for (full, lam, g), cc in case.items() if cc == 'C' and not any(1 in t for t in full) and tool1(full, lam) == 1632 for nm in [name(full, lam, g)]] == ['(4^2,2^3)+(2^5) ; nothing outside']\n"
b = "assert [nm for b, p, nm in best['V'] if p == 1632] == ['(4^2,2^3)+(2^5) ; nothing outside']\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "assert max(top['E+'], top['M'], top['O24']) - A24 + 8 == 12870 + 16 + 8 < 15392"
b = "assert max(top['E+'], top['M'], top['O24'], top['V']) - A24 + 8 == 12870 + 16 + 8 < 15392"
assert s.count(a) == 1; s = s.replace(a, b)
open('tabh24.py', 'w').write(s)
s = open('h24lib.py').read()
a = "    elif c == 'C':\n"
b = """    elif c == 'V':
        # Lemma V: two even full groups: N' is Pure_i and A(B)
        assert all(k >= i for k in live5), ('V: a live level below', B, n)
        assert not (NPs & ~A & ~PURE[i]).any(), ('V: inclusion', B, n)
        assert out['tpp'] == 0 and out['high'] == 0, ('V: T\\'\\' or higher levels', B, n)
        assert NP <= info['P'] + 2056, ('V: bound', B, n)
    elif c == 'C':
"""
assert s.count(a) == 1; s = s.replace(a, b)
open('h24lib.py', 'w').write(s)
s = open('testh24.py').read()
a = "        elif FAM == 'C':\n            S = rng.choice(BY['C']) if rng.random() < 0.5 else max(rng.sample(BY['C'], 5), key=lambda s: tab.INFO[s]['P'])\n"
b = "        elif FAM in ('C', 'V'):\n            S = rng.choice(BY[FAM]) if rng.random() < 0.5 else max(rng.sample(BY[FAM], 5), key=lambda s: tab.INFO[s]['P'])\n"
assert s.count(a) == 1; s = s.replace(a, b)
s = s.replace("FAM in ('M', 'Eplus', 'C') and", "FAM in ('M', 'Eplus', 'C', 'V') and")
s = s.replace("elif FAM in ('C', 'M') and rng.random() < 0.15:", "elif FAM in ('C', 'M', 'V') and rng.random() < 0.15:")
open('testh24.py', 'w').write(s)
