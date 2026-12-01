p = 'rtest.py'
s = open(p, encoding='utf-8').read()
a = s.index("        osz = sorted((len(v) for k_, v in rc.classes([b for b in B], 5 ** i).items()), reverse=True)")
b = s.index("    mixed = Np[~np.isin(Np, r['N5set']) & ~np.isin(Np, Aset)]")
new = '''        if lowest == i and len(full) == 1 and all(x % 2 == 0 for x in full[0]) and full[0][0] + full[0][-1] <= 12 and R <= 12:
            # E3 (general): one even full group with largest + least size <= 12 at the LOWEST level with a signing outside sum 0
            ecov = True
            bump('E3: structure %s' % ((full[0], R),))
            assert not [k for k in r['live'][5] if k < i], ('E3 (a): a live level below i', info)
            rest = Np[~np.isin(Np, pure) & ~np.isin(Np, Aset) & ~np.isin(Np, T)]
            assert len(rest) == 0, ('E3 (b)', len(rest), info)
            tb = 0
            sizes_all = sorted((len(v) for v in rc.classes(B, 5 ** i).values()), reverse=True)
            if sizes_all[0] >= 10:
                tb = {10: 2, 12: 8}[sizes_all[0]]
                for x in sizes_all[1:]:
                    tb *= rtab.Z(x)
            assert len(T) <= tb, ('E3 T', len(T), tb, info)
            num = rtab.tool1(full, R)
            assert r['Nprime'] <= num + tb + 514, ('E3 number', info)
            top("E3 %s: largest N' (referee: Tool 1 + T + 514 = %d + T + 514)" % ((full[0], R), num), r['Nprime'])
            top('E3: largest T met', len(T), info)
'''
s = s[:a] + new + s[b:]
s = s.replace("""    if not covered and not ecov and r['N7'] <= 2540:
        top("largest N5 in the referee's last case (referee: 2016 after E4, 2208 without)", r['N5'], info)
        top("largest N' in the referee's last case (referee: 4988)", r['Nprime'], info)
        if r['N5'] > 2016:
            bump("VIOLATION of the referee's last case: N5 > 2016")
            top("VIOLATION example (last case N5)", r['N5'], info)
    if r['Nprime'] > 4988:
        bump("VIOLATION of the referee's 4988")
        top("VIOLATION example (4988)", r['Nprime'], info)""",
"""    if not covered and not ecov and r['N7'] <= 2540:
        top("largest N5 in the referee's last case (referee: 1848)", r['N5'], info)
        top("largest N' in the referee's last case (referee: 4820)", r['Nprime'], info)
        if r['N5'] > 1848:
            bump("VIOLATION of the referee's last case: N5 > 1848")
            top("VIOLATION example (last case N5)", r['N5'], info)
    if r['Nprime'] > 4820:
        bump("VIOLATION of the referee's 4820")
        top("VIOLATION example (4820)", r['Nprime'], info)""")
assert "referee: 4820" in s
open(p, 'w', encoding='utf-8').write(s)
print('edited 2')
