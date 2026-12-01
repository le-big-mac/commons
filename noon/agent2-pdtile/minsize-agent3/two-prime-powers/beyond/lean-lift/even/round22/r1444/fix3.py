s = open('p22.py').read()
old = "    g = lib22.group5(B, n); r['five'] = g[1] if g else None\n"
new = old + """    if g:
        order = sorted(g[2], key=lambda c: -g[2][c]); q = 5 ** g[0]
        r['y'] = tuple(sum(1 for i in Y if B[i] % q == c) for c in order); r['z'] = tuple(sum(1 for i in Z if B[i] % q == c) for c in order)
        p5 = [d for d in lib22.divisors(n) if d > 1 and set(p for p, _ in lib22.ppfac(d)) == {5}]
        for key, X in (('P5Y', AY), ('P5Z', AZ)):
            r[key] = int((lib22.bad_sub(X, p5) & (lib22.full_signs(18).sum(axis=1, dtype=np.int64) != 0)).sum())
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = "    if r['five'] == (6, 4, 4, 4, 4): assert r['S'] <= 1728, ('S64', B, n, r['S'])\n"
new = """    if r['five'] == (6, 4, 4, 4, 4):
        assert r['S'] <= 1728, ('S64', B, n, r['S'])
        kind = lambda v: v[0] == 4 or (v[0] == 2 and sorted(v[1:]) == [0, 0, 0, 2]) or (v[0] == 0 and sorted(v[1:]) == [0, 0, 2, 2])
        ky, kz = kind(r['y']), kind(r['z'])          # A = C u Y = B minus Z has the vector (6,4,4,4,4) - z
        assert (r['P5Y'] in (512, 480)) if kz else r['P5Y'] == 0, ('S64 levels', B, n, r['z'], r['P5Y'])
        assert (r['P5Z'] in (512, 480)) if ky else r['P5Z'] == 0, ('S64 levels', B, n, r['y'], r['P5Z'])
        if ky and kz: assert r['S'] <= 1408, ('S64 both', B, n, r['S'])
        r['s64'] = 'both' if ky and kz else 'not both'
"""
assert s.count(old) == 1; s = s.replace(old, new)
open('p22.py', 'w').write(s); print('patched p22')
s = open('t_row22.py').read()
old = "    if r['out'] > 131498 - 1:"
new = """    if f == (6, 4, 4, 4, 4):
        o = byfive.setdefault('(6,4,4,4,4), Y and Z %s of the three kinds' % r['s64'], [0, 0, 0, 0, 0]); o[0] += 1; o[1] = max(o[1], r['out']); o[2] = max(o[2], r['S']); o[3] = max(o[3], r['N']); o[4] = max(o[4], r['S'] + r['N'])
""" + old
assert s.count(old) == 1; s = s.replace(old, new); open('t_row22.py', 'w').write(s); print('patched t_row22')
