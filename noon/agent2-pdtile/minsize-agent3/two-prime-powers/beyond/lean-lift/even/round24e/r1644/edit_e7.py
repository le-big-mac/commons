"""one-off: Lemma E7 goes into arith1644.py (512 for 768 when A or A' has a list of H20; the last term 2 is 0 when both are (4,4,4,4,4))
and its assertions into cnt1644.py (the signings with eta in E(A) outside Pure_i(A): at most 512, at most 4 for one eta of sum +-14;
|A(B)|; the level of 7 of B)."""
src = open('arith1644.py').read()
old = "        return F(s, y, z) + 768 + 2 + 6 * tnum(a) + 6 * tnum(a2), 'both'\n"
assert src.count(old) == 1
new = "        return F(s, y, z) + eterm(a, a2) + extra2(a, a2) + 6 * tnum(a) + 6 * tnum(a2), 'both'\n"
src = src.replace(old, new)
old = "def sbound(s, y, z):\n"
assert src.count(old) == 1
src = src.replace(old, '''H20 = {(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2)}
def inH20(a): return tuple(sorted(a, reverse=True)) in H20
def eterm(a, a2):
    """Lemma E7: 512 for 6*128 when one of the two unions is one full group with a list of H20"""
    return 512 if inH20(a) or inH20(a2) else 768
def extra2(a, a2):
    """the two signings (v on C, -v on Y and Z): not outside 'pure on both sides' when both unions are (4,4,4,4,4)"""
    return 0 if set(a) == {4} and set(a2) == {4} else 2
''' + old)
open('arith1644.py', 'w').write(src)

src = open('cnt1644.py').read()
old = "    P5B = np.zeros(M, dtype=bool); S5 = np.zeros(M, dtype=bool)\n"
assert src.count(old) == 1
src = src.replace(old, old + "    AB = np.zeros(M, dtype=bool)\n")
old = "        if v == 0: N[ix] = True\n"
assert src.count(old) == 1
src = src.replace(old, old + "        if v == 0 and d > 1 and d % 5: AB[ix] = True\n")
old = "    res['firstII'] = {d: c for d, c in firstII.items() if c}\n"
assert src.count(old) == 1
src = src.replace(old, old + '''    res['AB'] = int((AB & ~F0).sum())
    assert res['AB'] <= 2056, 'N24 Lemma A24'
    # the first live level of 7 of B
    res['seven'] = None
    if n % 7 == 0:
        l7 = 1
        while n % 7 ** l7 == 0:
            groups = {}
            for b in B: groups.setdefault(b % 7 ** (l7 - 1), {}).setdefault(b % 7 ** l7, 0)
            for b in B: groups[b % 7 ** (l7 - 1)][b % 7 ** l7] += 1
            full = [sorted(g.values(), reverse=True) for g in groups.values() if len(g) == 7]
            if full:
                res['seven'] = (l7, full, sum(len_ for g in groups.values() if len(g) < 7 for len_ in g.values()))
                break
            l7 += 1
''')
old = "        if hA and hA2:\n            f = ar.F(s, y, z); res['F'] = f\n"
assert src.count(old) == 1
src = src.replace(old, old + '''            sig = (sc[ixs] - sy[ixs]).astype(np.int32)
            for mm, et, aa, tag in ((mA, etaS, a, 'A'), (mA2, etaS2, a2, 'A2')):
                if ar.inH20(aa):
                    enp = mm['E'][et] & ~mm['Pure'][et]
                    res['S_EnotP' + tag] = int(enp.sum())
                    assert res['S_EnotP' + tag] <= 512, ('Lemma E7: 512', res['S_EnotP' + tag])
                    sel = enp & (np.abs(sig) == 14)
                    if sel.any():
                        _, cnts = np.unique(et[sel], return_counts=True)
                        res['maxw14' + tag] = int(cnts.max())
                        assert cnts.max() <= 4, ('Lemma E7: weight 4', int(cnts.max()))
                    assert int((enp & ~sel).sum()) <= 156, 'Lemma E7: kinds 11, 13'
            if ar.extra2(a, a2) == 0:
                assert int((~pp & ~inE).sum()) == 0, 'no signing outside pure-on-both-sides and E'
            main = (s == (8, 4, 4, 4, 4) and y == (4, 0, 0, 0, 0) and z == (4, 0, 0, 0, 0))
            res['main'] = main
            if main:
                rest = res['S'] - res['S_PP']
                res['trade'] = rest + res['AB']
                assert out0 <= 382096 + 79488 + 8194 + 28728 + res['trade'], 'main placement: the sum'
                four = res['seven'] is not None and res['seven'][2] == 0 and len(res['seven'][1]) == 1 and tuple(res['seven'][1][0]) in ((4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2))
                res['four'] = four
                if four: assert res['trade'] <= 2312, ('Remark T7', res['trade'])
''')
old = "        if heavy:\n            print('   heavy: list %s at level %d of 5"
assert src.count(old) == 1
src = src.replace(old, "        print('   |A(B)| = %d; first live level of 7 of B: %s' % (res['AB'], res['seven']))\n        if heavy and res.get('main'): print('   main placement: (S\\' outside N\\' and not pure on both sides) + |A(B)| = %d; B one of the four full groups at 7: %s' % (res['trade'], res['four']))\n" + old)
open('cnt1644.py', 'w').write(src)
