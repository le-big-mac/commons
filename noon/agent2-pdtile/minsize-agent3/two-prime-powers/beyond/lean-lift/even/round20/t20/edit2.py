p = 'test_n20.py'; s = open(p).read()
old = "    NB[fam] = NB.get(fam, 0) + 1\ndef crt(res):"
new = """    # A9 (added for the second runs): the kinds 11 and 13 of Lemma N20 (a) and what they exclude
    k11 = U([d for d in ds if d % 5 and lp(d) == 11]) & ~p7; k13 = U([d for d in ds if d % 5 and lp(d) == 13]) & ~U([d for d in ds if d % 5 and lp(d) <= 11])
    c11, c13 = 2 * int(k11.sum()), 2 * int(k13.sum())
    assert c11 <= 20 and c13 <= 6 and not (c11 and c13) and not ((c11 or c13) and c7), (B, n, c11, c13, c7)
    note('kind 11 of (a)', c11, B, n); note('kind 13 of (a)', c13, B, n)
    NB[fam] = NB.get(fam, 0) + 1
def crt(res):"""
assert old in s; s = s.replace(old, new)
old = " A7 |N'(B)| = 2178 only"
new = " A9 (added later) of the signings of A2, those bad at some d with largest prime 11 and at no power of 7 number at\n    most 20, those with largest prime 13 and at no d with a smaller one at most 6; not both kinds; if one, none at a power of 7 [N20 (a)];\n A7 |N'(B)| = 2178 only"
assert old in s; s = s.replace(old, new); open(p, 'w').write(s); print('A9 added')
