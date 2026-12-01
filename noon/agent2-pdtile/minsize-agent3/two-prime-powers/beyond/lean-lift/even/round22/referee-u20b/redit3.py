p = 'rtest.py'
s = open(p, encoding='utf-8').read()
anchor = "    mixed = Np[~np.isin(Np, r['N5set']) & ~np.isin(Np, Aset)]"
assert s.count(anchor) == 1
new = '''    # the referee's items E6, E7 and the last case
    for i in range(1, e5 + 1):
        full, R = level_structure(B, n, 5, i)
        pure = sets[5 ** i]
        if lowest == i and full == sorted([(1, 1, 1, 1, 1), (11, 1, 1, 1, 1)]) and R == 2:
            ecov = True
            bump('E6: ((1^5),(11,1^4); 2) with a signing at 5^i')
            u = np.union1d(pure, Aset)
            assert len(u) == len(Np) and (u == Np).all() and r['Nprime'] <= 2362, ('E6', info)
            top("E6: largest N' (referee: 2362)", r['Nprime'], info)
        if lowest == i and full == [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1)] and R == 12:
            ecov = True
            cls = sorted((len(v) for v in rc.classes(B, 5 ** i).values()), reverse=True)
            if cls[0] == 12:
                bump('E7: ((1^5),(1^5); 12), the twelve in one class')
                u = np.union1d(pure, Aset)
                assert len(u) == len(Np) and (u == Np).all() and r['Nprime'] <= 2362, ('E7', info)
                top("E7: largest N' (referee: 2362)", r['Nprime'], info)
            else:
                bump('E7: ((1^5),(1^5); 12), the twelve in several classes')
                assert len(pure) <= 1008, ('E7 1008', info)
                top('E7: largest Pure_i when the twelve are in several classes (referee: 1008)', len(pure), info)
                top("E7: largest N' when the twelve are in several classes (referee: 3980)", r['Nprime'], info)
'''
s = s.replace(anchor, new + anchor)
s = s.replace('''        top("largest N5 in the referee's last case (referee: 1848)", r['N5'], info)
        top("largest N' in the referee's last case (referee: 4820)", r['Nprime'], info)
        if r['N5'] > 1848:
            bump("VIOLATION of the referee's last case: N5 > 1848")
            top("VIOLATION example (last case N5)", r['N5'], info)
    if r['Nprime'] > 4820:
        bump("VIOLATION of the referee's 4820")
        top("VIOLATION example (4820)", r['Nprime'], info)''',
'''        top("largest N5 in the referee's last case (referee: 1512)", r['N5'], info)
        top("largest N' in the referee's last case (referee: 4484)", r['Nprime'], info)
        if r['N5'] > 1512:
            bump("VIOLATION of the referee's last case: N5 > 1512")
            top("VIOLATION example (last case N5)", r['N5'], info)
    if r['Nprime'] > 4614:
        bump("VIOLATION of the referee's 4614")
        top("VIOLATION example (4614)", r['Nprime'], info)''')
assert "referee: 4484" in s and "E6: largest" in s
open(p, 'w', encoding='utf-8').write(s)
print('edited 3')
