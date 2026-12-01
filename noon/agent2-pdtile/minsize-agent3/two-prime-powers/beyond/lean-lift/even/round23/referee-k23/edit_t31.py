s = open('rk_table31.py').read()
# cache the sets of W (they do not depend on the pattern)
a = "def fam(fixed, pool, k):\n    return set(frozenset(list(fixed) + list(c)) for c in combinations(pool, k))\n"
assert s.count(a) == 1
s = s.replace(a, a + '''
_cache = {}
def EN(P, e, tot):
    key = (P, e, tot)
    if key not in _cache: _cache[key] = toN(Eset(P, e), tot)
    return _cache[key]
def famc(fixed, pool, k):
    key = ('fam', tuple(fixed), tuple(pool), k)
    if key not in _cache: _cache[key] = fam(fixed, pool, k)
    return _cache[key]
_wcheck = {}
''')
import re
s, n1 = re.subn(r"toN\(Eset\((\([^()]*\)), (\([^()]*\))\), (\d+)\), fam\(", r"EN(\1, \2, \3), famc(", s)
assert n1 == 7, n1
a = '''    for tot, got, said, nm in lines:
        assert got == said, ('LINE DIFFERS', nm, len(got), len(said))
'''
assert s.count(a) == 1
s = s.replace(a, '''    for tot, got, said, nm in lines:
        if nm.startswith('E'):
            if nm not in _wcheck:
                assert got == said, ('LINE DIFFERS', nm, len(got), len(said)); _wcheck[nm] = True
        else:
            assert got == said, ('LINE DIFFERS', nm, len(got), len(said))
''')
a = s[s.index("    # the walk through the sums: pairwise intersections"):s.index("    stats[(j, kz, s19, h, live23)]")]
new = '''    # the walk through the sums: pairwise intersections
    Wl = [l for l in lines if l[3].startswith('E')]; Zl = [l for l in lines if not l[3].startswith('E')]
    if 'Wdisjoint' not in _wcheck:
        for a_ in range(len(Wl)):
            for b_ in range(a_ + 1, len(Wl)):
                if Wl[a_][0] == Wl[b_][0]: assert not (Wl[a_][1] & Wl[b_][1])
        _wcheck['Wdisjoint'] = True
        _wcheck['Wsize'] = sum(len(l[1]) for l in Wl); assert 2 * _wcheck['Wsize'] == 942240
    for tot, got, _, nm in Zl:                       # W disjoint from every set of a prime >= 11
        for wl in Wl:
            if wl[0] == tot: assert not any(x in wl[1] for x in got), ('W meets', nm, wl[3])
    inter = {}
    for a_ in range(len(Zl)):
        for b_ in range(a_ + 1, len(Zl)):
            if Zl[a_][0] == Zl[b_][0]:
                c = len(Zl[a_][1] & Zl[b_][1])
                if c: inter[(Zl[a_][3], Zl[b_][3])] = c
    said = {}
    def put(a, b, c):
        if c: said[(a, b)] = c
    put('F_11({5,7}) (1;1,1)', 'Z_23', int(live23))
    put('F_11({3,7}) (1;1,1)', 'F_13({3,5}) (1;1,1)', kz)
    put('F_17({3,5}) (1;-1,1)', 'F_19(empty)', s19)
    put('F_11({3,5}) (1;1,1)', 'F_19(empty)', comb(h, 2))
    put('F_11({3,5}) (1;-1,1)', 'F_13(empty)', comb(j, 3))
    put('F_11({5,7}) (1;-1,1)', 'F_13(empty)', 2 + kz)
    put('F_11(empty)', 'F_13({3,5}) (1;1,-1)', comb(j, 2))
    assert inter == said, (inter, said)
    allN = {}
    for tot, got, _, nm in Zl:
        for x in got: allN.setdefault((tot, x), []).append(nm)
    assert max(len(v) for v in allN.values()) <= 2
    count = 2 * (len(allN) + _wcheck['Wsize'])
    formula = 947100 - 2 * (comb(j, 2) + comb(j, 3) + 2 * kz + s19 + comb(h, 2))
    assert count == formula, (count, formula)
'''
s = s.replace(a, new)
open('rk_table31.py', 'w').write(s)
print('edited')
